from playwright.sync_api import sync_playwright

def test_booking_without_seat():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://localhost:3000/events")

        page.click("text=Book Now")
        page.click("text=Pay Now")  # No seat selected

        assert "Select a seat" in page.content()  # Expected validation
        browser.close()