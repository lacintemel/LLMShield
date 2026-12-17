"""Run against a dedicated local instance with a temporary history database."""
import json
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
        baseline = response.value.json()["id"]
        page.reload()
        page.wait_for_selector("article strong")
        assert page.locator("article strong").all_text_contents() == ["Failed"] * 3
        page.select_option("#severity", "High")
        assert page.locator("#count").inner_text() == "1 of 3 controls"
        page.fill("#search", "no-matching-control")
        assert page.locator("#count").inner_text() == "0 of 3 controls"
        with page.expect_download() as download:
            page.click("#sarif")
        exported = json.loads(download.value.path().read_text())["runs"][0]
        assert exported["properties"]["assessmentId"] == baseline
        assert len(exported["results"]) == 3
        page.fill("#search", "")
        page.select_option("#severity", "")
        page.select_option("#target", "mock-secure")
        with page.expect_response(lambda r: r.url.endswith("/scans") and r.request.method == "POST") as second:
            page.click("#run")
        candidate = second.value.json()["id"]
        page.select_option("#baseline", baseline)
        page.select_option("#candidate", candidate)
        page.click("#compare")
        page.get_by_text("0 → 100 (+100 points) · Coverage 100%").wait_for()
        assert page.locator("#changes tbody tr").count() == 3
        for _ in range(49):
            assert page.request.post("http://127.0.0.1:8000/scans", data={"target": "mock-secure"}).ok
        page.reload()
        page.wait_for_selector("#older")
        assert page.locator("#history button").count() == 50
        page.click("#compare")
        page.wait_for_selector("#changes tbody tr")
        selections = [page.input_value(selector) for selector in ("#baseline", "#candidate")]
        page.click("#older")
        page.wait_for_selector("#older", state="hidden")
        assert page.locator("#history button").count() >= 51
        assert [page.input_value(selector) for selector in ("#baseline", "#candidate")] == selections
        assert page.locator("#changes tbody tr").count() == 3
        page.select_option("#baseline", baseline)
        browser.close()


if __name__ == "__main__":
    main()
