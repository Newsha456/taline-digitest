from __future__ import annotations

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from config.settings import (
    DEFAULT_TIMEOUT,
    HEADLESS,
    NAVIGATION_TIMEOUT,
    SCREENSHOTS_DIR,
    SLOW_MO,
    TRACES_DIR,
    USER_AGENT,
    VIDEOS_DIR,
)


@pytest.fixture(scope="session")
def playwright_instance() -> Playwright:
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Browser:
    br = playwright_instance.chromium.launch(
        headless=HEADLESS,
        slow_mo=SLOW_MO,
        args=["--disable-blink-features=AutomationControlled"],
    )
    yield br
    br.close()


@pytest.fixture
def context(browser: Browser) -> BrowserContext:
    ctx = browser.new_context(
        viewport={"width": 1440, "height": 900},
        locale="fa-IR",
        timezone_id="Asia/Tehran",
        user_agent=USER_AGENT,
        record_video_dir=str(VIDEOS_DIR),
        record_video_size={"width": 1440, "height": 900},
    )
    ctx.set_default_timeout(DEFAULT_TIMEOUT)
    ctx.set_default_navigation_timeout(NAVIGATION_TIMEOUT)
    ctx.add_init_script(
        "Object.defineProperty(navigator, 'webdriver', { get: () => undefined });"
    )
    ctx.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield ctx
    ctx.close()


@pytest.fixture
def page(context: BrowserContext) -> Page:
    yield context.new_page()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or report.passed:
        return

    page: Page | None = item.funcargs.get("page")
    if page is None or page.is_closed():
        return

    name = item.name.replace("/", "_")
    try:
        shot = SCREENSHOTS_DIR / f"{name}.png"
        page.screenshot(path=str(shot), full_page=True)
        report.sections.append(("screenshot", str(shot)))
    except Exception:
        pass

    try:
        trace = TRACES_DIR / f"{name}.zip"
        page.context.tracing.stop(path=str(trace))
        report.sections.append(("trace", str(trace)))
        page.context.tracing.start(screenshots=True, snapshots=True, sources=True)
    except Exception:
        pass
