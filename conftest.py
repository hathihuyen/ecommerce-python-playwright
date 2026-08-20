# This is a special configuration file used by pytest to define 
# fixtures and other configurations that can be shared across multiple 
# test files. It is automatically discovered by pytest when running tests 
# in the same directory or subdirectories.
import pytest
from playwright.sync_api import sync_playwright

pytest_plugins = ("steps.common_steps",)

@pytest.fixture(scope="session")
def browser():
    """Fixture to launch a browser instance for the entire test session."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    """Fixture to create a new browser context and page for each test."""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()