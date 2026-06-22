from playwright.sync_api import sync_playwright
from urllib.parse import quote_plus

song = input("Song: ")

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    page.goto(
        "https://www.youtube.com/results?search_query="
        + quote_plus(song)
    )

    page.wait_for_timeout(5000)

    page.locator(
        "ytd-video-renderer a#thumbnail"
    ).first.click()

    print("Playing song...")

    input("Press ENTER to close browser...")