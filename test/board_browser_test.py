# /// script
# requires-python = ">=3.11"
# dependencies = ["requests"]
# ///
"""The asserts of scrapers/browser.py (the board with Firefox's cookie, or through your browser's tab), with this script
as the board and the tab, no browser or network: uv run test/board_browser_test.py"""

import json
import os
import sys
import threading
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import quote

import requests

ROOT = Path(__file__).resolve().parent.parent
os.environ["BOARD_BROWSER"] = "1"
sys.path.insert(0, str(ROOT / "scrapers"))
import browser  # noqa: E402
import common  # noqa: E402

BRIDGE = f"http://127.0.0.1:{browser.PORT}"


def tab(path, origin=browser.ORIGIN, data=None, headers=()):
    req = urllib.request.Request(BRIDGE + path, data=data, headers={"Origin": origin, **dict(headers)})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""


def answer(status, headers, body):
    """Take the next URL and answer it as browser.js does."""
    code, job = tab("/next")
    assert code == 200, code
    job = json.loads(job)
    tab(f"/done?id={job['id']}", data=body, headers={"X-Status": str(status), "X-Headers": quote(json.dumps(headers))})
    return job["url"]


def check():
    url = "https://nastava.mas.bg.ac.rs/nastava/viewtopic.php?t=1"
    got = {}
    t = threading.Thread(target=lambda: got.update(r=common.session().get(url, timeout=60)))
    t.start()
    browser.start()
    # Content-Disposition as fetch() gives it: UTF-8 bytes as latin-1 characters, as requests has them too.
    name = "Šema.pdf".encode().decode("latin-1")
    assert answer(200, {"content-type": "text/html; charset=UTF-8", "content-disposition": f'attachment; filename="{name}"'},
                  "<p>čćž</p>".encode()) == url
    t.join(10)
    r = got["r"]
    assert (r.status_code, r.text, r.headers["Content-Type"]) == (200, "<p>čćž</p>", "text/html; charset=UTF-8")
    assert r.headers["Content-Disposition"].encode("latin-1").decode() == 'attachment; filename="Šema.pdf"'

    # A 403 through the tab stops the scraper, as a direct one does (common.stop_on).
    t = threading.Thread(target=lambda: got.update(e=_blocked(url)))
    t.start()
    answer(403, {}, b"")
    t.join(10)
    assert got["e"], "403 did not raise Blocked"

    # Another site's page gets nothing.
    assert tab("/next", origin="https://example.com")[0] == 403
    assert tab("/done?id=1", origin="https://example.com", data=b"x", headers={"X-Status": "200"})[0] == 403


def _blocked(url):
    try:
        common.session().get(url)
    except common.Blocked:
        return True
    return False


def check_firefox():
    asked, passes = [], ["new"]

    def board(self, request, **kw):
        cookie = request.headers.get("Cookie") or ""
        asked.append((request.headers["User-Agent"], cookie))
        r = requests.Response()
        r.status_code, r.url, r.request, r.headers["Content-Type"] = 200, request.url, request, "text/html"
        r._content = b"board" if f"__crowdsec_challenge={passes[0]}" in cookie else b"<html><title>CrowdSec Challenge</title>"
        return r

    requests.adapters.HTTPAdapter.send = board
    has = [None]
    browser.firefox = lambda: has[0]
    s = requests.Session()
    s.headers["User-Agent"] = "own"
    s.cookies["sid"] = "1"
    s.mount(browser.ORIGIN, browser.Firefox())

    def challenged():
        try:
            s.get(browser.ORIGIN)
        except common.Challenged:
            return True

    # No Firefox open: the challenge's page is never given to a scraper.
    assert challenged() and asked == [("own", "sid=1")], asked
    # Its cookie after the challenge, beside the session's own; from then on at once.
    has[0] = ("ff", "new")
    assert s.get(browser.ORIGIN).text == s.get(browser.ORIGIN).text == "board"
    assert asked[1:] == [("own", "sid=1")] + [("ff", "sid=1; __crowdsec_challenge=new")] * 2, asked
    # It got old: raised, not asked twice with the same one; a newer one from Firefox goes on.
    passes[0], n = "newer", len(asked)
    assert challenged() and len(asked) == n + 1
    has[0] = ("ff", "newer")
    assert s.get(browser.ORIGIN).text == "board"


check()
check_firefox()
print("board_browser_test: ok")
