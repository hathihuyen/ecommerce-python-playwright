from pytest_bdd import scenarios
from steps.common_steps import click_login_button, enter_test_credentials, navigate_to_login_page

scenarios('../features/login.feature')
