import pytest
from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage, CartPage, CheckoutPage


class TestCheckout:
    """Test suite for the complete purchase flow."""

    def test_add_single_item_to_cart(self, logged_in_page: Page):
        """TC007 - User can add a product to cart."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart("sauce-labs-backpack")

        assert inventory.get_cart_count() == 1

    def test_add_multiple_items_to_cart(self, logged_in_page: Page):
        """TC008 - User can add multiple products to cart."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart("sauce-labs-backpack")
        inventory.add_item_to_cart("sauce-labs-bike-light")

        assert inventory.get_cart_count() == 2

    def test_remove_item_from_cart(self, logged_in_page: Page):
        """TC009 - User can remove an item from cart."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart("sauce-labs-backpack")
        assert inventory.get_cart_count() == 1

        inventory.remove_item_from_cart("sauce-labs-backpack")
        assert inventory.get_cart_count() == 0

    def test_complete_end_to_end_purchase(self, logged_in_page: Page):
        """TC010 - Full happy path: add item → checkout → confirm order."""
        # Add item
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart("sauce-labs-backpack")
        inventory.go_to_cart()

        # Proceed to checkout
        cart = CartPage(logged_in_page)
        assert "Sauce Labs Backpack" in cart.get_cart_items()
        cart.proceed_to_checkout()

        # Fill shipping info and complete order
        checkout = CheckoutPage(logged_in_page)
        checkout.fill_shipping_info("Test", "User", "560001")
        checkout.complete_order()

        assert checkout.get_confirmation_text() == "Thank you for your order!"

    def test_checkout_requires_first_name(self, logged_in_page: Page):
        """TC011 - Checkout form validates first name is required."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart("sauce-labs-backpack")
        inventory.go_to_cart()

        CartPage(logged_in_page).proceed_to_checkout()
        CheckoutPage(logged_in_page).fill_shipping_info("", "User", "560001")

        error = logged_in_page.locator('[data-test="error"]')
        expect(error).to_be_visible()
        expect(error).to_contain_text("First Name is required")

    def test_products_are_displayed_on_inventory_page(self, logged_in_page: Page):
        """TC012 - Inventory page shows all products."""
        inventory = InventoryPage(logged_in_page)
        products = inventory.get_all_product_names()

        assert len(products) == 6, f"Expected 6 products, got {len(products)}"
