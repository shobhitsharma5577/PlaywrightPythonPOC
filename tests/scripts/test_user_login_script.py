from playwright.sync_api import Page, expect
import re

def test_login_account_order_address_logout(page) -> None:
    page.reload(timeout=40000, wait_until="load")
    # Login flow
    page.get_by_role("button", name="LOGIN", exact=True).click()
    page.get_by_role("textbox", name="EMAIL OR PHONE*").fill("Testorder2@yopmail.com")
    expect(page.get_by_role("textbox", name="EMAIL OR PHONE*")).to_have_value("Testorder2@yopmail.com")
    expect(page.get_by_text("Enter your Email or Phone")).to_be_visible()
    expect(page.get_by_role("textbox", name="EMAIL OR PHONE*")).to_be_visible()
    expect(page.get_by_role("textbox", name="PASSWORD*")).to_be_visible()
    expect(page.get_by_role("button", name="Forgot password?")).to_be_visible()
    expect(page.get_by_role("button", name="Sign In")).to_be_visible()
    page.get_by_role("textbox", name="PASSWORD*").fill("Test@123")
    expect(page.get_by_role("textbox", name="PASSWORD*")).to_have_value("Test@123")
    page.get_by_role("button", name="Sign In").click()

    # Open account menu and navigate to profile
    page.locator("#headerTop").get_by_role("button", name="header-account-icon").click()
    page.get_by_role("link", name="accountMy Profile").click()

    # Navigate through account pages
    page.get_by_role("link", name="Club Apparel Loyalty").click()
    expect(page.locator(".MyAccount-TabContent")).to_be_visible()
    page.get_by_label("My Account page").get_by_role("link", name="My Profile").click()
    expect(page.locator("h1")).to_contain_text("My Profile")
    page.get_by_role("link", name="My Wallet").click()
    page.get_by_role("link", name="My Orders").click()
    expect(page.locator("h1")).to_contain_text("My Orders")
    # If a specific order is there, try to click on it
    try:
        page.get_by_role("button", name=re.compile(r"Order #\d+ - canceled")).click()
    except:
        print("Order not found or already removed")

    # Navigate Return/Exchange page
    page.get_by_role("link", name="My Return/Exchange").click()

    # Try clicking a recent return request if available
    try:
        page.get_by_role("link", name=re.compile(r"RSA\d+ May \d+, 2025")).click()
    except:
        print("Return request not found")

    # Wishlist
    page.get_by_role("link", name="My wishlist").click()
    expect(page.locator("h1")).to_contain_text("My wishlist")

    # Address Book
    page.get_by_role("link", name="My Address Book").click()
    expect(page.locator("h1")).to_contain_text("My Address Book")

    # Payments
    page.get_by_role("link", name="Payments").click()
    expect(page.locator("h1")).to_contain_text("Payment Methods")

    # Logout
    page.get_by_role("link", name="Logout").click()