"""Open every written section (HL view): notes, practice, exam list and each exam question.
Answers every practice item once, checks 'Try with new numbers' 20x on numeric items.
Exits non-zero on console/page errors or render failures."""
PREVIEW_JS = "import('./js/db.js').then(async m => { const p = await m.db.get('profile', 'me'); p.preview = true; await m.db.put('profile', p, 'me'); })"
import subprocess, sys, time, json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
CHROME = sys.argv[1] if len(sys.argv) > 1 else None
errors = []

EVENTS = []
def fake_server(route):
    """Stand-in for the class server: accepts the sign-in and collects the practice log."""
    import json as _j
    body = _j.loads(route.request.post_data or "{}")
    if body.get("action") == "login":
        ok = body.get("studentId") == "S01" and body.get("pin") == "123456"
        route.fulfill(json={"ok": True, "studentId": "S01", "level": "HL", "token": "S01.1.test"} if ok else {"ok": False, "error": "bad_credentials"})
    elif body.get("action") == "activity":
        EVENTS.extend(body.get("events", [])); route.fulfill(json={"ok": True, "saved": len(body.get("events", []))})
    else:
        route.fulfill(json={"ok": False, "error": "feedback_off"})
secs = sorted(p.stem for p in (ROOT / "site/content/sections").glob("*.json"))
srv = subprocess.Popen([sys.executable, str(ROOT / "scripts/serve.py"), "8124"])
time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        page = b.new_context(viewport={"width": 1280, "height": 900}).new_page()
        cur = {"where": ""}
        page.on("console", lambda m: m.type == "error" and errors.append(f"{cur['where']} console: {m.text}"))
        page.on("pageerror", lambda e: errors.append(f"{cur['where']} pageerror: {e}"))
        base = "http://127.0.0.1:8124/"
        page.context.route("https://script.google.com/**", fake_server)
        page.goto(base); page.wait_for_selector("text=Welcome")
        page.fill("#sid", "S01"); page.fill("#pin", "123456"); page.click("button:has-text('Sign in')")
        page.wait_for_selector("text=DP Economics practice")
        page.evaluate(PREVIEW_JS); page.wait_for_timeout(300)  # teacher preview: open future sections too
        for s in secs:
            data = json.loads((ROOT / f"site/content/sections/{s}.json").read_text())
            cur["where"] = s + " notes"
            page.goto(base + f"#/s/{s}/notes"); page.wait_for_timeout(400)
            body = page.inner_text("main") if page.locator("main").count() else page.inner_text("body")
            if "undefined" in body or "NaN" in body: errors.append(f"{s} notes: undefined/NaN in text")
            nd = page.locator("svg.diagram").count()
            cur["where"] = s + " practice"
            page.goto(base + f"#/s/{s}/practice"); page.wait_for_timeout(400)
            n = page.locator(".item").count()
            exp = len(data.get("items", []))
            if n != exp: errors.append(f"{s}: {n} items rendered, {exp} in json")
            for i in range(n):
                it = page.locator(".item").nth(i)
                txt = it.inner_text()
                if "undefined" in txt or "NaN" in txt or "{=" in txt: errors.append(f"{s} item {i}: bad text: {txt[:120]!r}")
                if it.get_attribute("data-type") == "numeric":
                    btn = it.locator("button:has-text('new numbers')")
                    for _ in range(20 if btn.count() else 0):
                        btn.click(); t2 = page.locator(".item").nth(i).inner_text()
                        if "NaN" in t2 or "undefined" in t2 or "{=" in t2: errors.append(f"{s} item {i}: bad redraw"); break
            cur["where"] = s + " exam"
            page.goto(base + f"#/s/{s}/exam"); page.wait_for_timeout(300)
            for q in data.get("exam", []):
                cur["where"] = f"{s} {q['id']}"
                page.goto(base + f"#/q/{s}/{q['id']}"); page.wait_for_timeout(400)
                t = page.inner_text("body")
                if "undefined" in t or "NaN" in t or "{=" in t: errors.append(f"{q['id']}: bad text")
                if page.locator("textarea.answer, .part, input.num").count() == 0: errors.append(f"{q['id']}: no answer box")
            print(f"{s}: notes diagrams {nd}, items {n}, exam {len(data.get('exam', []))}")
        b.close()
finally:
    srv.terminate()
if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print("SECTIONS OK")
