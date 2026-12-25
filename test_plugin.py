import base64
import hashlib
import json
import os
import re
import sys
import tempfile
import threading
import types
import zipfile
import zlib
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent
GCODE = b"; HEADER_BLOCK_START\n; HEADER_BLOCK_END\nG1 X1\n"
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a0dQAAAAASUVORK5CYII=")
identity = {"pid": os.getpid(), "port": 13618, "instance_id": "test-instance", "project": {"name": "Smoke"}}
uploads = {}
stored = {}
starts = []
printer_state = 'standby'
corrupt = False
metadata_404 = False
stock_info = {"modelId": 20026, "ctrlType": "lan", "state": "free", "project": None,
              "fileUploadurl": "http://192.168.10.45:18910/gcode_upload?s=LAN-TEST"}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def send_json(self, status, payload):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode())

    def do_HEAD(self):
        if self.path.startswith("/server/files/gcodes/"):
            name = urlsplit(self.path).path.rsplit("/", 1)[-1]
            if name not in stored:
                self.send_response(404)
                self.end_headers()
                return
            data = stored[name]
            self.send_response(200)
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            return
        self.send_response(405)
        self.end_headers()

    def do_GET(self):
        if self.path == "/server/info":
            self.send_json(200 if self.headers.get("X-Test-Host") == "192.168.10.44" else 404,
                           {"result": {"moonraker_version": "test"}})
            return
        if self.path == "/info":
            self.send_json(200, stock_info)
            return
        if self.path == "/server/webcams/list":
            self.send_json(200, {"result": {"webcams": [
                {"enabled": True, "service": "mjpegstreamer", "stream_url": "http://192.168.10.99/webcam"},
                {"enabled": True, "service": "mjpegstreamer", "stream_url": "/webcam/?action=stream"}
            ]}})
            return
        if self.path == "/mcp":
            self.send_json(200, {"instance": identity})
            return
        if self.path.startswith("/server/files/gcodes/"):
            name = urlsplit(self.path).path.rsplit("/", 1)[-1]
            data = stored[name]
            range_header = self.headers.get("Range")
            if range_header and range_header.startswith("bytes="):
                start_s, end_s = range_header[6:].split("-", 1)
                start, end = int(start_s), int(end_s)
                chunk = data[start:end + 1]
                self.send_response(206)
                self.send_header("Accept-Ranges", "bytes")
                self.send_header("Content-Range", f"bytes {start}-{end}/{len(data)}")
                self.send_header("Content-Length", str(len(chunk)))
                self.end_headers()
                self.wfile.write(chunk)
                return
            self.send_response(200)
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        if self.path.startswith("/printer/objects/query?"):
            self.send_json(200, {"result": {"status": {
                "print_stats": {
                    "state": printer_state,
                    "filename": "Batteris/Demo-Platte-2.kobra-fixed-" + ("a" * 32) + ".gcode" if printer_state == "printing" else "",
                    "print_duration": 3660,
                    "filament_used": 12450,
                    "info": {"current_layer": 12, "total_layer": 60},
                },
                "extruder": {"temperature": 254.6, "target": 255, "power": 0.32, "Nozzle_diameter": 0.4},
                "heater_bed": {"temperature": 79.8, "target": 80, "power": 0.21},
                "virtual_sdcard": {
                    "progress": 0.42, "time_left": 5100, "filament_type": "PETG;PETG",
                    "extruder_colour": [{"r": 105, "g": 179, "b": 231}, {"r": 244, "g": 0, "b": 49}],
                },
                "fan": {"speed": 0.65},
                "gcode_move": {"speed_factor": 1.0, "extrude_factor": 1.0, "gcode_position": [10, 20, 2.4, 0]},
                "exclude_object": {"current_object": "Cover.stl_id_0_copy_0"},
                "mmu": {
                    "enabled": True, "tool": 1, "filament": "Anycubic PETG Blue",
                    "gate_status": [1, 1, 0, 1], "gate_material": ["PETG", "PETG", "PLA", "PETG"],
                    "gate_color": ["EFF0F1FF", "69B3E7FF", "000000FF", "F40031FF"],
                    "gate_filament_name": ["White", "Blue", "", "Red"],
                },
            }}})
            return
        if urlsplit(self.path).path == "/server/files/directory":
            self.send_json(200, {"result": {"disk_usage": {"total": 6 * 1024**3, "used": 2 * 1024**3, "free": 4 * 1024**3}, "files": []}})
            return
        if urlsplit(self.path).path == "/machine/proc_stats":
            self.send_json(200, {"result": {"system_memory": {"total": 220000, "available": 95000, "used": 125000}}})
            return
        assert urlsplit(self.path).path == "/server/files/metadata"
        if metadata_404:
            self.send_json(404, {"error": {"code": 404, "message": "Metadata not available"}})
            return
        name, = parse_qs(urlsplit(self.path).query)["filename"]
        self.send_json(200, {"result": {"filename": name, "size": len(stored[name])}})

    def do_POST(self):
        if urlsplit(self.path).path == "/printer/print/start":
            name, = parse_qs(urlsplit(self.path).query)["filename"]
            assert name in stored
            starts.append(name)
            self.send_json(200, {"result": "ok"})
            return
        body = self.rfile.read(int(self.headers["Content-Length"]))
        if self.path == "/server/webcams/list":
            self.send_json(200, {"result": {"webcams": [
                {"enabled": True, "service": "mjpegstreamer", "stream_url": "http://192.168.10.99/webcam"},
                {"enabled": True, "service": "mjpegstreamer", "stream_url": "/webcam/?action=stream"}
            ]}})
            return
        if self.path == "/mcp":
            request = json.loads(body)
            assert request["params"]["name"] == "export_gcode"
            assert request["params"]["_meta"]["orcamcp/instance"] == identity["instance_id"]
            with zipfile.ZipFile(request["params"]["arguments"]["output_path"], "w", zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("Metadata/plate_3.gcode", GCODE)
                archive.writestr("Metadata/top_3.png", PNG)
                if request["params"]["arguments"].get("all_plates"):
                    archive.writestr("Metadata/plate_7.gcode", GCODE.replace(b"X1", b"X7"))
            self.send_json(200, {"result": {"content": [{"text": json.dumps({"status": "success"})}]}})
            return
        if urlsplit(self.path).path == "/gcode_upload":
            assert parse_qs(urlsplit(self.path).query) == {"s": ["LAN-TEST"]}
            assert self.headers["X-File-Length"] == str(len(GCODE))
            assert b'name="filename"' in body and b'name="gcode"; filename=' in body and GCODE in body
            assert b'name="print"' not in body
            name = body.split(b'filename="', 1)[1].split(b'"', 1)[0].decode()
            uploads[name] = len(GCODE)
            self.send_json(200, {"code": 200})
            return
        assert self.path == "/server/files/upload"
        assert b'name="print"\r\n\r\nfalse' in body
        name = body.split(b'filename="', 1)[1].split(b'"', 1)[0].decode()
        file_body = body.split(b"Content-Type: application/octet-stream\r\n\r\n", 1)[1].rsplit(b"\r\n--", 1)[0]
        uploads[name] = len(file_body)
        if corrupt:
            mid = len(file_body) // 2
            fixed = file_body[:mid] + (b"G1 X9" if b"G1 X1" not in file_body else b"") + file_body[mid:]
            fixed = file_body.replace(b"G1 X1", b"G1 X2") if b"G1 X1" in file_body else fixed
        else:
            fixed = file_body
        stored[name] = b"; processed by MmuAcePatcher\n" + fixed + (b"" if b"; referenced_tools = " in fixed else b"; referenced_tools = 0\n")
        self.send_json(201, {"result": {"item": {"root": "gcodes", "path": name, "size": len(file_body)},
                                      "print_started": False, "print_queued": False}})


with tempfile.TemporaryDirectory() as temporary, HTTPServer(("127.0.0.1", 0), Handler) as server:
    folder = Path(temporary)
    app = types.SimpleNamespace(
        base=object, plugin=lambda cls: cls, register_capability=lambda _: None, request_permissions=lambda **_: None,
        host=types.SimpleNamespace(plugin=types.SimpleNamespace(storage=lambda: str(folder))),
        pages=types.SimpleNamespace(PagesPluginCapabilityBase=object),
        slicing=types.SimpleNamespace(SlicingPipelineCapabilityBase=object, Step=types.SimpleNamespace(psGCodePostProcess=1)),
        ExecutionResult=types.SimpleNamespace(success=lambda msg="": ("ok", msg), skipped=lambda: ("skip", None),
                                              failure=lambda _, msg: ("error", msg)),
        PluginResult=types.SimpleNamespace(RecoverableError=1),
    )
    config = {"printer_model": "Anycubic Kobra 3 Max", "host_type": "moonraker",
              "print_host": "http://192.168.10.44/"}
    preset = types.SimpleNamespace(name="Kobra 3 Max - Rinkhals", config_value=config.get)
    app.host.preset_bundle = lambda: types.SimpleNamespace(current_printer_preset=lambda: preset)
    sys.modules["orca"] = app
    module = types.ModuleType("kobra_fixer_test")
    exec(compile((ROOT / "kobra-fixer-orca.py").read_text(encoding="utf-8"), "plugin", "exec"), module.__dict__)
    real_http = module.http.client.HTTPConnection
    threading.Thread(target=server.serve_forever, daemon=True).start()

    class LocalConnection(real_http):
        def __init__(self, host, port=None, **options):
            assert (host, port) in {
                ("127.0.0.1", 13618), ("192.168.10.44", 80), ("192.168.10.44", 7125),
                ("192.168.10.45", 80), ("192.168.10.45", 18910),
            }
            super().__init__("127.0.0.1", server.server_port, **options)
            self.test_host = host

        def request(self, method, url, body=None, headers=None, **options):
            return super().request(method, url, body, {**(headers or {}), "X-Test-Host": self.test_host}, **options)

    replies = {}
    progress = []
    received = threading.Event()
    page = module.KobraPage()

    def reply(message):
        if "progress" in message:
            progress.append(message["progress"])
            return
        replies[message["id"]] = message
        received.set()

    page.post_message = reply

    def call(identifier, kind, **fields):
        received.clear()
        page.on_message({"id": identifier, "type": kind, **fields})
        assert received.wait(5)
        return replies[identifier]

    assert call(31, "get_scale")["result"] is None
    assert call(32, "set_scale", scale="130")["result"] == "130"
    assert call(33, "get_scale")["result"] == "130"
    assert call(34, "set_scale", scale="255")["error"]
    assert call(70, "get_theme")["result"] is None
    assert call(71, "set_theme", theme="dark")["result"] == "dark"
    assert call(72, "get_theme")["result"] == "dark"
    assert call(73, "set_theme", theme="neon")["error"]
    compressor = zlib.compressobj(wbits=-zlib.MAX_WBITS)
    packed = base64.b64encode(compressor.compress(PNG) + compressor.flush()).decode()
    assert base64.b64decode(call(35, "inflate_top", bytes=packed, size=len(PNG))["result"]) == PNG
    assert call(36, "inflate_top", bytes=packed, size=len(PNG) - 1)["error"]
    assert call(23, "get_language")["result"] is None
    for locale in ("de", "en", "uk", "pl", "fr", "es"):
        assert call(24, "set_language", locale=locale)["result"] == locale
        assert call(25, "get_language")["result"] == locale
    assert "error" in call(26, "set_language", locale="unsupported")
    page = module.KobraPage()
    page.post_message = reply
    assert call(27, "get_language")["result"] == "es"
    icon_path = Path(page.get_icon())
    assert icon_path.is_file() and icon_path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    assert "data:image/png;base64," in page.get_ui()
    assert call(11, "printer")["result"] == {"address": "192.168.10.44", "preset": preset.name}
    for invalid in ("", "https://192.168.10.44", "http://192.168.10.44:9999",
                    "http://user:pass@192.168.10.44", "http://192.168.10.44/foo", "8.8.8.8"):
        config["print_host"] = invalid
        assert call(12, "printer")["result"] is None
    for valid_host in ("192.168.10.44:80", "http://192.168.10.44:7125"):
        config["print_host"] = valid_host
        assert call(13, "printer")["result"]["address"] == "192.168.10.44"
    config["printer_model"] = "Anycubic Kobra S1"
    assert call(14, "printer")["result"] is None
    # Verify Kobra 3 Max presets saved in Orca user/machine are still found even when another printer is active
    fake_orca = folder / "orca_root"
    (fake_orca / "orca_plugins" / "plugin_data" / "kobra").mkdir(parents=True)
    machine_dir = fake_orca / "user" / "default" / "machine"
    machine_dir.mkdir(parents=True)
    (machine_dir / "Kobra 3 Max - Rinkhals.json").write_text(json.dumps({
        "inherits": "Anycubic Kobra 3 Max 0.4 nozzle", "print_host": "http://192.168.10.44", "host_type": "moonraker"
    }), encoding="utf-8")
    (machine_dir / "Kobra 3 Max - Zweiter.json").write_text(json.dumps({
        "inherits": "Anycubic Kobra 3 Max 0.4 nozzle", "print_host": "192.168.10.45"
    }), encoding="utf-8")
    (machine_dir / "Creality K2.json").write_text(json.dumps({
        "inherits": "Creality K2 0.4 nozzle", "print_host": "192.168.10.99"
    }), encoding="utf-8")
    orig_storage = module.storage
    module.storage = lambda: fake_orca / "orca_plugins" / "plugin_data" / "kobra"
    try:
        multi = call(141, "printer")["result"]
        assert multi["address"] == "192.168.10.44"
        assert [p["address"] for p in multi["printers"]] == ["192.168.10.44", "192.168.10.45"]
        # Native preset_bundle().printers API finds Kobra 3 Max presets without filesystem access
        native_list = [
            types.SimpleNamespace(name="Creality K2", config_value={"printer_model": "Creality K2", "print_host": "192.168.10.99"}.get),
            types.SimpleNamespace(name="Kobra 3 Max - LAN", config_value={"inherits": "Anycubic Kobra 3 Max 0.4 nozzle", "print_host": "192.168.10.45"}.get),
            types.SimpleNamespace(name="Kobra 3 Max - Rinkhals", config_value={"printer_model": "Anycubic Kobra 3 Max", "host_type": "moonraker", "print_host": "http://192.168.10.44"}.get),
        ]
        native_collection = types.SimpleNamespace(size=lambda: len(native_list), preset=lambda idx: native_list[idx])
        orig_bundle = app.host.preset_bundle
        app.host.preset_bundle = lambda: types.SimpleNamespace(current_printer_preset=lambda: preset, printers=native_collection)
        try:
            native_found = call(143, "printer")["result"]
            assert native_found["address"] == "192.168.10.44"
            assert [p["address"] for p in native_found["printers"]] == ["192.168.10.44", "192.168.10.45"]
            # _declare_permissions declares SSDP multicast + known Kobra host once
            perm_calls = []
            orig_req = app.request_permissions
            app.request_permissions = lambda **kw: perm_calls.append(kw)
            try:
                module._declare_permissions()
            finally:
                app.request_permissions = orig_req
            assert perm_calls and perm_calls[0]["threading"] is True
            assert "http://239.255.255.250" in perm_calls[0]["network"]
            assert "http://192.168.10.44" in perm_calls[0]["network"]
        finally:
            app.host.preset_bundle = orig_bundle

        # SSDP parser accepts Kobra 3 Max (modelId 20026), ignores Kobra S1, never leaks token
        ssdp_k3m = (
            b"HTTP/1.1 200 OK\r\nST: ac:3dprinter:fdm\r\n"
            b"LOCATION: http://192.168.10.88:18910/info?cn=SECRET&ctrlType=lan&deviceName=Anycubic+Kobra+3+Max&modelId=20026&modelName=Anycubic+Kobra+3+Max&token=TOPSECRET\r\n\r\n"
        )
        ssdp_s1 = (
            b"HTTP/1.1 200 OK\r\nST: ac:3dprinter:fdm\r\n"
            b"LOCATION: http://192.168.10.89:18910/info?modelId=20025&modelName=Anycubic+Kobra+S1\r\n\r\n"
        )
        parsed = module._parse_ssdp_kobra3_max("192.168.10.88", ssdp_k3m)
        assert parsed == {"address": "192.168.10.88", "preset": "Anycubic Kobra 3 Max"}
        assert "TOPSECRET" not in repr(parsed) and "SECRET" not in repr(parsed)
        assert module._parse_ssdp_kobra3_max("192.168.10.89", ssdp_s1) is None

        # scan_printers merges presets + SSDP without making any per-IP HTTP connections
        with patch.object(module, "_ssdp_discover_kobra3_max", return_value=[parsed]):
            scanned = call(142, "scan_printers")["result"]
            assert [p["address"] for p in scanned] == ["192.168.10.44", "192.168.10.45", "192.168.10.88"]

        # PermissionError during SSDP still returns preset printers if available, or surfaces a clear message if none
        with patch.object(module, "_ssdp_discover_kobra3_max", side_effect=PermissionError("denied")):
            scanned_perm = call(144, "scan_printers")["result"]
            assert [p["address"] for p in scanned_perm] == ["192.168.10.44", "192.168.10.45"]
    finally:
        module.storage = orig_storage
    with patch.object(module, "_ssdp_discover_kobra3_max", side_effect=PermissionError("denied")):
        blocked_scan = call(145, "scan_printers")
        assert "239.255.255.250" in blocked_scan.get("error", ""), blocked_scan
    with patch.object(module.http.client, "HTTPConnection", LocalConnection):
        info = call(1, "current")["result"]
        assert info["plate"] == 3 and info["name"] == "Smoke-Platte-3.gcode"
        assert base64.b64decode(call(2, "read", revision=info["revision"], offset=0)["result"]) == GCODE
        assert base64.b64decode(call(3, "top", revision=info["revision"])["result"]) == PNG
        assert "error" in call(4, "read", revision="stale", offset=0)
        assert "error" in call(5, "begin", name="probe.kobra-fixed.gcode", size=len(GCODE), printer="8.8.8.8")
        token = call(6, "begin", name="probe.kobra-fixed.gcode", size=len(GCODE), printer="192.168.10.44", mode="moonraker")["result"]
        assert "error" in call(7, "finish", token=token)
        assert call(8, "chunk", token=token, bytes=base64.b64encode(GCODE).decode())["result"] == len(GCODE)
        assert "error" in call(37, "start_print", token=token)
        assert not starts
        uploaded = call(9, "finish", token=token)["result"]
        assert uploaded["name"] in uploads
        assert not starts
        assert call(38, "start_print", token=uploaded["start_token"])["result"] == uploaded["name"]
        assert starts == [uploaded["name"]]
        assert "error" in call(39, "start_print", token=uploaded["start_token"])
        assert "error" in call(40, "begin", name="original.gcode", size=len(GCODE), printer="192.168.10.44", mode="moonraker")
        corrupt = True
        token = call(41, "begin", name="probe.kobra-fixed.gcode", size=len(GCODE), printer="192.168.10.44", mode="moonraker")["result"]
        call(42, "chunk", token=token, bytes=base64.b64encode(GCODE).decode())
        assert "andere Dateidaten" in call(43, "finish", token=token)["error"]
        assert len(starts) == 1
        assert list(uploads)[-1] != uploaded["name"]
        assert re.search(r"-[a-f0-9]{32}\.gcode$", uploaded["name"])
        project = call(48, "current_project")["result"]
        assert [p["plate"] for p in project["plates"]] == [3, 7]
        assert [p["name"] for p in project["plates"]] == ["Smoke-Platte-3.gcode", "Smoke-Platte-7.gcode"]
        encoded = call(49, "project_read", revision=project["revision"], plate=7, offset=0)["result"]
        assert base64.b64decode(encoded) == GCODE.replace(b"X1", b"X7")
        assert "error" in call(50, "project_read", revision=project["revision"], plate=4, offset=0)
        corrupt = False
        del progress[:-5]
        assert [event["stage"] for event in progress] == ["detect", "check_status", "transfer", "response", "verify"]
        moon_probe = call(15, "probe", printer="192.168.10.44")["result"]
        assert moon_probe["mode"] == "moonraker" and moon_probe["availability"] == "ready"
        assert moon_probe["camera"] == "http://192.168.10.44/webcam/?action=stream"
        assert moon_probe["telemetry"]["extruder"]["temp"] == 254.6
        assert moon_probe["telemetry"]["bed"]["target"] == 80
        assert moon_probe["telemetry"]["ace"]["tool"] == 1 and len(moon_probe["telemetry"]["ace"]["slots"]) == 4
        stock_probe = call(16, "probe", printer="192.168.10.45")
        assert stock_probe["result"]["mode"] == "stock" and stock_probe["result"]["availability"] == "ready"
        assert stock_probe["result"]["camera"] is None and stock_probe["result"]["telemetry"]["state"] == "standby"
        assert "LAN-TEST" not in repr(stock_probe)
        progress.clear()
        token = call(17, "begin", name="probe.kobra-fixed.gcode", size=len(GCODE), printer="192.168.10.45", mode="stock")["result"]
        call(18, "chunk", token=token, bytes=base64.b64encode(GCODE).decode())
        stock = call(19, "finish", token=token)["result"]
        assert stock["mode"] == "stock" and stock["name"] in uploads
        assert [event["stage"] for event in progress] == ["detect", "check_status", "transfer", "response"]
        before = set(uploads)
        for state in ("printing", "paused", None, ["invalid"]):
            printer_state = state
            result = call(60, "probe", printer="192.168.10.44")["result"]
            assert result["availability"] == ("busy" if isinstance(state, str) else "unknown")
            assert result["camera"] == "http://192.168.10.44/webcam/?action=stream"
            if state == "printing":
                job = result["telemetry"]["job"]
                assert job["filename"] == "Demo-Platte-2.kobra-fixed.gcode"
                assert job["progress"] == 42.0 and job["layer"] == 12 and job["total_layers"] == 60
                assert job["current_object"] == "Cover.stl" and job["filament_m"] == 12.45
            token = call(61, "begin", name="blocked.kobra-fixed.gcode", size=len(GCODE), printer="192.168.10.44", mode="moonraker")["result"]
            call(62, "chunk", token=token, bytes=base64.b64encode(GCODE).decode())
            assert "Upload gesperrt" in call(63, "finish", token=token)["error"]
        printer_state = "standby"
        for state in ("busy", None):
            stock_info["state"] = state
            token = call(61, "begin", name="blocked.kobra-fixed.gcode", size=len(GCODE), printer="192.168.10.45", mode="stock")["result"]
            call(62, "chunk", token=token, bytes=base64.b64encode(GCODE).decode())
            assert "Upload gesperrt" in call(63, "finish", token=token)["error"]
        stock_info["state"] = "free"
        assert set(uploads) == before
        stock_info["fileUploadurl"] = "http://192.168.10.99:18910/gcode_upload?s=LAN-TEST"
        assert call(20, "probe", printer="192.168.10.45")["result"]["mode"] == "stock_offline"
        stock_info["fileUploadurl"] = "http://192.168.10.45:18910/gcode_upload?s=LAN-TEST"
        stock_info["ctrlType"] = "cloud"
        assert call(21, "probe", printer="192.168.10.45")["result"]["mode"] == "stock_offline"
        stock_info["modelId"] = 20025
        assert call(22, "probe", printer="192.168.10.45")["result"]["mode"] == "unknown"
        # Verify large-file HEAD + Range check succeeds even when /server/files/metadata returns 404
        metadata_404 = True
        big_gcode = b"; HEADER_BLOCK_START\n; HEADER_BLOCK_END\n" + (b"G1 X10 Y20 E0.1\n" * 6000) + b"; referenced_tools = 0,1,2,3\n"
        orig_thresh = module.RANGE_VERIFY_THRESHOLD
        module.RANGE_VERIFY_THRESHOLD = 4096
        try:
            tok = call(80, "begin", name="big-plate-1.kobra-fixed.gcode", size=len(big_gcode), printer="192.168.10.44", mode="moonraker")["result"]
            assert call(81, "chunk", token=tok, bytes=base64.b64encode(big_gcode).decode())["result"] == len(big_gcode)
            big_res = call(82, "finish", token=tok)["result"]
            assert big_res["name"] in uploads
            # Verify start_print also succeeds when /server/files/metadata returns 404
            assert call(83, "start_print", token=big_res["start_token"])["result"] == big_res["name"]
            # Second sequential upload right after works cleanly too
            tok2 = call(84, "begin", name="big-plate-2.kobra-fixed.gcode", size=len(big_gcode), printer="192.168.10.44", mode="moonraker")["result"]
            assert call(85, "chunk", token=tok2, bytes=base64.b64encode(big_gcode).decode())["result"] == len(big_gcode)
            big_res2 = call(86, "finish", token=tok2)["result"]
            assert big_res2["name"] in uploads
            # Corrupt large file is caught by Range verification
            corrupt = True
            tok3 = call(87, "begin", name="big-corrupt.kobra-fixed.gcode", size=len(big_gcode), printer="192.168.10.44", mode="moonraker")["result"]
            assert call(88, "chunk", token=tok3, bytes=base64.b64encode(big_gcode).decode())["result"] == len(big_gcode)
            assert "andere Dateidaten" in call(89, "finish", token=tok3)["error"]
        finally:
            corrupt = False
            metadata_404 = False
            module.RANGE_VERIFY_THRESHOLD = orig_thresh
        assert not list(folder.glob("send-*.part"))
    save_destination = folder / "benutzerdefiniert.gcode"
    token = call(52, "save_begin", target=str(save_destination), size=len(GCODE))["result"]
    call(53, "save_chunk", token=token, bytes=base64.b64encode(GCODE).decode())
    assert call(54, "save_finish", token=token)["result"] == save_destination.name
    assert save_destination.read_bytes() == GCODE
    token = call(55, "save_begin", target=str(save_destination), size=len(GCODE))["result"]
    call(56, "save_chunk", token=token, bytes=base64.b64encode(GCODE.replace(b"X1", b"X2")).decode())
    assert "existiert bereits" in call(57, "save_finish", token=token)["error"]
    assert save_destination.read_bytes() == GCODE
    save_destination.unlink()
    original = folder / "original.gcode"
    original.write_bytes(GCODE)
    context = types.SimpleNamespace(step=1, config_value=lambda _: "Anycubic Kobra 3 Max",
        gcode_path=str(original), host="File", output_name="manual.gcode", cancelled=lambda: False)
    assert module.KobraExport().execute(context)[0] == "ok"
    assert call(10, "recent")["result"]["name"] == "manual.gcode"
    # Verify MCP-sourced recent.json is never returned as stale fallback and PermissionError surfaces clearly.
    (folder / "recent.json").write_text(json.dumps({"name": "old.gcode", "size": 10, "revision": "a" * 32, "source": "mcp"}), encoding="utf-8")
    assert call(11, "recent")["result"] is None
    real_conn = module.http.client.HTTPConnection
    class BlockedConn:
        def __init__(self, *a, **kw): pass
        def request(self, *a, **kw): raise PermissionError("audit permission required")
        def close(self): pass
    module.http.client.HTTPConnection = BlockedConn
    try:
        blocked = call(12, "current")
        assert "127.0.0.1" in blocked.get("error", ""), blocked
    finally:
        module.http.client.HTTPConnection = real_conn
    assert hashlib.sha256(original.read_bytes()).digest() == hashlib.sha256(GCODE).digest()
    assert len([file for file in folder.glob("*.gcode") if re.fullmatch(r"[a-f0-9]{32}\.gcode", file.name)]) == 1
    # Standard OrcaSlicer fallback (no MCP): read sliced plates from orcaslicer_model temp dir.
    fake_temp = folder / "fake_orcaslicer_model"
    meta_dir = fake_temp / "Thu_Dec_24" / "19_14_46#99999#1" / "Metadata"
    meta_dir.mkdir(parents=True)
    p0_gcode = b"; printing object Wuerfel\nG1 X1 Y1 E1\n; stop printing object\n"
    p1_gcode = b"; printing object Flitzer\nG1 X2 Y2 E2\nG1 X3 Y3 E3\n; stop printing object\n"
    (meta_dir / ".99999.0.gcode").write_bytes(p0_gcode)
    (meta_dir / ".99999.1.gcode").write_bytes(p1_gcode)
    single = module.export_from_orca_temp(folder, all_plates=False, project_name="", temp_root=fake_temp, pid=99999)
    assert single and single["source"] == "temp" and single["name"].endswith(".gcode")
    multi = module.export_from_orca_temp(folder, all_plates=True, project_name="MesseSet", temp_root=fake_temp, pid=99999)
    assert multi and [p["plate"] for p in multi["plates"]] == [1, 2]
    assert multi["plates"][0]["name"] == "MesseSet-Platte-1.gcode"
    assert multi["plates"][1]["name"] == "MesseSet-Platte-2.gcode"
    server.shutdown()
print("Python: OrcaMCP-Export, Draufsicht, Dateihook, LAN-Validierung, Moonraker- und Anycubic-LAN-Upload geprüft.")
