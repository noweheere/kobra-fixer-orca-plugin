import base64
import hashlib
import json
import os
import sys
import tempfile
import threading
import types
import zipfile
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent
GCODE = b"; HEADER_BLOCK_START\n; HEADER_BLOCK_END\nG1 X1\n"
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a0dQAAAAASUVORK5CYII=")
identity = {"pid": os.getpid(), "port": 13618, "instance_id": "test-instance", "project": {"name": "Smoke"}}
uploads = {}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def send_json(self, status, payload):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode())

    def do_GET(self):
        if self.path == "/mcp":
            self.send_json(200, {"instance": identity})
            return
        assert urlsplit(self.path).path == "/server/files/metadata"
        name, = parse_qs(urlsplit(self.path).query)["filename"]
        self.send_json(200, {"result": {"filename": name, "size": uploads[name]}})

    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        if self.path == "/mcp":
            request = json.loads(body)
            assert request["params"]["name"] == "export_gcode"
            assert request["params"]["_meta"]["orcamcp/instance"] == identity["instance_id"]
            with zipfile.ZipFile(request["params"]["arguments"]["output_path"], "w", zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("Metadata/plate_3.gcode", GCODE)
                archive.writestr("Metadata/top_3.png", PNG)
            self.send_json(200, {"result": {"content": [{"text": json.dumps({"status": "success"})}]}})
            return
        assert self.path == "/server/files/upload"
        assert b'name="print"\r\n\r\nfalse' in body and GCODE in body
        name = body.split(b'filename="', 1)[1].split(b'"', 1)[0].decode()
        uploads[name] = len(GCODE)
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

    def local_http(host, port=None, **options):
        assert (host, port) in {("127.0.0.1", 13618), ("192.168.10.44", None)}
        return real_http("127.0.0.1", server.server_port, **options)

    replies = {}
    received = threading.Event()
    page = module.KobraPage()

    def reply(message):
        replies[message["id"]] = message
        received.set()

    page.post_message = reply

    def call(identifier, kind, **fields):
        received.clear()
        page.on_message({"id": identifier, "type": kind, **fields})
        assert received.wait(5)
        return replies[identifier]

    assert call(11, "printer")["result"] == {"address": "192.168.10.44", "preset": preset.name}
    for invalid in ("", "https://192.168.10.44", "http://192.168.10.44:7125",
                    "http://user:pass@192.168.10.44", "http://192.168.10.44/foo", "8.8.8.8"):
        config["print_host"] = invalid
        assert call(12, "printer")["result"] is None
    config["print_host"] = "192.168.10.44:80"
    assert call(13, "printer")["result"]["address"] == "192.168.10.44"
    config["printer_model"] = "Anycubic Kobra S1"
    assert call(14, "printer")["result"] is None
    with patch.object(module.http.client, "HTTPConnection", local_http):
        info = call(1, "current")["result"]
        assert info["plate"] == 3 and info["name"] == "Smoke-Platte-3.gcode"
        assert base64.b64decode(call(2, "read", revision=info["revision"], offset=0)["result"]) == GCODE
        assert base64.b64decode(call(3, "top", revision=info["revision"])["result"]) == PNG
        assert "error" in call(4, "read", revision="stale", offset=0)
        assert "error" in call(5, "begin", name="probe.gcode", size=len(GCODE), printer="8.8.8.8")
        token = call(6, "begin", name="probe.gcode", size=len(GCODE), printer="192.168.10.44")["result"]
        assert "error" in call(7, "finish", token=token)
        assert call(8, "chunk", token=token, bytes=base64.b64encode(GCODE).decode())["result"] == len(GCODE)
        assert call(9, "finish", token=token)["result"]["name"] in uploads
        assert not list(folder.glob("send-*.part"))
    original = folder / "original.gcode"
    original.write_bytes(GCODE)
    context = types.SimpleNamespace(step=1, config_value=lambda _: "Anycubic Kobra 3 Max",
        gcode_path=str(original), host="File", output_name="manual.gcode", cancelled=lambda: False)
    assert module.KobraExport().execute(context)[0] == "ok"
    assert call(10, "recent")["result"]["name"] == "manual.gcode"
    assert hashlib.sha256(original.read_bytes()).digest() == hashlib.sha256(GCODE).digest()
    assert len(list(folder.glob("*.gcode"))) == 2  # manual export and its snapshot
    server.shutdown()
print("Python: OrcaMCP-Export, Draufsicht, Dateihook, LAN-Validierung und Moonraker-Upload geprüft.")
