import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOCAL_FILE = ROOT / "kobra-fixer-orca.py"
HUB_FILENAME = "kobra_fixer_orca_any.py"


def main():
    parser = argparse.ArgumentParser(description="Build the Kobra Fixer Orca plugin.")
    parser.add_argument("--hub-dir", type=Path, help="Also write the universal Orca Cloud upload file here.")
    args = parser.parse_args()
    html = (ROOT / "fixer.html").read_text(encoding="utf-8")
    css = (ROOT / "fixer.css").read_text(encoding="utf-8-sig")
    localization = (ROOT / "localization.js").read_text(encoding="utf-8")
    template = (ROOT / "plugin.py.in").read_text(encoding="utf-8")
    assert html.count("/* ORCA_FIXER_CSS */") == 1
    assert html.count("/* ORCA_FIXER_LOCALIZATION */") == 1
    assert template.count("__EMBEDDED_HTML__") == 1
    html = html.replace("/* ORCA_FIXER_CSS */", css.strip())
    html = html.replace("/* ORCA_FIXER_LOCALIZATION */", localization.strip())
    plugin = template.replace("__EMBEDDED_HTML__", json.dumps(html, ensure_ascii=False))
    LOCAL_FILE.write_text(plugin, encoding="utf-8")
    if args.hub_dir:
        args.hub_dir.mkdir(parents=True, exist_ok=True)
        (args.hub_dir / HUB_FILENAME).write_text(plugin, encoding="utf-8")


if __name__ == "__main__":
    main()
