#!/usr/bin/env python3
"""Embed apps_script/dashboard.src.html into apps_script/Code.gs as the DASHBOARD_HTML string.

Usage: python scripts/embed_dashboard.py
The teacher pastes one file (Code.gs) into the Apps Script editor, so the page travels inside it.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
html = (ROOT / "apps_script" / "dashboard.src.html").read_text(encoding="utf-8")
code_path = ROOT / "apps_script" / "Code.gs"
code = code_path.read_text(encoding="utf-8")
# json.dumps gives a valid JavaScript string; "</" is split so the editor never sees a closing script tag.
literal = json.dumps(html, ensure_ascii=True).replace("</", "<\\/")
block = "/*DASHBOARD_START*/\nvar DASHBOARD_HTML = " + literal + ";\n/*DASHBOARD_END*/"
new, n = re.subn(r"/\*DASHBOARD_START\*/.*?/\*DASHBOARD_END\*/", lambda m: block, code, flags=re.S)
assert n == 1, "markers not found in Code.gs"
code_path.write_text(new, encoding="utf-8")
print(f"Embedded dashboard: {len(html)} characters")
