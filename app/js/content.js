// Loads bundled content. Every file is pre-cached by the service worker, so this works offline.

const cache = new Map();

async function getJSON(path) {
  if (cache.has(path)) return cache.get(path);
  const p = fetch(path).then((r) => {
    if (!r.ok) throw new Error(`${path}: ${r.status}`);
    return r.json();
  });
  cache.set(path, p);
  try { return await p; } catch (e) { cache.delete(path); throw e; }
}

export const content = {
  config: () => getJSON("config.json"),
  course: () => getJSON("content/course.json"),
  available: () => getJSON("content/available.json").catch(() => ({ sections: [] })),
  assessments: () => getJSON("content/assessments.json"),
  markbands: () => getJSON("content/markbands.json"),
  ia: () => getJSON("content/ia.json"),
  section: (id) => getJSON(`content/sections/${id}.json`),
  async record(id) {
    const c = await content.course();
    return c.sections.find((s) => s.id === id) || null;
  },
};

/** Find an exam-style question anywhere in a section. */
export function findQuestion(section, questionId) {
  return (section.exam || []).find((q) => q.id === questionId) || null;
}
