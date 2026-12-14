"""End-to-end smoke test of the built site in Chrome.

Usage: python tests/smoke.py [chrome-path]
Serves site/ on port 8123, walks through every screen, answers items, writes an answer, checks offline mode.
Exits non-zero on any failure or console error.
"""
import subprocess, sys, time, os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
CHROME = sys.argv[1] if len(sys.argv) > 1 else None
SHOTS = ROOT / "tests" / "shots"
SHOTS.mkdir(exist_ok=True)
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

srv = subprocess.Popen([sys.executable, str(ROOT / "scripts" / "serve.py"), "8123"])
time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME) if CHROME else p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        page = ctx.new_page()
        page.on("console", lambda m: m.type == "error" and errors.append(f"console: {m.text}"))
        page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        base = "http://127.0.0.1:8123/"
        ctx.route("https://script.google.com/**", fake_server)
        page.goto(base + "#/s/E-2.7/notes")  # nothing opens before sign-in
        page.wait_for_selector("text=Welcome")
        page.fill("#sid", "s01"); page.fill("#pin", "000000"); page.click("button:has-text('Sign in')")
        page.wait_for_selector("text=not recognised")
        page.fill("#pin", "123456"); page.click("button:has-text('Sign in')")
        page.wait_for_selector("text=DP Economics practice")
        page.wait_for_timeout(500)
        page.screenshot(path=str(SHOTS / "home.png"), full_page=True)
        assert page.locator(".card.sec.open").count() >= 1, "no open section"
        # Notes
        page.goto(base + "#/s/E-2.7/notes"); page.wait_for_selector("svg.diagram")
        n_diag = page.locator("svg.diagram").count()
        print("notes diagrams:", n_diag)
        page.screenshot(path=str(SHOTS / "notes.png"), full_page=True)
        page.locator("button:has-text('Mark as read')").first.click()
        # Practice: answer each item roughly
        page.goto(base + "#/s/E-2.7/practice"); page.wait_for_selector(".item")
        items = page.locator(".item")
        cnt = items.count(); print("items:", cnt)
        for i in range(cnt):
            it = page.locator(".item").nth(i)
            t = it.get_attribute("data-type")
            if t in ("mcq",):
                it.locator("input[type=radio]").first.check()
            elif t == "multi":
                it.locator("input[type=checkbox]").first.check()
            elif t == "match":
                for s in it.locator("select").all(): s.select_option(index=1)
            elif t == "classify":
                for row in it.locator(".classify-row").all(): row.locator("button.seg").first.click()
            elif t == "numeric":
                for inp in it.locator("input.num").all(): inp.fill("1")
            elif t == "shift":
                it.locator("button.seg").nth(1).click()
                if it.locator("button.seg:has-text('Right')").is_visible(): it.locator("button.seg:has-text('Left')").click()
            elif t == "area":
                it.locator("polygon[role=button]").first.click()
            it.locator("button.check").click()
            res = it.locator(".result").inner_text()
            assert res.strip() and "every part" not in res, f"item {i} ({t}) not marked: {res}"
        page.wait_for_timeout(300)
        page.screenshot(path=str(SHOTS / "practice.png"), full_page=True)
        assert "Finished" in page.inner_text(".summary"), "summary missing"
        # P1a writer and feedback
        page.goto(base + "#/q/E-2.7/E-2.7-P1a"); page.wait_for_selector("textarea.answer")
        page.fill("textarea.answer", "A maximum price is a legal limit set below the equilibrium price. As the diagram shows, quantity supplied falls to Qs and quantity demanded rises, which leads to a shortage. Because the price cannot rise, there is non-price rationing and a parallel market. Therefore fewer units are produced than the allocatively efficient quantity, so there is a welfare loss.")
        page.locator("fieldset.checks input").first.check()
        page.click("text=Get feedback")
        page.wait_for_selector("text=Your next steps")
        page.click("text=See the model answer"); page.wait_for_selector(".card.model")
        page.screenshot(path=str(SHOTS / "feedback.png"), full_page=True)
        page.click("text=Redraft"); page.wait_for_selector("textarea.answer")
        assert "maximum price" in page.input_value("textarea.answer")
        # P2 numeric parts and written part
        page.goto(base + "#/q/E-2.7/E-2.7-P2"); page.wait_for_selector(".part")
        num = page.locator(".num-part").first
        num.locator("input.num").fill("0.5"); num.locator("button").click()
        assert "Correct" in num.locator(".result").inner_text(), "PED abs not accepted"
        page.screenshot(path=str(SHOTS / "p2.png"), full_page=True)
        page.locator("a:has-text('Write my answer')").first.click(); page.wait_for_selector("textarea.answer")
        page.fill("textarea.answer", "A tax on spending on goods and services paid to the government by producers.")
        page.click("text=Get feedback"); page.wait_for_selector("text=Checklist")
        # P3 (HL)
        page.goto(base + "#/q/E-2.7/E-2.7-P3"); page.wait_for_selector(".part")
        # Mixed, review, prep, IA
        page.goto(base + "#/mixed"); page.click("text=Start"); page.wait_for_selector(".item")
        page.goto(base + "#/review"); page.wait_for_selector("text=Key-term review")
        if page.locator("text=Show the definition").count():
            page.click("text=Show the definition"); page.click("text=I knew it")
        page.goto(base + "#/prep/SA2"); page.wait_for_selector("text=Prepare for SA2")
        page.screenshot(path=str(SHOTS / "prep.png"), full_page=True)
        for pg in ["", "/rules", "/criteria", "/checker", "/planner", "/write", "/practice", "/count", "/practice/daryn"]:
            page.goto(base + "#/ia" + pg); page.wait_for_timeout(250)
            assert "Not available" not in page.inner_text("main"), f"IA page {pg} failed"
        page.goto(base + "#/ia/planner"); page.wait_for_selector("text=My portfolio planner")
        page.screenshot(path=str(SHOTS / "ia-planner.png"), full_page=True)
        page.goto(base + "#/ia/practice/daryn"); page.fill("textarea.answer", "Efficiency efficiency efficiency. The diagram shows MSC and MSB, a negative externality, welfare loss because 600 and 900.")
        page.click("text=Check my commentary"); page.wait_for_selector("text=Checklist feedback")
        page.goto(base + "#/settings"); page.wait_for_selector("text=Export my work")
        # Practice log: queued events reach the server, without any answer text.
        page.evaluate("import('./js/track.js').then(m => m.flush())"); page.wait_for_timeout(1500)
        kinds = {e["type"] for e in EVENTS}
        assert {"open", "item", "notes", "written", "term"} <= kinds, f"log types missing: {kinds}"
        assert all("text" not in e and "response" not in e for e in EVENTS), "answer text must not be logged"
        assert any(e["type"] == "item" and e["sectionId"] == "E-2.7" and 0 <= e["score"] <= 1 for e in EVENTS)
        assert len({e["eid"] for e in EVENTS}) == len(EVENTS), "an event was sent twice"
        assert page.evaluate("import('./js/db.js').then(m => m.db.all('syncQueue')).then(q => q.length)") == 0, "queue not emptied"
        print("log events:", len(EVENTS), sorted(kinds))
        # Offline: the service worker should serve everything.
        page.goto(base); page.wait_for_timeout(1500)
        page.evaluate("navigator.serviceWorker.ready")
        page.wait_for_timeout(1500)
        ctx.set_offline(True)
        page.reload(); page.wait_for_selector("text=DP Economics practice")
        page.goto(base + "#/s/E-2.7/notes"); page.wait_for_selector("svg.diagram")
        page.goto(base + "#/s/E-2.7/practice"); page.wait_for_selector(".item")
        first = page.locator(".item").first
        if first.get_attribute("data-type") == "mcq":
            first.locator("input[type=radio]").first.check(); first.locator("button.check").click(); page.wait_for_timeout(300)
            assert page.evaluate("import('./js/db.js').then(m => m.db.all('syncQueue')).then(q => q.length)") >= 1, "offline work not queued"
        print("offline ok")
        ctx.set_offline(False)
        # SL view hides HL content
        page.goto(base + "#/settings"); page.select_option("#lvl", "SL"); page.wait_for_timeout(300)
        page.goto(base + "#/s/E-2.7/practice"); page.wait_for_selector(".item")
        sl_items = page.locator(".item").count()
        assert sl_items < cnt, f"SL sees {sl_items} items, HL {cnt}"
        page.goto(base + "#/s/E-2.7/exam"); page.wait_for_selector("h1")
        assert "Paper 3" not in page.inner_text("main"), "SL sees Paper 3"
        print("SL items:", sl_items)
        page.screenshot(path=str(SHOTS / "sl-exam.png"), full_page=True)
        b.close()
finally:
    srv.terminate()
real = [e for e in errors if "favicon" not in e]
if real:
    print("\n".join(real)); sys.exit(1)
print("SMOKE OK")
