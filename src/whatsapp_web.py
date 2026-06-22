from playwright.sync_api import sync_playwright
from urllib.parse import quote

contact = input("Contact Name: ")
message = input("Message: ")

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    page.goto("https://web.whatsapp.com")

    print("Waiting for WhatsApp Web...")

    page.wait_for_timeout(5000)

    search_box = page.locator('div[contenteditable="true"]').first

    search_box.click()

    search_box.fill(contact)

    page.wait_for_timeout(3000)

    page.keyboard.press("Enter")

    page.wait_for_timeout(2000)

    msg_box = page.locator(
        'div[contenteditable="true"][data-tab]'
    ).last

    msg_box.click()

    msg_box.fill(message)

    page.keyboard.press("Enter")

    print("Message sent!")

    input("Press ENTER to close...")