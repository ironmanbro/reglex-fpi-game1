/* Preload with `node -r ./preload.js script.js`.
   - Aborts every Supabase call (rest/v1) so a run cannot write rounds, rooms or reports. Set LIVE_DB=1 to allow them.
   - Marks the first-time guide as already seen, so it does not cover the page. Set SHOW_GUIDE=1 to test the guide itself. */
const pw = require('playwright');
const orig = pw.chromium.launch.bind(pw.chromium);
pw.chromium.launch = async (...a) => {
  const b = await orig(...a), nc = b.newContext.bind(b);
  const prep = async c => {
    if (!process.env.LIVE_DB) await c.route('**/rest/v1/**', r => r.abort());
    if (!process.env.SHOW_GUIDE) await c.addInitScript(() => { try { localStorage.setItem('cdl-guide', '1'); } catch (e) {} });
    /* older scripts drive the controls folded under "More ways to play": open it for them. first5.js and grow.js test the folds themselves. */
    if (!/(first5|grow)\.js$/.test(process.argv[1] || '')) await c.addInitScript(() => {
      const seen = new WeakSet();
      new MutationObserver(() => { for (const id of ['ways', 'endmore']) { const d = document.getElementById(id); if (d && !seen.has(d)) { seen.add(d); d.open = true; } } }).observe(document, { childList: true, subtree: true });
    });
    /* the home page has Play, Learn and Progress tabs. Older scripts expect everything on one page, so show all three for them. first5, grow, a11y and modes test the real tabs. */
    if (!/(first5|grow|a11y|modes|norepeat|looks|phone\w*)\.js$/.test(process.argv[1] || '')) await c.addInitScript(() => {
      new MutationObserver(() => document.querySelectorAll('#game [role=tabpanel][hidden]').forEach(x => { x.hidden = false; })).observe(document, { childList: true, subtree: true });
    });
    return c;
  };
  b.newContext = async (...x) => prep(await nc(...x));
  b.newPage = async (...x) => { const c = await b.newContext(...x); return c.newPage(); };
  return b;
};
