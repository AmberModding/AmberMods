"""Packs the built mods into dist/: a folder per mod and AmberMods.zip.

usage: python tools/package.py [build_dir]
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"


def main():
    build = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "build"
    shutil.rmtree(DIST, ignore_errors=True)
    for manifest in sorted(ROOT.glob("mods/*/mod.json")):
        mod = json.loads(manifest.read_text(encoding="utf-8"))
        out = DIST / "mods" / mod["id"]
        shutil.copytree(manifest.parent, out, ignore=shutil.ignore_patterns("src", "build", "CMakeLists.txt", "as.predefined"))
        for lib in mod["native"]:
            (out / lib).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(build / Path(lib).name, out / lib)
        print(mod["id"], mod["version"])
    shutil.make_archive(str(DIST / "AmberMods"), "zip", DIST / "mods")


if __name__ == "__main__":
    main()
