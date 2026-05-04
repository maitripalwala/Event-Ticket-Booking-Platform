from playwright.sync_api import sync_playwright

def test_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://localhost:3000")

        page.fill("#search", "concert")
        page.press("#search", "Enter")

        assert "concert" in page.content().lower()
        browser.close()