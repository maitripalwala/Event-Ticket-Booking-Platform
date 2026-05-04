from playwright.sync_api import sync_playwright

def test_booking():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://localhost:3000/events")

        page.click("text=Book Now")
        page.click("text=Seat A1")
        page.click("text=Pay Now")

        assert "Ticket Confirmed" in page.content()
        browser.close()