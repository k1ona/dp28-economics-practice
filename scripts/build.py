#!/usr/bin/env python3
"""Build the static site into site/ and write the offline pre-cache manifest.

Usage: python scripts/build.py
Only sections with a content file in content/sections/ are listed in available.json; the app
opens each one on its date from content/course.json.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app"
CONTENT = ROOT / "content"
SITE = ROOT / "site"
BUDGET_BYTES = 40 * 1024 * 1024
TOP_FILES = ["course.json", "assessments.json", "markbands.json", "ia.json"]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    if SITE.exists():
        shutil.rmtree(SITE)
    shutil.copytree(APP, SITE)
    out = SITE / "content"
    (out / "sections").mkdir(parents=True)
    for name in TOP_FILES:
        shutil.copy2(CONTENT / name, out / name)
    available = []
    for f in sorted((CONTENT / "sections").glob("*.json")):
        shutil.copy2(f, out / "sections" / f.name)
        available.append(f.stem)
    (out / "available.json").write_text(json.dumps({"sections": available}, indent=1) + "\n", encoding="utf-8")

    files = []
    for p in sorted(SITE.rglob("*")):
        if not p.is_file() or p.name in ("sw.js", "precache-manifest.json") or p.name.startswith("."):
            continue
        files.append({"path": p.relative_to(SITE).as_posix(), "bytes": p.stat().st_size, "sha256": sha(p)})
    total = sum(f["bytes"] for f in files)
    if total > BUDGET_BYTES:
        print(f"ERROR total cached size {total / 1e6:.1f} MB exceeds the budget")
        return 1
    version = hashlib.sha256("".join(f["sha256"] for f in files).encode()).hexdigest()[:12]
    (SITE / "precache-manifest.json").write_text(json.dumps({"version": version, "files": files}, indent=1) + "\n", encoding="utf-8")
    sw = (SITE / "sw.js").read_text(encoding="utf-8").replace("__VERSION__", version)
    (SITE / "sw.js").write_text(sw, encoding="utf-8")
    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built site/ · version {version} · {len(files)} files · {total / 1e6:.2f} MB · sections: {', '.join(available) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
