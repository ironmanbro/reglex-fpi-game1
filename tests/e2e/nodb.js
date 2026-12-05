/* Preload with `node -r ./nodb.js script.js`. Aborts every Supabase call so a test run
   cannot write rounds, rooms or reports. Used by CI; room tests need the live database. */
const pw = require('playwright');
const orig = pw.chromium.launch.bind(pw.chromium);
pw.chromium.launch = async (...a) => {
  const b = await orig(...a), nc = b.newContext.bind(b), np = b.newPage.bind(b);
  const block = async c => { await c.route('**/rest/v1/**', r => r.abort()); return c; };
  b.newContext = async (...x) => block(await nc(...x));
  b.newPage = async (...x) => { const c = await b.newContext(...x); return c.newPage(); };
  return b;
};
