import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"


class TestLogin:
    """Test suite for login functionality."""

    def test_successful_login_with_valid_credentials(self, page: Page):
        """TC001 - Valid user can login successfully."""
        login = LoginPage(page).navigate()
        login.login(VALID_USER, VALID_PASSWORD)

        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
        expect(page.locator(".title")).to_have_text("Products")

    def test_login_fails_with_invalid_password(self, page: Page):
        """TC002 - Login rejected with wrong password."""
        login = LoginPage(page).navigate()
        login.login(VALID_USER, "wrong_password")

        assert login.is_error_visible(), "Error message should be visible"
        assert "Username and password do not match" in login.get_error_message()

    def test_login_fails_with_empty_username(self, page: Page):
        """TC003 - Login rejected when username is empty."""
        login = LoginPage(page).navigate()
        login.login("", VALID_PASSWORD)

        assert login.is_error_visible()
        assert "Username is required" in login.get_error_message()

    def test_login_fails_with_empty_password(self, page: Page):
        """TC004 - Login rejected when password is empty."""
        login = LoginPage(page).navigate()
        login.login(VALID_USER, "")

        assert login.is_error_visible()
        assert "Password is required" in login.get_error_message()

    def test_locked_out_user_cannot_login(self, page: Page):
        """TC005 - Locked out user sees appropriate error."""
        login = LoginPage(page).navigate()
        login.login("locked_out_user", VALID_PASSWORD)

        assert login.is_error_visible()
        assert "locked out" in login.get_error_message().lower()

    def test_login_page_title(self, page: Page):
        """TC006 - Login page has correct title."""
        LoginPage(page).navigate()
        expect(page).to_have_title("Swag Labs")
