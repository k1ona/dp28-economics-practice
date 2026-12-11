// Renderers and markers for every auto-marked practice item.
// Types: mcq, multi, match, classify, numeric (new numbers each attempt), shift (move a curve), area (pick areas on a diagram).
import { el, richText, shuffle, LABEL } from "./util.js";
import { renderDiagram, marketSpec, equilibrium } from "./diagrams.js";

export const TYPE_NAMES = {
  mcq: "Multiple choice", multi: "Choose all that apply", match: "Match", classify: "Sort the statements",
  numeric: "Calculation", shift: "Diagram: shift or movement?", area: "Diagram: identify the area",
};

/* ---------------------------------------------------------------- numbers for calculation items */

/** Evaluate a content expression such as "(q2-q1)/q1*100" with the item's variables. Content is ours, not user input. */
export function evalExpr(expr, vars) {
  const names = Object.keys(vars);
  // eslint-disable-next-line no-new-func
  const f = new Function(...names, "abs", "round", "sqrt", "min", "max", `return (${expr});`);
  return f(...names.map((n) => vars[n]), Math.abs, roundTo, Math.sqrt, Math.min, Math.max);
}

export function roundTo(x, dp = 2) {
  const k = 10 ** dp;
  return Math.round((x + Number.EPSILON) * k) / k;
}

export function fmtNum(x, dp = 2) {
  if (!Number.isFinite(x)) return String(x);
  const r = roundTo(x, dp);
  return r.toLocaleString("en-US", { maximumFractionDigits: dp });
}

/** Pick fresh parameters for a numeric item; re-draws until every "require" condition holds. */
export function drawParams(item, seed = Math.random) {
  for (let tries = 0; tries < 200; tries++) {
    const v = {};
    for (const [k, spec] of Object.entries(item.params || {})) {
      if (Array.isArray(spec)) {
        const [lo, hi, step = 1] = spec;
        const n = Math.floor((hi - lo) / step) + 1;
        v[k] = roundTo(lo + Math.floor(seed() * n) * step, 6);
      } else v[k] = spec;
    }
    for (const [k, expr] of Object.entries(item.derive || {})) v[k] = evalExpr(expr, v);
    if ((item.require || []).every((c) => evalExpr(c, v))) return v;
  }
  throw new Error(`Could not draw parameters for ${item.id}`);
}

/** Fill {name} and {=expression|dp} placeholders. */
export function fillTemplate(text, vars) {
  return String(text || "")
    .replace(/\{=([^}|]+)(?:\|(\d+))?\}/g, (_, expr, dp) => fmtNum(evalExpr(expr, vars), dp === undefined ? 2 : Number(dp)))
    .replace(/\{([a-zA-Z_][a-zA-Z0-9_]*)\}/g, (m, k) => (k in vars ? fmtNum(vars[k], 2) : m));
}

/** Read a number typed by a student: allows spaces, commas as thousands separators, a leading currency sign and a % sign. */
export function parseNumber(s) {
  const t = String(s || "").trim().replace(/[\s,]/g, "").replace(/^[$€£₸]/, "").replace(/%$/, "").replace(/^−/, "-");
  if (!/^[-+]?\d*\.?\d+(e[-+]?\d+)?$/i.test(t)) return NaN;
  return Number(t);
}

function withinTol(given, correct, tol) {
  const abs = tol && tol.abs !== undefined ? tol.abs : null;
  const rel = tol && tol.rel !== undefined ? tol.rel : null;
  if (abs === null && rel === null) return Math.abs(given - correct) <= Math.max(0.011, Math.abs(correct) * 0.005);
  if (abs !== null && Math.abs(given - correct) <= abs) return true;
  if (rel !== null && Math.abs(given - correct) <= Math.abs(correct) * rel) return true;
  return false;
}

/* ---------------------------------------------------------------- render */

/** Render one item. Calls onScored(score 0..1, response) when the student checks it. */
export function renderItem(item, { index, total, onScored, showLabel = true } = {}) {
  const box = el("section", { class: "item", "data-item": item.id, "data-type": item.type, "aria-label": `Question ${index || ""}` });
  const head = `${index ? `Question ${index}${total ? ` of ${total}` : ""} · ` : ""}${TYPE_NAMES[item.type] || item.type}${item.hl ? " · HL" : ""}`;
  box.append(el("div", { class: "qnum" }, head));
  const body = el("div", { class: "item-body" });
  const result = el("div", { class: "result", "aria-live": "polite" });
  const checkBtn = el("button", { type: "button", class: "check" }, "Check answer");
  let marker;
  let vars = null;
  if (item.type === "numeric") {
    vars = drawParams(item);
    box.append(el("div", { html: richText(fillTemplate(item.prompt, vars)) }));
  } else if (item.prompt) {
    box.append(el("div", { html: richText(item.prompt) }));
  }
  box.append(body);
  if (item.type === "mcq") marker = choice(item, body);
  else if (item.type === "multi") marker = multi(item, body);
  else if (item.type === "match") marker = match(item, body);
  else if (item.type === "classify") marker = classify(item, body);
  else if (item.type === "numeric") marker = numeric(item, body, vars);
  else if (item.type === "shift") marker = shiftItem(item, body);
  else if (item.type === "area") marker = area(item, body);
  else body.append(el("p", { class: "bad" }, `Unsupported item type: ${item.type}`));

  checkBtn.addEventListener("click", () => {
    if (!marker) return;
    const { score, response, complete, extra } = marker();
    if (!complete) { result.className = "result warn"; result.textContent = "Answer every part before checking."; return; }
    checkBtn.disabled = true;
    box.querySelectorAll("input, select, button.seg, .diagram [role=button]").forEach((n) => { n.disabled = true; n.setAttribute?.("tabindex", "-1"); });
    box.classList.add("checked");
    result.className = `result ${score >= 0.999 ? "ok" : score > 0 ? "warn" : "bad"}`;
    result.textContent = score >= 0.999 ? "Correct." : score > 0 ? `Partly correct (${Math.round(score * 100)}%).` : "Not correct.";
    if (extra) result.append(extra);
    const expl = item.type === "numeric" ? fillTemplate(item.solution || item.explanation, vars) : item.explanation;
    if (expl) result.append(el("div", { class: "small expl-block", html: richText(expl) }));
    box.dataset.score = String(score);
    onScored && onScored(score, response);
    if (item.type === "numeric") {
      const again = el("button", { type: "button", class: "secondary" }, "Try with new numbers");
      again.addEventListener("click", () => box.replaceWith(renderItem(item, { index, total, onScored, showLabel })));
      result.append(el("div", { class: "row" }, again));
    }
  });
  box.append(el("div", { class: "row" }, checkBtn), result);
  if (showLabel) box.append(el("p", { class: "label-constructed" }, item.hypothetical ? `${LABEL} Hypothetical data.` : LABEL));
  return box;
}

function choice(item, body) {
  const name = `opt-${item.id}-${Math.random().toString(36).slice(2, 7)}`;
  const opts = shuffle(item.options, item.id);
  const rows = opts.map((o, i) => {
    const id = `${name}-${i}`;
    const input = el("input", { type: "radio", name, id });
    const row = el("div", { class: "opt" }, input, el("label", { for: id, html: richText(o.text, { inline: true }) }));
    const expl = el("div", { class: "expl", hidden: true }, o.why || "");
    body.append(row, expl);
    return { o, input, row, expl };
  });
  return () => {
    const chosen = rows.find((r) => r.input.checked);
    if (!chosen) return { complete: false };
    for (const r of rows) {
      if (r.o.correct) r.row.classList.add("is-correct");
      if (r === chosen && !r.o.correct) r.row.classList.add("is-wrong");
      if ((r === chosen || r.o.correct) && r.o.why) r.expl.hidden = false;
    }
    return { complete: true, score: chosen.o.correct ? 1 : 0, response: chosen.o.text };
  };
}

function multi(item, body) {
  const name = `multi-${item.id}-${Math.random().toString(36).slice(2, 7)}`;
  const opts = shuffle(item.options, item.id);
  const rows = opts.map((o, i) => {
    const id = `${name}-${i}`;
    const input = el("input", { type: "checkbox", id });
    const row = el("div", { class: "opt" }, input, el("label", { for: id, html: richText(o.text, { inline: true }) }));
    const expl = el("div", { class: "expl", hidden: true }, o.why || "");
    body.append(row, expl);
    return { o, input, row, expl };
  });
  return () => {
    let right = 0;
    for (const r of rows) {
      const ok = r.input.checked === !!r.o.correct;
      if (ok) right++;
      r.row.classList.add(r.o.correct ? "is-correct" : r.input.checked ? "is-wrong" : "is-neutral");
      if (r.o.why && (r.input.checked || r.o.correct)) r.expl.hidden = false;
    }
    if (!rows.some((r) => r.input.checked)) return { complete: false };
    return { complete: true, score: right / rows.length, response: rows.filter((r) => r.input.checked).map((r) => r.o.text) };
  };
}

function match(item, body) {
  const rights = shuffle(item.pairs.map((p) => p.right), `${item.id}-r`);
  const rows = item.pairs.map((p, i) => {
    const sel = el("select", { "aria-label": `Match for ${p.left}` }, el("option", { value: "" }, "Choose…"),
      ...rights.map((r) => el("option", { value: r }, r)));
    const row = el("div", { class: "match-row" }, el("div", { class: "match-left", html: richText(p.left, { inline: true }) }), sel);
    body.append(row);
    return { p, sel, row };
  });
  return () => {
    if (rows.some((r) => !r.sel.value)) return { complete: false };
    let right = 0;
    for (const r of rows) {
      const ok = r.sel.value === r.p.right;
      if (ok) right++;
      r.row.classList.add(ok ? "is-correct" : "is-wrong");
      if (!ok) r.row.append(el("div", { class: "expl" }, `Correct match: ${r.p.right}`));
    }
    return { complete: true, score: right / rows.length, response: rows.map((r) => r.sel.value) };
  };
}

function classify(item, body) {
  const rows = shuffle(item.statements, item.id).map((st, i) => {
    const seg = el("div", { class: "segs", role: "radiogroup", "aria-label": st.text });
    let value = null;
    const btns = item.categories.map((c) => {
      const b = el("button", { type: "button", class: "seg", role: "radio", "aria-checked": "false" }, c.label);
      b.addEventListener("click", () => {
        value = c.id;
        btns.forEach((x) => { x.classList.toggle("on", x === b); x.setAttribute("aria-checked", String(x === b)); });
      });
      return b;
    });
    seg.append(...btns);
    const row = el("div", { class: "classify-row" }, el("div", { class: "classify-text", html: richText(st.text, { inline: true }) }), seg);
    body.append(row);
    return { st, row, get value() { return value; } };
  });
  return () => {
    if (rows.some((r) => r.value === null)) return { complete: false };
    let right = 0;
    for (const r of rows) {
      const ok = r.value === r.st.cat;
      if (ok) right++;
      r.row.classList.add(ok ? "is-correct" : "is-wrong");
      const label = item.categories.find((c) => c.id === r.st.cat)?.label;
      if (!ok || r.st.why) r.row.append(el("div", { class: "expl" }, `${ok ? "" : `Answer: ${label}. `}${r.st.why || ""}`));
    }
    return { complete: true, score: right / rows.length, response: rows.map((r) => r.value) };
  };
}

function numeric(item, body, vars) {
  const parts = item.parts || [{ label: "", answer: item.answer, unit: item.unit, tol: item.tol, dp: item.dp }];
  const rows = parts.map((p, i) => {
    const input = el("input", { type: "text", inputmode: "decimal", autocomplete: "off", class: "num", "aria-label": p.label || "Your answer" });
    const row = el("div", { class: "num-row" }, p.label ? el("label", { html: richText(fillTemplate(p.label, vars), { inline: true }) }) : null,
      input, p.unit ? el("span", { class: "unit" }, p.unit) : null);
    body.append(row);
    return { p, input, row };
  });
  body.append(el("p", { class: "small muted" }, item.roundingNote || "Round to 2 decimal places unless told otherwise. Do not type units."));
  return () => {
    if (rows.some((r) => !r.input.value.trim())) return { complete: false };
    let right = 0;
    const response = [];
    for (const r of rows) {
      const correct = evalExpr(r.p.answer, vars);
      const given = parseNumber(r.input.value);
      const ok = Number.isFinite(given) && withinTol(given, correct, r.p.tol);
      if (ok) right++;
      r.row.classList.add(ok ? "is-correct" : "is-wrong");
      if (!ok) r.row.append(el("span", { class: "expl inline" }, `Answer: ${fmtNum(correct, r.p.dp ?? 2)}${r.p.unit ? ` ${r.p.unit}` : ""}`));
      response.push(r.input.value);
    }
    return { complete: true, score: right / rows.length, response: { vars, answers: response } };
  };
}

function shiftItem(item, body) {
  const m = item.market;
  const by = item.by || 2;
  body.append(el("p", { class: "event" }, el("strong", {}, "Event: "), item.event));
  const fig = el("div", { class: "shift-fig" }, renderDiagram(marketSpec(m, { labels: item.labels || {} })));
  body.append(fig);
  let curve = null, dir = null;
  const mk = (label, onPick) => {
    const b = el("button", { type: "button", class: "seg" }, label);
    b.addEventListener("click", () => onPick(b));
    return b;
  };
  const curveBtns = [];
  const dirBtns = [];
  const redraw = () => {
    let shift = null;
    if (curve && curve !== "none" && dir) {
      const sign = dir === "right" ? 1 : -1;
      shift = { curve, by: curve === "D" ? sign * by : -sign * by };
    }
    fig.replaceChildren(renderDiagram(marketSpec(m, { shift, labels: item.labels || {} })));
  };
  const curveLabels = item.curveLabels || { D: "Demand curve shifts", S: "Supply curve shifts", none: "No shift: movement along a curve" };
  for (const [id, label] of Object.entries(curveLabels)) {
    curveBtns.push(mk(label, (b) => {
      curve = id;
      curveBtns.forEach((x) => x.classList.toggle("on", x === b));
      dirRow.hidden = id === "none";
      if (id === "none") dir = null;
      redraw();
    }));
  }
  for (const [id, label] of [["left", "Left (decrease)"], ["right", "Right (increase)"]]) {
    dirBtns.push(mk(label, (b) => {
      dir = id;
      dirBtns.forEach((x) => x.classList.toggle("on", x === b));
      redraw();
    }));
  }
  const dirRow = el("div", { class: "segs" }, el("span", { class: "small muted" }, "Direction: "), ...dirBtns);
  dirRow.hidden = true;
  body.append(el("div", { class: "segs" }, ...curveBtns), dirRow);
  return () => {
    if (!curve || (curve !== "none" && !dir)) return { complete: false };
    const a = item.answer;
    let score = 0;
    if (curve === a.curve && (a.curve === "none" || dir === a.dir)) score = 1;
    else if (curve === a.curve) score = 0.5;
    // Show the correct picture.
    let extra = null;
    if (score < 1) {
      let shift = null;
      if (a.curve !== "none") shift = { curve: a.curve, by: (a.curve === "D" ? 1 : -1) * (a.dir === "right" ? 1 : -1) * by };
      extra = el("div", {}, el("p", { class: "small" }, "The correct diagram:"), renderDiagram(marketSpec(m, { shift, labels: item.labels || {} })));
    }
    return { complete: true, score, response: { curve, dir }, extra };
  };
}

function area(item, body) {
  let picked = new Set();
  const fig = renderDiagram(item.diagram, { selectable: true, onSelect: (s) => { picked = s; } });
  body.append(fig, el("p", { class: "small muted" }, item.multiple === false ? "Click one area." : "Click every area that applies. Click again to unselect."));
  return () => {
    if (!picked.size) return { complete: false };
    const want = new Set(item.answer);
    const all = (item.diagram.regions || []).map((r) => r.id);
    const exact = all.every((id) => picked.has(id) === want.has(id));
    const overlap = [...picked].filter((id) => want.has(id)).length;
    // Exactly right = full marks; some of the right areas plus wrong ones = half credit for the share found.
    const score = exact ? 1 : 0.5 * (overlap / want.size);
    const extra = el("div", {}, el("p", { class: "small" }, "The correct area is shaded:"), renderDiagram(item.diagram, { showRegions: item.answer }));
    return { complete: true, score: score >= 0.999 ? 1 : score, response: [...picked], extra };
  };
}
