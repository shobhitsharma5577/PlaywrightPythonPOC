import  pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, channel= "chrome")
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context(
        record_video_dir="./Videos/"
    )
    # Start tracing before creating / navigating a page.
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.set_viewport_size({"width": 1500, "height": 1050})
    page.goto("https://way2Automation.com")
    page.wait_for_timeout(4000)
    yield  page
    context.tracing.stop(path="./Traces/trace.zip")
    page.close()
    context.close()