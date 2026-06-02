from playwright.sync_api import sync_playwright
from healer import heal_locator
import os

BROKEN_LOCATOR = "#login-btn"

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    html_path = os.path.abspath(
        "login.html"
    )

    page.goto(
        f"file:///{html_path}"
    )

    try:

        page.locator(
            BROKEN_LOCATOR
        ).click()

        print(
            "Original locator worked"
        )

    except Exception:

        print(
            "Locator failed"
        )

        dom = page.content()

        new_locator = heal_locator(
            BROKEN_LOCATOR,
            dom
        )

        print(
            "LLM Suggested:",
            new_locator
        )

        page.locator(
            new_locator
        ).click()

        print(
            "Self Healing Success"
        )

    browser.close()