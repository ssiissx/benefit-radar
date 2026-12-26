"""Run from the repository root with Python, playwright and Chromium."""
import shutil
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=shutil.which("chromium"))
    page = browser.new_page(viewport={"width": 360, "height": 800})
    page.set_default_timeout(6000)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    url = f"http://localhost:{server.server_port}/"
    # 수집량이나 마감일과 무관하게 300건 경계를 검사한다.
    fixture = {"meta": {"updated_at": "2020-01-01", "counts": {"recommended": 0, "new": 0, "closing_soon": 0}},
               "items": [{"id": str(i), "title": f"혜택 {i}", "region": "전국", "score": i}
                         for i in range(321)]}
    page.route("**/data/benefits.json*", lambda route: route.fulfill(json=fixture))
    page.goto(url)
    page.wait_for_selector("#banner:text('이틀')")
    page.click('[data-tab="all"]')
    page.wait_for_selector(".card")
    assert page.locator(".card").count() == 40
    for _ in range(7):
        page.click("#more")
    assert page.locator(".card").count() == 320
    page.click("#more")
    assert page.locator(".card").count() == 321
    assert page.is_hidden("#more")
    page.fill("#q", "zzzzzzzzzzzzzzz")
    assert page.is_hidden("#more")
    assert page.locator(".card").count() == 0
    assert not errors, errors
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    browser.close()
server.shutdown()
