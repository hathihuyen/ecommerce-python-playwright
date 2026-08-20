import pytest
from pytest_bdd import scenarios, when, then, parsers
from pages.search_page import SearchPage
from steps.common_steps import click_login_button, enter_test_credentials, navigate_to_login_page

scenarios('../features/search.feature')

@pytest.fixture
def search_page(page):
    return SearchPage(page)

@when(parsers.parse('the user searches for text "{query}"'))
def search_for_product(search_page, query):
    search_page.search(query)

@then(parsers.parse('the search results should display product "{product_name}"'))
def verify_product_in_results(search_page, product_name):
    assert search_page.is_product_present(product_name), f"Expected product '{product_name}' not found in search results."