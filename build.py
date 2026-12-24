import argparse
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOCAL_FILE = ROOT / "kobra-fixer-orca.py"
HUB_FILENAME = "kobra_fixer_orca_any.py"
ICON_FILE = ROOT / "kobra-fixer-tab-icon.png"
CAMERA_PLACEHOLDER_FILE = ROOT / "kobra-camera-placeholder.webp"


def main():
    parser = argparse.ArgumentParser(description="Build the Kobra Fixer Orca plugin.")
    parser.add_argument("--hub-dir", type=Path, help="Also write the universal Orca Cloud upload file here.")
    args = parser.parse_args()
    html = (ROOT / "fixer.html").read_text(encoding="utf-8")
    css = (ROOT / "fixer.css").read_text(encoding="utf-8-sig")
    localization = (ROOT / "localization.js").read_text(encoding="utf-8")
    template = (ROOT / "plugin.py.in").read_text(encoding="utf-8")
    icon_b64 = base64.b64encode(ICON_FILE.read_bytes()).decode("ascii")
    icon_data_url = f"data:image/png;base64,{icon_b64}"
    placeholder_b64 = base64.b64encode(CAMERA_PLACEHOLDER_FILE.read_bytes()).decode("ascii")
    placeholder_data_url = f"data:image/webp;base64,{placeholder_b64}"
    assert html.count("/* ORCA_FIXER_CSS */") == 1
    assert html.count("/* ORCA_FIXER_LOCALIZATION */") == 1
    assert "/* ORCA_FIXER_ICON_DATA_URL */" in html
    assert "/* ORCA_FIXER_CAMERA_PLACEHOLDER_DATA_URL */" in html
    assert template.count("__EMBEDDED_HTML__") == 1
    assert template.count("__EMBEDDED_ICON_B64__") == 1
    html = html.replace("/* ORCA_FIXER_CSS */", css.strip())
    html = html.replace("/* ORCA_FIXER_LOCALIZATION */", localization.strip())
    html = html.replace("/* ORCA_FIXER_ICON_DATA_URL */", icon_data_url)
    html = html.replace("/* ORCA_FIXER_CAMERA_PLACEHOLDER_DATA_URL */", placeholder_data_url)
    plugin = template.replace("__EMBEDDED_HTML__", json.dumps(html, ensure_ascii=False))
    plugin = plugin.replace("__EMBEDDED_ICON_B64__", json.dumps(icon_b64, ensure_ascii=False))
    LOCAL_FILE.write_text(plugin, encoding="utf-8")
    if args.hub_dir:
        args.hub_dir.mkdir(parents=True, exist_ok=True)
        (args.hub_dir / HUB_FILENAME).write_text(plugin, encoding="utf-8")


if __name__ == "__main__":
    main()
