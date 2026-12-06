/* Preload with `node -r ./preload.js script.js`.
   - Aborts every Supabase call (rest/v1) so a run cannot write rounds, rooms or reports. Set LIVE_DB=1 to allow them.
   - Aborts calls to Clerk (*.clerk.accounts.dev) so tests never depend on the real service; the page then stays a guest. Set LIVE_CLERK=1 to allow them.
   - Marks the first-time guide as already seen, so it does not cover the page. Set SHOW_GUIDE=1 to test the guide itself. */
const pw = require('playwright');
const orig = pw.chromium.launch.bind(pw.chromium);
pw.chromium.launch = async (...a) => {
  const b = await orig(...a), nc = b.newContext.bind(b);
  const prep = async c => {
    if (!process.env.LIVE_DB) await c.route('**/rest/v1/**', r => r.abort());
    if (!process.env.LIVE_CLERK) await c.route('https://*.clerk.accounts.dev/**', r => r.abort());
    if (!process.env.SHOW_GUIDE) await c.addInitScript(() => { try { localStorage.setItem('cdl-guide', '1'); } catch (e) {} });
    return c;
  };
  b.newContext = async (...x) => prep(await nc(...x));
  b.newPage = async (...x) => { const c = await b.newContext(...x); return c.newPage(); };
  return b;
};
