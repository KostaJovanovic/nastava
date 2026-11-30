"""The board through your own browser, past CrowdSec's challenge (since 2026-11-26), as igmusic's console script does.

With BOARD_BROWSER=1, common.session() sends the board's requests here: a server on localhost:PORT hands each URL to
scrapers/browser.js, pasted in the console of a nastava.mas.bg.ac.rs tab that passed the challenge. The tab fetches it
with its cookie and posts the answer back, so nastava.py and documents.py run unchanged:
  BOARD_BROWSER=1 uv run scrapers/nastava.py feed
"""

import json
import queue
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlsplit

import requests
from requests.adapters import BaseAdapter
from requests.structures import CaseInsensitiveDict

PORT = 8765
ORIGIN = "https://nastava.mas.bg.ac.rs"
JOBS = queue.Queue()  # (id, url) for the tab
DONE = {}  # id -> [threading.Event, answer]
_seen = [0.0]  # when the tab last asked for work
_ids = iter(range(1, 1 << 62))
_start = threading.Lock()
_server = None


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def head(self, code, extra=()):
        self.send_response(code)
        self.send_header("Access-Control-Allow-Origin", ORIGIN)
        for h in extra:
            self.send_header(*h)
        self.end_headers()

    def allowed(self):
        # Only the board's tab: another site's page could otherwise read the URLs or answer with its own pages.
        if self.headers.get("Origin") == ORIGIN:
            return True
        self.head(403)
        return False

    def do_OPTIONS(self):
        if self.allowed():
            self.head(204, [("Access-Control-Allow-Methods", "GET, POST"), ("Access-Control-Allow-Headers", "X-Status, X-Headers"),
                            ("Access-Control-Allow-Private-Network", "true")])

    def do_GET(self):  # /next: the tab's long poll for a URL
        if not self.allowed():
            return
        _seen[0] = time.monotonic()
        try:
            job_id, url = JOBS.get(timeout=20)
        except queue.Empty:
            return self.head(204)
        body = json.dumps({"id": job_id, "url": url}).encode()
        self.head(200, [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
        self.wfile.write(body)

    def do_POST(self):  # /done?id=N: the answer, its body as the board sent it
        data = self.rfile.read(int(self.headers.get("Content-Length") or 0))  # read first: unread, the reply resets
        if not self.allowed():
            return
        job = DONE.get(int(parse_qs(urlsplit(self.path).query).get("id", ["0"])[0]))
        if job:
            # fetch() gives headers as latin-1 strings, as requests does; encodeURIComponent made them ASCII for the trip.
            job[1] = (int(self.headers["X-Status"]), json.loads(unquote(self.headers.get("X-Headers") or "{}")), data)
            job[0].set()
        self.head(204)


def start():
    global _server
    with _start:
        if _server is None:
            _server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
            _server.daemon_threads = True
            threading.Thread(target=_server.serve_forever, daemon=True).start()


def ask(url):
    """(status, headers, body) of url, as the tab fetched it. Waits for the tab as long as it takes (Ctrl+C stops)."""
    start()
    job_id = next(_ids)
    DONE[job_id] = [threading.Event(), None]
    JOBS.put((job_id, url))
    try:
        while not DONE[job_id][0].wait(30):
            if time.monotonic() - _seen[0] > 30:
                print(f"browser: waiting for the tab: paste scrapers/browser.js into the console (F12) of {ORIGIN}/nastava/", flush=True)
        return DONE[job_id][1]
    finally:
        del DONE[job_id]


class Adapter(BaseAdapter):
    """requests' transport for the board's host: the session's checks and run log (common.py) stay as they are."""

    def send(self, request, **kw):
        status, headers, body = ask(request.url)
        r = requests.Response()
        r.status_code, r.headers, r._content, r._content_consumed = status, CaseInsensitiveDict(headers), body, True
        r.url, r.request, r.encoding = request.url, request, requests.utils.get_encoding_from_headers(r.headers)
        return r

    def close(self):
        pass
