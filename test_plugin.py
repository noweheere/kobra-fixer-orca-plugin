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
            self.send_response(200)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        if self.path == "/printer/objects/query?print_stats":
            self.send_json(200, {"result": {"status": {"print_stats": {"state": printer_state}}}})
            return
        assert urlsplit(self.path).path == "/server/files/metadata"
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
        assert b'name="print"\r\n\r\nfalse' in body and GCODE in body
        name = body.split(b'filename="', 1)[1].split(b'"', 1)[0].decode()
        uploads[name] = len(GCODE)
        fixed = GCODE.replace(b"G1 X1", b"G1 X2") if corrupt else GCODE
        stored[name] = b"; processed by MmuAcePatcher\n" + fixed + b"; referenced_tools = 0\n"
        self.send_json(201, {"result": {"item": {"root": "gcodes", "path": name, "size": len(GCODE)},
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
                ("127.0.0.1", 13618), ("192.168.10.44", 80),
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
    assert call(11, "printer")["result"] == {"address": "192.168.10.44", "preset": preset.name}
    for invalid in ("", "https://192.168.10.44", "http://192.168.10.44:7125",
                    "http://user:pass@192.168.10.44", "http://192.168.10.44/foo", "8.8.8.8"):
        config["print_host"] = invalid
        assert call(12, "printer")["result"] is None
    config["print_host"] = "192.168.10.44:80"
    assert call(13, "printer")["result"]["address"] == "192.168.10.44"
    config["printer_model"] = "Anycubic Kobra S1"
    assert call(14, "printer")["result"] is None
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
        assert call(15, "probe", printer="192.168.10.44")["result"]["mode"] == "moonraker"
        stock_probe = call(16, "probe", printer="192.168.10.45")
        assert stock_probe["result"] == {"mode": "stock", "availability": "ready", "camera": None} and "LAN-TEST" not in repr(stock_probe)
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
            if result["availability"] == "busy":
                assert result["camera"] == "http://192.168.10.44/webcam/?action=stream"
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
    assert hashlib.sha256(original.read_bytes()).digest() == hashlib.sha256(GCODE).digest()
    assert len([file for file in folder.glob("*.gcode") if re.fullmatch(r"[a-f0-9]{32}\.gcode", file.name)]) == 1
    server.shutdown()
print("Python: OrcaMCP-Export, Draufsicht, Dateihook, LAN-Validierung, Moonraker- und Anycubic-LAN-Upload geprüft.")
