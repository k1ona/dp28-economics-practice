// Draws economics diagrams as inline SVG from data in the content files.
// Coordinates in a spec are in "data units" with the origin at the bottom left (x = quantity, y = price).
import { svgEl, el } from "./util.js";

const W = 440, H = 330, L = 56, R = 70, T = 18, B = 46; // view box and margins
const COLORS = { d: "var(--dg-d)", s: "var(--dg-s)", x: "var(--dg-x)", a: "var(--dg-a)", m: "var(--dg-m)" };

/** Line through two points, clipped to the plot area: returns [x1,y1,x2,y2] in data units. */
function clip(spec, [p, q]) {
  const [x1, y1] = p, [x2, y2] = q;
  // Parametric clip against 0..w, 0..h (Liang–Barsky).
  let t0 = 0, t1 = 1;
  const dx = x2 - x1, dy = y2 - y1;
  const tests = [[-dx, x1 - 0], [dx, spec.w - x1], [-dy, y1 - 0], [dy, spec.h - y1]];
  for (const [pp, qq] of tests) {
    if (pp === 0) { if (qq < 0) return null; continue; }
    const r = qq / pp;
    if (pp < 0) { if (r > t1) return null; if (r > t0) t0 = r; }
    else { if (r < t0) return null; if (r < t1) t1 = r; }
  }
  return [x1 + t0 * dx, y1 + t0 * dy, x1 + t1 * dx, y1 + t1 * dy];
}

/**
 * Render a diagram.
 * options.selectable: regions become buttons the student can toggle (for "shade the area" questions).
 * options.onSelect(set of region ids) is called after every toggle.
 * options.showRegions: ids of regions to shade (answer display).
 */
// Rough width of a 12-13px label, enough to size the view box.
const textWidth = (t) => String(t).length * 8.6;

export function renderDiagram(spec, options = {}) {
  const sx = (x) => L + (x / spec.w) * (W - L - R);
  const sy = (y) => H - B - (y / spec.h) * (H - T - B);
  const svg = svgEl("svg", { viewBox: `0 0 ${W} ${H}`, class: "diagram", role: "img",
    "aria-label": spec.alt || spec.title || "Economics diagram" });
  const selected = new Set();
  let rightEdge = W; // widest label end, used to widen the view box so labels are never clipped
  const shaded = new Set(options.showRegions || []);

  // Regions first so lines draw on top.
  for (const r of spec.regions || []) {
    const pts = r.pts.map(([x, y]) => `${sx(x)},${sy(y)}`).join(" ");
    const shadeNow = r.shade || shaded.has(r.id);
    const poly = svgEl("polygon", { points: pts, class: `region fill-${r.fill || "a"}${shadeNow ? " shaded" : ""}`, "data-region": r.id });
    if (options.selectable) {
      poly.setAttribute("tabindex", "0");
      poly.setAttribute("role", "button");
      poly.setAttribute("aria-pressed", "false");
      poly.setAttribute("aria-label", `Area ${r.tag || r.id}`);
      const toggle = () => {
        if (selected.has(r.id)) selected.delete(r.id); else selected.add(r.id);
        poly.classList.toggle("picked", selected.has(r.id));
        poly.setAttribute("aria-pressed", String(selected.has(r.id)));
        options.onSelect && options.onSelect(new Set(selected));
      };
      poly.addEventListener("click", toggle);
      poly.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); } });
    }
    svg.append(poly);
    if (r.tag) {
      const cx = r.pts.reduce((a, p) => a + p[0], 0) / r.pts.length;
      const cy = r.pts.reduce((a, p) => a + p[1], 0) / r.pts.length;
      svg.append(svgEl("text", { x: sx(cx), y: sy(cy) + 4, class: "region-tag", "text-anchor": "middle" }, r.tag));
    }
  }

  // Axes.
  svg.append(svgEl("line", { x1: L, y1: H - B, x2: W - R + 10, y2: H - B, class: "axis" }));
  svg.append(svgEl("line", { x1: L, y1: H - B, x2: L, y2: T - 6, class: "axis" }));
  svg.append(svgEl("text", { x: W - R + 12, y: H - B + 4, class: "axis-label" }, spec.xLabel || "Q"));
  rightEdge = Math.max(rightEdge, W - R + 12 + textWidth(spec.xLabel || "Q") * 0.85);
  // Long y-axis titles start at the left edge instead of being cut off.
  const yl = spec.yLabel || "P";
  svg.append(svgEl("text", textWidth(yl) > L - 6 ? { x: 4, y: T - 8, class: "axis-label" } : { x: L - 4, y: T - 8, class: "axis-label", "text-anchor": "end" }, yl));
  svg.append(svgEl("text", { x: L - 8, y: H - B + 16, class: "tick", "text-anchor": "end" }, "0"));

  // Guides and ticks for labelled points.
  for (const p of spec.points || []) {
    if (p.guide !== false) {
      svg.append(svgEl("line", { x1: sx(p.x), y1: sy(p.y), x2: sx(p.x), y2: H - B, class: "guide" }));
      svg.append(svgEl("line", { x1: sx(p.x), y1: sy(p.y), x2: L, y2: sy(p.y), class: "guide" }));
    }
    if (p.xTick) svg.append(svgEl("text", { x: sx(p.x), y: H - B + 17, class: "tick", "text-anchor": "middle" }, p.xTick));
    if (p.yTick) svg.append(svgEl("text", { x: L - 6, y: sy(p.y) + 4, class: "tick", "text-anchor": "end" }, p.yTick));
  }
  for (const t of spec.ticks?.x || []) svg.append(svgEl("text", { x: sx(t.v), y: H - B + 17, class: "tick", "text-anchor": "middle" }, t.label));
  for (const t of spec.ticks?.y || []) {
    svg.append(svgEl("text", { x: L - 6, y: sy(t.v) + 4, class: "tick", "text-anchor": "end" }, t.label));
    if (t.line) svg.append(svgEl("line", { x1: L, y1: sy(t.v), x2: sx(t.to ?? spec.w), y2: sy(t.v), class: t.line === "solid" ? "hline" : "guide" }));
  }

  // Curves.
  for (const ln of spec.lines || []) {
    if (ln.pts.length > 2) {
      // A curve given as many points (cost curves, Lorenz curves): keep the points inside the plot area.
      const inside = ln.pts.filter(([x, y]) => x >= 0 && x <= spec.w && y >= 0 && y <= spec.h);
      if (inside.length < 2) continue;
      svg.append(svgEl("polyline", { points: inside.map(([x, y]) => `${sx(x)},${sy(y)}`).join(" "), fill: "none",
        class: `curve${ln.dash ? " dash" : ""}`, stroke: COLORS[ln.color || "x"], "data-line": ln.id || "" }));
      if (ln.label) {
        const [lx, ly] = ln.labelAt || inside[inside.length - 1];
        const tx = sx(lx) + 4;
        svg.append(svgEl("text", { x: tx, y: sy(ly) + (ly > spec.h * 0.9 ? 12 : 4), class: "curve-label", fill: COLORS[ln.color || "x"] }, ln.label));
        rightEdge = Math.max(rightEdge, tx + textWidth(ln.label));
      }
      continue;
    }
    const c = clip(spec, ln.pts);
    if (!c) continue;
    const [x1, y1, x2, y2] = c;
    svg.append(svgEl("line", { x1: sx(x1), y1: sy(y1), x2: sx(x2), y2: sy(y2), class: `curve${ln.dash ? " dash" : ""}`,
      stroke: COLORS[ln.color || "x"], "data-line": ln.id || "" }));
    if (ln.label) {
      // Label at the end that is further right (or top for vertical lines).
      const [lx, ly] = x2 >= x1 ? [x2, y2] : [x1, y1];
      // Near the x-axis the label sits above the line end so it does not collide with the axis title.
      const dy = ly > spec.h * 0.9 ? 12 : ly < spec.h * 0.08 ? -10 : 4;
      const tx = sx(lx) + 4;
      svg.append(svgEl("text", { x: tx, y: sy(ly) + dy, class: "curve-label", fill: COLORS[ln.color || "x"] }, ln.label));
      rightEdge = Math.max(rightEdge, tx + textWidth(ln.label));
    }
  }

  // Points.
  for (const p of spec.points || []) {
    svg.append(svgEl("circle", { cx: sx(p.x), cy: sy(p.y), r: 3.5, class: "pt" }));
    if (p.label) svg.append(svgEl("text", { x: sx(p.x) + 6, y: sy(p.y) - 6, class: "pt-label" }, p.label));
  }
  for (const m of spec.marks || []) svg.append(svgEl("text", { x: sx(m.x), y: sy(m.y), class: "mark-label", "text-anchor": m.anchor || "middle" }, m.text));

  if (rightEdge > W) svg.setAttribute("viewBox", `0 0 ${Math.ceil(rightEdge + 4)} ${H}`);
  const fig = el("figure", { class: "diagram-wrap" }, svg);
  if (spec.title) fig.append(el("figcaption", {}, spec.title));
  fig.selected = selected;
  return fig;
}

/* ---------------------------------------------------------------- market models for shift questions */

/** A linear market: demand P = a − bQ, supply P = c + dQ. Returns equilibrium {q, p}. */
export function equilibrium(m) {
  const q = (m.a - m.c) / (m.b + m.d);
  return { q, p: m.a - m.b * q };
}

/** Build a diagram spec for a linear market, optionally with a shifted curve drawn dashed. */
export function marketSpec(m, { shift = null, labels = {} } = {}) {
  const w = m.w || 10, h = m.h || 10;
  const dLine = { id: "D", label: labels.D || "D", color: "d", pts: [[0, m.a], [m.a / m.b, 0]] };
  const sLine = { id: "S", label: labels.S || "S", color: "s", pts: [[0, m.c], [w * 2, m.c + m.d * w * 2]] };
  const e0 = equilibrium(m);
  const spec = { w, h, xLabel: m.xLabel || "Quantity", yLabel: m.yLabel || "Price", lines: [dLine, sLine],
    points: [{ x: e0.q, y: e0.p, xTick: "Q₁", yTick: "P₁" }], alt: m.alt };
  if (shift) {
    const m2 = { ...m };
    if (shift.curve === "D") m2.a = m.a + shift.by; else m2.c = m.c + shift.by;
    const e1 = equilibrium(m2);
    if (shift.curve === "D") spec.lines.push({ id: "D2", label: "D₂", color: "d", dash: true, pts: [[0, m2.a], [m2.a / m.b, 0]] });
    else spec.lines.push({ id: "S2", label: "S₂", color: "s", dash: true, pts: [[0, m2.c], [w * 2, m2.c + m.d * w * 2]] });
    spec.points.push({ x: e1.q, y: e1.p, xTick: "Q₂", yTick: "P₂" });
  }
  return spec;
}
