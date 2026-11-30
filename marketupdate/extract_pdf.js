// Run in the built-in browser pane AFTER navigating the tab to the PDF's own URL (same origin, so fetch works).
// Extracts every page's text as lines (pdf.js), stores it in window.__pages, returns page count + first line of each page.
const r = await fetch(location.href); const b = await r.arrayBuffer();
if (!window.pdfjsLib) {
  const s = document.createElement('script');
  s.src = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js';
  document.head.appendChild(s);
  await new Promise((res, rej) => { s.onload = res; s.onerror = () => rej('cdn blocked'); setTimeout(() => rej('timeout'), 15000); });
}
pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
const pdf = await pdfjsLib.getDocument({ data: b }).promise;
window.__pages = [];
for (let i = 1; i <= pdf.numPages; i++) {
  const p = await pdf.getPage(i); const tc = await p.getTextContent(); const rows = {};
  for (const it of tc.items) { const y = Math.round(it.transform[5]); (rows[y] = rows[y] || []).push([it.transform[4], it.str]); }
  window.__pages.push(Object.keys(rows).sort((a, c) => c - a)
    .map(y => rows[y].sort((a, c) => a[0] - c[0]).map(x => x[1]).join(' ').replace(/\s+/g, ' ').trim())
    .filter(Boolean).join('\n'));
}
({ pages: pdf.numPages, first: window.__pages.map((t, i) => (i + 1) + ': ' + t.split('\n')[0].slice(0, 100)) })
// Then read pages with e.g.:  window.__pages[28]   (0-based)   or search:
// const out=[]; window.__pages.forEach((t,i)=>t.split('\n').forEach(l=>{ if(/Victoria REB – (SF-All|Twn|Con)/.test(l)) out.push((i+1)+': '+l) })); out
