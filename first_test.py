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

I already have a working self-healing Selenium/Robot Framework implementation. DO NOT rewrite the framework from scratch.

Your task is to review and improve the existing healing code while preserving all current functionality.

Current healing flow:

* Try original locator
* Load stored metadata
* Container-based scan using ancestor/container IDs
* Full DOM scan
* Iframe-aware scan
* Similarity scoring using id, name, class, text, placeholder, aria-label, tag, title, type, ancestorId, and ancestorPath
* Select best candidate above threshold
* Generate healed locator
* Update metadata JSON
* Execute action through resilience layer (wait, popup handling, scroll, JS fallback)

Requirements:

1. Keep all existing logic intact.
2. Do not remove any current functionality.
3. Improve healing accuracy and stability.
4. Reduce false positives.
5. Add support for enterprise-scale applications.
6. Make only incremental improvements to the current code.

Analyze the existing code and implement improvements for:

* Dynamic ID handling
* Better similarity scoring
* Confidence-based healing
* Candidate ranking optimization
* Duplicate element resolution
* Stale element recovery
* Nested iframe support
* Shadow DOM support
* Dynamic React/Angular re-renders
* Loading overlay detection
* Session timeout detection
* Improved metadata storage
* Healing history tracking
* Retry and recovery strategies
* Performance optimization for large DOMs
* Better logging and debugging information

For every change:

* Explain the issue in the current implementation.
* Show the exact code modifications required.
* Provide updated functions instead of pseudocode.
* Maintain backward compatibility.
* Minimize changes to the existing architecture.
* Preserve all public interfaces and existing test cases.

Prioritize practical improvements that can be directly merged into the current codebase without requiring a complete redesign.
