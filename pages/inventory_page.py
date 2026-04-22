from playwright.sync_api import Page, expect


class InventoryPage:
    """Page Object Model for the products/inventory page."""

    def __init__(self, page: Page):
        self.page = page
        self.page_title = page.locator(".title")
        self.cart_icon = page.locator(".shopping_cart_link")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def add_item_to_cart(self, item_test_id: str):
        """Add item by its data-test attribute."""
        self.page.locator(f'[data-test="add-to-cart-{item_test_id}"]').click()
        return self

    def remove_item_from_cart(self, item_test_id: str):
        self.page.locator(f'[data-test="remove-{item_test_id}"]').click()
        return self

    def get_cart_count(self) -> int:
        if self.cart_badge.is_visible():
            return int(self.cart_badge.inner_text())
        return 0

    def go_to_cart(self):
        self.cart_icon.click()
        return self

    def get_all_product_names(self) -> list[str]:
        return self.page.locator(".inventory_item_name").all_inner_texts()


class CartPage:
    """Page Object Model for the shopping cart page."""

    def __init__(self, page: Page):
        self.page = page
        self.checkout_button = page.locator('[data-test="checkout"]')
        self.continue_shopping = page.locator('[data-test="continue-shopping"]')

    def get_cart_items(self) -> list[str]:
        return self.page.locator(".inventory_item_name").all_inner_texts()

    def proceed_to_checkout(self):
        self.checkout_button.click()
        return self


class CheckoutPage:
    """Page Object Model for the checkout flow."""

    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.confirmation_header = page.locator(".complete-header")

    def fill_shipping_info(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_button.click()
        return self

    def complete_order(self):
        self.finish_button.click()
        return self

    def get_confirmation_text(self) -> str:
        return self.confirmation_header.inner_text()
