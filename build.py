import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
html = (ROOT / "fixer.html").read_text(encoding="utf-8")
css = (ROOT / "fixer.css").read_text(encoding="utf-8-sig")
template = (ROOT / "plugin.py.in").read_text(encoding="utf-8")
assert html.count("/* ORCA_FIXER_CSS */") == 1
assert template.count("__EMBEDDED_HTML__") == 1
html = html.replace("/* ORCA_FIXER_CSS */", css.strip())
(ROOT / "kobra-fixer-orca.py").write_text(
    template.replace("__EMBEDDED_HTML__", json.dumps(html, ensure_ascii=False)),
    encoding="utf-8",
)
