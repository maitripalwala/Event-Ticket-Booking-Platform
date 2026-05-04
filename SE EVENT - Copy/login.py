from playwright.sync_api import sync_playwright

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://localhost:3000/login")

        page.fill("#email", "test@example.com")
        page.fill("#password", "123456")
        page.click("button[type='submit']")

        assert "Dashboard" in page.content()
        browser.close()