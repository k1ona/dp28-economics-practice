"""Helpers for writing section content files (diagram builders and item shorthands)."""
import json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "sections")

def save(sec):
    path = os.path.join(OUT, f"{sec['id']}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(sec, f, indent=1, ensure_ascii=False)
    print("wrote", path, len(sec.get("items", [])), "items", len(sec.get("exam", [])), "exam")

# A standard linear market on a 10 x 10 grid: D: P = 9 - 0.8Q, S: P = 1 + 0.8Q, equilibrium Q = 5, P = 5.
D = {"id": "D", "label": "D", "color": "d", "pts": [[0, 9], [11.25, 0]]}
S = {"id": "S", "label": "S", "color": "s", "pts": [[0, 1], [12, 10.6]]}
E0 = {"x": 5, "y": 5, "xTick": "Qe", "yTick": "Pe"}

def mcq(id, prompt, options, explanation=None, hl=False):
    """options: list of (text, correct, why)."""
    it = {"id": id, "type": "mcq", "prompt": prompt, "options": [{"text": t, "correct": c, "why": w} for t, c, w in options]}
    if explanation: it["explanation"] = explanation
    if hl: it["hl"] = True
    return it

def multi(id, prompt, options, explanation=None, hl=False):
    it = mcq(id, prompt, options, explanation, hl); it["type"] = "multi"; return it

def classify(id, prompt, categories, statements, hl=False):
    it = {"id": id, "type": "classify", "prompt": prompt, "categories": [{"id": a, "label": b} for a, b in categories],
          "statements": [{"text": t, "cat": c, "why": w} for t, c, w in statements]}
    if hl: it["hl"] = True
    return it

def match(id, prompt, pairs, hl=False):
    it = {"id": id, "type": "match", "prompt": prompt, "pairs": [{"left": l, "right": r} for l, r in pairs]}
    if hl: it["hl"] = True
    return it

def shift(id, event, curve, direction, explanation, market=None, labels=None, hl=False, prompt=None):
    it = {"id": id, "type": "shift", "prompt": prompt or "What happens in this market? Choose, then watch the diagram.",
          "event": event, "market": market or {"a": 8, "b": 0.8, "c": 2, "d": 0.8, "w": 10, "h": 10},
          "answer": {"curve": curve, "dir": direction}, "explanation": explanation, "by": 1.6}
    if labels: it["labels"] = labels
    if hl: it["hl"] = True
    return it

def area(id, prompt, diagram, answer, explanation, hl=False):
    it = {"id": id, "type": "area", "prompt": prompt, "diagram": diagram, "answer": answer, "explanation": explanation}
    if hl: it["hl"] = True
    return it

def numeric(id, prompt, params, answer=None, parts=None, derive=None, require=None, solution="", unit=None, dp=2, tol=None, hl=False, note=None):
    it = {"id": id, "type": "numeric", "prompt": prompt, "params": params, "solution": solution, "hypothetical": True}
    if derive: it["derive"] = derive
    if require: it["require"] = require
    if parts: it["parts"] = parts
    else:
        it["answer"] = answer; it["dp"] = dp
        if unit: it["unit"] = unit
        if tol: it["tol"] = tol
    if note: it["roundingNote"] = note
    if hl: it["hl"] = True
    return it

def check(id, text, action=None):
    c = {"id": id, "text": text}
    if action: c["action"] = action
    return c

def curve(id, label, color, f, x0, x1, n=40, dash=False, labelAt=None):
    """A curve sampled from f(x) between x0 and x1 (cost curves, Lorenz curves, AS curves)."""
    pts = [[round(x0 + (x1 - x0) * i / n, 3), round(f(x0 + (x1 - x0) * i / n), 3)] for i in range(n + 1)]
    d = {"id": id, "label": label, "color": color, "pts": pts}
    if dash: d["dash"] = True
    if labelAt: d["labelAt"] = labelAt
    return d

def line(id, label, color, p1, p2, dash=False):
    d = {"id": id, "label": label, "color": color, "pts": [p1, p2]}
    if dash: d["dash"] = True
    return d

def diagram(title, lines, xLabel="Quantity", yLabel="Price", w=10, h=10, points=None, regions=None, marks=None, ticks=None, alt=None):
    d = {"w": w, "h": h, "xLabel": xLabel, "yLabel": yLabel, "title": title, "lines": lines}
    if points: d["points"] = points
    if regions: d["regions"] = regions
    if marks: d["marks"] = marks
    if ticks: d["ticks"] = ticks
    d["alt"] = alt or title
    return d

def pt(x, y, xt=None, yt=None, label=None, guide=True):
    p = {"x": round(x, 3), "y": round(y, 3)}
    if xt: p["xTick"] = xt
    if yt: p["yTick"] = yt
    if label: p["label"] = label
    if not guide: p["guide"] = False
    return p

def exam_written(id, paper, kind, marks, title, prompt, keyTerms, checklist, model, minutes=None, minWords=None, diagram=False, defineTerm=None, hl=False):
    q = {"id": id, "paper": paper, "kind": kind, "marks": marks, "minutes": minutes or (20 if marks == 10 else 30 if marks == 15 else 8),
         "minWords": minWords or (250 if marks == 10 else 450 if marks == 15 else 80), "diagram": diagram, "title": title, "prompt": prompt,
         "keyTerms": keyTerms, "checklist": checklist, "model": model}
    if defineTerm: q["defineTerm"] = defineTerm
    if hl: q["hl"] = True
    return q
