import pytest
from pytest_bdd import given, when

from config import TEST_EMAIL, TEST_PASSWORD
from pages.login_page import LoginPage


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@given("the user navigates to the login page")
def navigate_to_login_page(login_page):
    login_page.navigate()


@when("the user enters the test credentials")
def enter_test_credentials(login_page):
    login_page.login(TEST_EMAIL, TEST_PASSWORD)


@when("clicks the login button")
def click_login_button(login_page):
    login_page.click_login_button()