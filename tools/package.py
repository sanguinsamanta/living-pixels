"""Zip every folder in wallpapers/ into downloads/, ready to drag into Lively.

Run from anywhere:  python tools/package.py
"""
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["index.html", "LivelyInfo.json", "LivelyProperties.json", "thumbnail.jpg"]

(ROOT / "downloads").mkdir(exist_ok=True)
for folder in sorted((ROOT / "wallpapers").iterdir()):
    if not folder.is_dir():
        continue
    title = json.loads((folder / "LivelyInfo.json").read_text(encoding="utf-8"))["Title"]
    target = ROOT / "downloads" / f"{title.replace(' ', '-')}-Lively.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for name in FILES:                      # Lively needs these at the top level of the zip
            z.write(folder / name, name)
    print(f"{target.name}  {target.stat().st_size // 1024} KB")
