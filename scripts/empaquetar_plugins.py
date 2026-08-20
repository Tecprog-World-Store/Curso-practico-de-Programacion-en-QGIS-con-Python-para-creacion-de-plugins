from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"
DIST = ROOT / "dist_plugins"
DIST.mkdir(exist_ok=True)

for folder in sorted(PLUGINS.iterdir()):
    if not folder.is_dir() or not folder.name.startswith("tw_"):
        continue
    out = DIST / f"{folder.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in folder.rglob("*"):
            if p.is_file() and "__pycache__" not in str(p):
                z.write(p, arcname=str(Path(folder.name) / p.relative_to(folder)))
    print(out)
