"""Run against a dedicated local instance with a temporary history database."""
from playwright.sync_api import sync_playwright


def main():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        page.goto("http://127.0.0.1:8000")
        page.select_option("#target", "mock-weak")
        with page.expect_response(lambda r: r.url.endswith("/scans") and r.request.method=="POST") as response:
            page.click("#run")
        assert response.value.status == 201
        page.wait_for_function("document.querySelectorAll('article strong').length === 3")
        assert page.locator("article strong").all_text_contents() == ["Failed"] * 3
        page.reload()
        page.wait_for_selector("article strong")
        assert page.locator("article strong").all_text_contents() == ["Failed"] * 3
        browser.close()


if __name__ == "__main__":
    main()
