import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from pages.search_page import SearchPage
from pages.login_page import LoginPage

scenarios('../features/search.feature')

@pytest.fixture
def search_page(page):
    return SearchPage(page)

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@given("the user navigates to the login page")
def navigate_to_login_page(login_page):
    login_page.navigate()

@when(parsers.parse('the user enters email "{email}" and password "{password}"'))
def enter_credentials(login_page, email, password):
    login_page.login(email, password)

@when("clicks the login button")
def click_login_button(login_page):
    login_page.click_login_button()

@when(parsers.parse('the user searches for text "{query}"'))
def search_for_product(search_page, query):
    search_page.search(query)

@then(parsers.parse('the search results should display product "{product_name}"'))
def verify_product_in_results(search_page, product_name):
    assert search_page.is_product_present(product_name), f"Expected product '{product_name}' not found in search results."