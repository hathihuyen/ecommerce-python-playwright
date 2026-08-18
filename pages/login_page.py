from playwright.sync_api import Page, Locator


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.URL = "https://naveenautomationlabs.com/opencart/index.php?route=account"
        # Locators
        self.email_input: Locator = page.locator("input#input-email")
        self.password_input: Locator = page.locator("input#input-password")
        self.login_btn: Locator = page.locator("input[type='submit']")

    def navigate(self):
        self.page.goto(f"{self.URL}/login")

    def login(self, username: str, password: str):
        """Perform full login flow: fill credentials and click login.

        If wait_for_navigation is True the method will wait for a navigation event after clicking the
        login button. Set to False if the site performs an AJAX login that does not change the URL.
        """
        self.email_input.fill(username)
        self.password_input.fill(password)

    def click_login_button(self):
        self.login_btn.click()

    def is_login_button_enabled(self):
        """Return True if the login button is enabled (clickable)."""
        return self.login_btn.is_enabled()

    def is_logged_in(self) -> bool:
        """Check if the user is logged in by looking for a logout button or user profile element."""
        return self.page.locator("#logoutBtn").is_visible()

    def get_error_message(self) -> str:
        """Return the error message text if present, otherwise return an empty string."""
        error_locator = self.page.locator(".error-message")  # Adjust selector as needed
        if error_locator.is_visible():
            return error_locator.text_content()
        return ""
