"""
Pytest configuration and fixtures for Playwright tests
"""
import pytest
from playwright.sync_api import Playwright, Browser, BrowserContext, Page
from config.playwright_config import PlaywrightConfig


@pytest.fixture(scope="session")
def playwright():
    """Playwright session fixture"""
    with Playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright: Playwright):
    """Browser session fixture"""
    browser_type = getattr(playwright, PlaywrightConfig.BROWSER)
    browser = browser_type.launch(**PlaywrightConfig.get_browser_options())
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser):
    """Browser context fixture (fresh for each test)"""
    context = browser.new_context(**PlaywrightConfig.get_context_options())
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext):
    """Page fixture (fresh for each test)"""
    page = context.new_page()
    page.set_default_timeout(PlaywrightConfig.DEFAULT_TIMEOUT)
    page.set_default_navigation_timeout(PlaywrightConfig.NAVIGATION_TIMEOUT)
    yield page


@pytest.fixture(autouse=True)
def auto_screenshot_on_failure(request, page: Page):
    """Automatically take screenshot on test failure"""
    yield
    if request.node.rep_call.failed and PlaywrightConfig.SCREENSHOT_ON_FAILURE:
        test_name = request.node.name
        from utils.browser_utils import BrowserUtils
        BrowserUtils.take_screenshot(page, f"failure_{test_name}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture test results for screenshot functionality"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
