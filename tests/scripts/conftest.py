import os
import shutil
from platform import architecture, processor

import allure
import pytest
from playwright.sync_api import Playwright, sync_playwright

# Fixture to launch browser or Browser setup fixture
@pytest.fixture(params=["chrome"], scope="module")
def browser_set_up(request):
    browser_type = request.param
    with sync_playwright() as p:
        if browser_type == "chrome":
            browser = p.chromium.launch(headless=False, channel="chrome")
        elif browser_type == "firefox":
            browser = p.firefox.launch(headless=False)
        else:
            raise ValueError(f"Unsupported Browser:{browser_type}")
        yield browser
        browser.close()

# Page and context setup
@pytest.fixture(scope="module")
def page(browser_set_up):
    video_dir = os.path.join(os.getcwd(),"Videos")
    trace_dir = os.path.join(os.getcwd(),"Traces")
    os.makedirs(video_dir, exist_ok=True)
    os.makedirs(trace_dir, exist_ok=True)

    context = browser_set_up.new_context(
        geolocation=None,
        permissions=[],
        locale="en-US",
        record_video_dir="Videos/"
    )

    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.set_viewport_size({"width": 1500, "height": 1050})

    yield page

    context.tracing.stop(path=os.path.join(trace_dir, "Traces.zip"))
    page.close()
    context.close()


# Auto-used fixture to navigate to base URL before each test
@pytest.fixture(autouse=True)
def browser_navigate(page):
    page.goto("https://en-ae.6thstreet.com/women.html",wait_until="domcontentloaded")


# Automatically takes screenshot on test failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Execute the test and get the result
    outcome = yield
    report = outcome.get_result()

    # Only capture screenshot upon a test failure during the 'call' phase
    if report.failed and report.when == "call":
        page = item.funcargs.get("page", None)
        test_name = item.name
        phase = report.when

        # Build the screenshot path: <project-root>/screenshots/failed/
        root = os.getcwd()
        screenshots_dir = os.path.join(root, "screenshots", "failed")
        os.makedirs(screenshots_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshots_dir, f"{phase}_failed_{test_name}.png")

        if page:
            # Save the screenshot
            page.screenshot(path=screenshot_path, full_page=True)

            # Attach directly from memory to Allure for reliability :contentReference[oaicite:1]{index=1}
            with open(screenshot_path, "rb") as f:
                allure.attach(
                    f.read(),
                    name=f"Failure Screenshot - {test_name} [{phase}]",
                    attachment_type=allure.attachment_type.PNG
                )
