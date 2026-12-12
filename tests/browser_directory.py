"""Exercise actual directory in Chromium at desktop and mobile widths."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import expect, sync_playwright

root = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root / "docs")))
Thread(target=server.serve_forever, daemon=True).start()
(root / "screenshots").mkdir(exist_ok=True)
try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, width, height in [("desktop", 1440, 900), ("mobile", 390, 844)]:
            page = browser.new_page(viewport={"width": width, "height": height})
            page.goto(f"http://127.0.0.1:{server.server_port}")
            expect(page.locator("article").first).to_be_visible()
            expect(page.get_by_role("main")).to_have_count(1)
            expect(page.get_by_role("searchbox", name="Search agents")).to_be_visible()
            expect(page.get_by_role("combobox", name="Implementation status")).to_be_visible()
            page.keyboard.press("Tab")
            expect(page.get_by_role("link", name="Skip to content")).to_be_focused()
            page.keyboard.press("Enter")
            page.locator("#search").fill("chatbot")
            expect(page.get_by_role("link", name="Chatbot", exact=True)).to_be_visible()
            page.locator("#filter").select_option("source")
            expect(page.get_by_role("link", name="Chatbot", exact=True)).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.screenshot(path=str(root / "screenshots" / f"{name}.png"))
            page.locator("#search").fill("zzzz-no-match-zzzz")
            expect(page.locator("article")).to_have_count(0)
            page.goto(f"http://127.0.0.1:{server.server_port}/demo.html")
            page.locator("#sample").fill("Hello world")
            page.locator("#run").click()
            expect(page.locator("#output")).to_contain_text("Hello world")
            page.locator("#demo").select_option("summary")
            page.locator("#run").click()
            expect(page.locator("#output")).to_contain_text("Words: 2")
            page.locator("#sample").fill("")
            page.locator("#run").click()
            expect(page.locator("#output")).to_contain_text("Enter some text")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.screenshot(path=str(root / "screenshots" / f"demo-{name}.png"))
            page.close()
        browser.close()
finally:
    server.shutdown()
    server.server_close()
