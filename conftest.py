import pytest
from playwright.sync_api import sync_playwright, Page, Browser
from typing import Generator

BASE_URL = "https://www.saucedemo.com"
VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"


@pytest.fixture(scope="session")
def browser_instance():
    """Session-scoped browser instance."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser_instance: Browser) -> Generator[Page, None, None]:
    """Function-scoped page with fresh context per test."""
    context = browser_instance.new_context(
        viewport={"width": 1280, "height": 720},
        record_video_dir="reports/videos/"
    )
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="function")
def logged_in_page(page: Page) -> Page:
    """Pre-authenticated page fixture — reuse across tests."""
    page.goto(BASE_URL)
    page.fill("#user-name", VALID_USER)
    page.fill("#password", VALID_PASSWORD)
    page.click("#login-button")
    page.wait_for_url("**/inventory.html")
    return page
