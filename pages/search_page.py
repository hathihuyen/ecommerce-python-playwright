from playwright.sync_api import Page, Locator

class SearchPage:
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.search_input: Locator = page.get_by_placeholder("Search")
        self.search_button: Locator = page.locator("button[class='btn btn-default btn-lg']")
        self.search_results: Locator = page.locator(".product-layout")

    def navigate(self):
        """Navigate to the search page root URL."""
        self.page.goto(self.URL)

    def search(self, query: str):
        """Perform a search with the given query."""
        self.search_input.fill(query)
        self.search_button.click()

    def is_product_present(self, product_name: str) -> bool:
        """Check if a product with the given name is present in the search results."""
        returnLocator = self.page.locator(f"text={product_name}")
        try:
            return returnLocator.count() > 0
        except Exception:
            return False

    def get_search_results_count(self) -> int:
        """Return the number of search results found."""
        return self.search_results.count()