// Layout check for a rendered page. Run inside the page (Playwright: page.evaluate(CHECK)).
// Returns a list of problems; an empty list means clean. It does not judge taste or facts:
// you still look at every page.
() => {
  const out = [], W = document.documentElement.clientWidth;
  if (document.documentElement.scrollWidth > W + 1) out.push("page scrolls sideways (something is wider than the screen)");
  // Text cut off by its own box
  document.querySelectorAll("body *").forEach(el => {
    const cs = getComputedStyle(el);
    if (!el.childElementCount && el.textContent.trim() && (cs.overflow === "hidden" || cs.textOverflow === "ellipsis")) {
      if (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1) out.push(`text cut off: ${el.textContent.trim().slice(0, 40)}`);
    }
  });
  // Content spilling past a fixed page
  document.querySelectorAll(".page").forEach((pg, n) => {
    const pr = pg.getBoundingClientRect();
    pg.querySelectorAll("*").forEach(el => { const r = el.getBoundingClientRect();
      if (r.width && r.height && (r.bottom > pr.bottom + 1 || r.right > pr.right + 1)) out.push(`page ${n + 1}: past the page edge: ${(el.textContent || el.tagName).trim().slice(0, 40)}`); });
  });
  // Chart text: too small, clipped, overlapping
  document.querySelectorAll("svg").forEach(s => { const sr = s.getBoundingClientRect();
    s.querySelectorAll("text").forEach(t => { const r = t.getBoundingClientRect();
      if (r.width && (r.left < sr.left - 1 || r.right > sr.right + 1 || r.top < sr.top - 1 || r.bottom > sr.bottom + 1)) out.push(`chart text clipped: ${t.textContent.slice(0, 30)}`); }); });
  const texts = [...document.querySelectorAll("svg text")].filter(t => t.textContent.trim());
  texts.forEach(t => { if (parseFloat(getComputedStyle(t).fontSize) < 12) out.push(`chart text under 12px: ${t.textContent.slice(0, 30)}`); });
  const boxes = texts.map(t => [t, t.getBoundingClientRect()]);
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) { const a = boxes[i][1], b = boxes[j][1];
    const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left), oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
    if (ox > 3 && oy > 3) out.push(`labels overlap: "${boxes[i][0].textContent.slice(0, 24)}" / "${boxes[j][0].textContent.slice(0, 24)}"`); }
  // Broken images
  document.querySelectorAll("img").forEach(img => { if (!img.complete || !img.naturalWidth) out.push(`broken image: ${img.getAttribute("src")}`); });
  return [...new Set(out)].slice(0, 50);
}
