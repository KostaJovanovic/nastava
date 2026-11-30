// The board through your own browser (scrapers/browser.py). Open https://nastava.mas.bg.ac.rs/nastava/, pass the
// challenge, paste this file into the console (F12 -> Console), then run a scraper with BOARD_BROWSER=1, e.g.
//   BOARD_BROWSER=1 uv run scrapers/nastava.py feed
// The tab fetches each URL the scraper asks for, with its cookie, and sends the answer back. boardStop() stops it.
(() => {
  const BRIDGE = 'http://127.0.0.1:8765';
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  let stop = false;
  window.boardStop = () => { stop = true; };

  const get = async (url) => {
    for (;;) {
      const r = await fetch(url, { credentials: 'include', cache: 'no-store' });
      const body = await r.arrayBuffer();
      const html = (r.headers.get('content-type') || '').includes('text/html');
      if (!html || !new TextDecoder().decode(body.slice(0, 4096)).includes('<title>CrowdSec Challenge')) return [r, body];
      // Popups from a script are blocked, so the challenge is yours to pass in another tab; this one waits for the cookie.
      console.warn('board: the challenge is back: open the board in a new tab and pass it; trying again in 15 s');
      await sleep(15000);
    }
  };

  (async () => {
    console.log('board: waiting for the scraper');
    let n = 0;
    while (!stop) {
      let job;
      try {
        const r = await fetch(`${BRIDGE}/next`);
        if (r.status !== 200) continue; // 204: no work in the last 20 s
        job = await r.json();
      } catch {
        await sleep(5000); // the scraper is not running (yet)
        continue;
      }
      let status = 502, headers = {}, body = 'browser: fetch failed';
      try {
        const [r, b] = await get(job.url);
        [status, headers, body] = [r.status, Object.fromEntries(r.headers), b];
      } catch (e) {
        console.error('board:', job.url, e);
      }
      await fetch(`${BRIDGE}/done?id=${job.id}`, {
        method: 'POST',
        headers: { 'X-Status': String(status), 'X-Headers': encodeURIComponent(JSON.stringify(headers)) },
        body,
      }).catch(() => {});
      if (++n % 25 === 0) console.log(`board: ${n} pages`);
    }
    console.log('board: stopped');
  })();
})();
