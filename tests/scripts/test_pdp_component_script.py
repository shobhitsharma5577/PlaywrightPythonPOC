import allure
import pytest
from playwright.sync_api import expect

expect.set_options(timeout=10_000)


def attach_element_screenshot(locator, name_prefix="Element"):
    # Attach screenshots of each visible locator element to Allure
    count = locator.count()
    if count == 0:
        allure.attach("No element found", name=f"{name_prefix} - Not Found",attachment_type=allure.attachment_type.TEXT)
        return
    for i in range(count):
        path = f"screenshots/UI/{name_prefix}_{i}.png"
        locator.nth(i).screenshot(path=path)
        with open(path, "rb") as f:
            allure.attach(f.read(), name=f"{name_prefix} {i + 1}", attachment_type=allure.attachment_type.PNG)


@allure.title("Verify Size Help Button and Popup on PDP")
@allure.feature("PDP UI component")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("Sanity")
@pytest.mark.skip
def test_validate_size_guide(page) -> None:
    product_name = "BKK15495_bright-green"

    with allure.step("Relaoding 6s Page"):
        page.reload(timeout=40000, wait_until="load")
        allure.attach(page.screenshot(full_page=True), name="Page Reloaded", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Entering product name :{product_name} into search box"):
        search_box = page.locator("#search-field")
        search_box.press_sequentially(product_name, delay=100)
        page.wait_for_timeout(4000)
        attach_element_screenshot(search_box, "Search Box")

    with allure.step("clicking on Listed product into search popup"):
        product_image = page.locator('li[class*="productContentLayoutLink"] img')
        attach_element_screenshot(product_image, "Listed Product")
        product_image.click()
        page.wait_for_timeout(6000)

    with allure.step("Validating size help Button on PDP"):
        size_help = page.locator("span:has-text('Size Help')")
        expect(size_help).to_be_visible()
        attach_element_screenshot(size_help, "Size Help Button")

    with allure.step("Clicking on size help button on PDP"):
        size_help.click()

    with allure.step("Validating size help Text and Image"):
        size_help_popup = page.locator("div.Popup-Content")
        size_guide_text = size_help_popup.locator("h1")
        expect(size_guide_text).to_have_text("SIZE GUIDE")
        size_guide_image = size_help_popup.locator("img")
        expect(size_guide_image).to_be_visible()
        attach_element_screenshot(size_guide_image, "Size Guide Image")
        page.get_by_role("button", name="Close").click()
        expect(size_help).to_be_visible()

    with allure.step("Clicking on Women Category"):
        women_button = page.get_by_role("button", name="Women", exact=True)
        women_button.click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")
        attach_element_screenshot(women_button, "Women Button")


@allure.title("Verify Product's Thumbnails on  PDP")
@allure.feature("PDP UI component")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("Sanity")
@pytest.mark.skip
def test_validate_thumbnail_images(page) -> None:
    product_name = "BKK15495_bright-green"
    with allure.step("Reloading 6s Page"):
        page.reload(timeout=40000, wait_until="load")
        allure.attach(page.screenshot(full_page=True), name="Page Reloaded", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Entering product name : {product_name} into search box"):
        search_box = page.locator("#search-field")
        search_box.press_sequentially(product_name, delay=100)
        page.wait_for_timeout(6000)
        attach_element_screenshot(search_box, "Search Box")

    with allure.step("clicking on Listed product into search popup"):
        product_image = page.locator('li[class*="productContentLayoutLink"] img')
        attach_element_screenshot(product_image, "Listed Product")
        product_image.click()
        page.wait_for_timeout(6000)

    with allure.step("Validating thumbnail on PDP"):
        thumbnails = page.locator("div[class='PDPGallery-Crumbs'] img")
        thumbnails.first.wait_for(state="visible", timeout=5000)
        thumb_nail_count = thumbnails.count()
        expect(thumbnails.first).to_be_visible()
        assert thumb_nail_count == 5, f"Expected at least 5 thumbnails, but found {thumb_nail_count}"
        allure.attach(str(thumb_nail_count), name="Thumbnail Count", attachment_type=allure.attachment_type.TEXT)
        attach_element_screenshot(thumbnails, "Thumbnail")

    with allure.step("Clicking on Women Category"):
        women_button = page.get_by_role("button", name="Women", exact=True)
        women_button.click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")
        attach_element_screenshot(women_button, "Women Button")


@allure.title("Verify Product View Count on PDP")
@allure.feature("PDP UI component")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("Sanity")
@pytest.mark.skip
def test_validate_product_viewing_count(page) -> None:
    product_name = 'LCW-S53336Z8-PPZ'
    with allure.step('Re-loading 6s Home Page'):
        page.reload(timeout=40000, wait_until="load")
        allure.attach(page.screenshot(full_page=True), name="Page Reloaded", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Entering product's name : {product_name} into search box"):
        search_box = page.locator("#search-field")
        search_box.press_sequentially(product_name, delay=100)
        page.wait_for_timeout(3000)
        attach_element_screenshot(search_box, "Search Box")

    with allure.step("clicking on Listed product into search popup"):
        product_image = page.locator('li[class*="productContentLayoutLink"] img')
        attach_element_screenshot(product_image, "Listed Product")
        product_image.click()
        page.wait_for_timeout(6000)

    with allure.step("validating product View Count/Added this to bag"):
        view_count = page.locator("span.PDPGalleryStrip-text").first
        view_count.scroll_into_view_if_needed()
        expect(page.locator("span.PDPGalleryStrip-text").first).to_be_visible()
        attach_element_screenshot(view_count, "ViewCount")

    with allure.step("Clicking on Women Category"):
        women_button = page.get_by_role("button", name="Women", exact=True)
        women_button.click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")
        attach_element_screenshot(women_button, "Women Button")

@allure.title("Verify Follow Button on PDP")
@allure.feature("PDP UI component")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("Sanity")
@pytest.mark.skip
def test_validate_follow_button(page) -> None:
    product_name = 'BKK15495_bright-green'
    with allure.step('Reloading 6s Home Page'):
        page.reload(timeout=40000, wait_until="load")
        allure.attach(page.screenshot(full_page=True), name="Page Reloaded", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Entering product's name : {product_name} into search box"):
        search_box = page.locator("#search-field")
        search_box.press_sequentially(product_name, delay=100)
        page.wait_for_timeout(3000)
        attach_element_screenshot(search_box, "Search Box")

    with allure.step("clicking on Listed product into search popup"):
        product_image = page.locator('li[class*="productContentLayoutLink"] img')
        attach_element_screenshot(product_image, "Listed Product")
        product_image.click()
        page.wait_for_timeout(6000)

    with allure.step("clicking on Follow Button"):
        follow_button = page.locator("a.brandFollow")
        follow_button.click()
        attach_element_screenshot(follow_button, "Follow Button")

    with allure.step("Validating Login Popup"):
        email_phone_textbox = page.get_by_role("textbox", name="EMAIL OR PHONE*")
        expect(page.get_by_role("textbox", name="EMAIL OR PHONE*")).to_be_visible()
        attach_element_screenshot(email_phone_textbox, "Email/Phone textbox")
        page.locator(".MyAccountOverlayV1-btnOutsidePopUpClose").click()

    with allure.step("Clicking on Women Category"):
        women_button = page.get_by_role("button", name="Women", exact=True)
        women_button.click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")
        attach_element_screenshot(women_button, "Women Button")


@allure.title("Verify following button on PDP")
@allure.feature("PDP UI component")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("Sanity")
@pytest.mark.skip
def test_validate_unfollow_button(page) -> None:
    product_name = 'BKK15495_bright-green'
    login_success_msg = "You are successfully logged in!"
    following_success_msg = "You've followed this brand"

    with allure.step('Reloading 6s Page'):
        page.reload(timeout=40000, wait_until="load")
        allure.attach(page.screenshot(full_page=True), name="Page Reloaded", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Entering product name : {product_name} into search box"):
        search_box = page.locator("#search-field")
        search_box.press_sequentially(product_name, delay=100)
        page.wait_for_timeout(2000)
        attach_element_screenshot(search_box, "Search Box")

    with allure.step("clicking on Listed product into search popup"):
        product_image = page.locator('li[class*="productContentLayoutLink"] img')
        attach_element_screenshot(product_image, "Listed Product")
        product_image.click()
        page.wait_for_timeout(6000)

    with allure.step("Clicking on user Icon on header"):
        user_icon = page.locator("#headerTop").get_by_role("button", name="header-account-icon").get_by_role("button")
        user_icon.click()
        attach_element_screenshot(user_icon, "User Icon")

    with allure.step("user clicks on Login button"):
        login_button = page.get_by_role("button", name="Login", exact=True)
        login_button.click()
        attach_element_screenshot(login_button, "Login Button")

    with allure.step("User Enter the email id "):
        user_email_textbox = page.get_by_role("textbox", name="EMAIL OR PHONE*")
        user_email_textbox.fill("Testorder2@yopmail.com")
        expect(page.get_by_text("Enter your Email or Phone")).to_be_visible()
        expect(page.get_by_role("button", name="Sign In")).to_be_visible()
        attach_element_screenshot(user_email_textbox, "Email ID")

    with allure.step("User enter the Password"):
        user_password_textbox = page.get_by_role("textbox", name="PASSWORD*")
        user_password_textbox.fill("Test@123")
        expect(page.get_by_role("textbox", name="PASSWORD*")).to_have_value("Test@123")
        attach_element_screenshot(user_password_textbox, "Password")

    with allure.step("Clicking on sign in button"):
        sign_in_button = page.get_by_role("button", name="Sign In")
        sign_in_button.click()
        attach_element_screenshot(sign_in_button, "Signin Button")

    with allure.step("Validating Login success Message"):
        login_success_lbl = page.locator("#root")
        expect(page.locator("#root")).to_contain_text(login_success_msg, timeout=5000)
        attach_element_screenshot(login_success_lbl, "Login message")

    with allure.step("Clicking on Follow button"):
        follow_button = page.locator("a").filter(has_text="Follow")
        expect(follow_button).to_be_visible()
        follow_button.click()

    with allure.step("Validating Brand Follow success Message"):
        following_success_lbl = page.locator("#root")
        expect(page.locator("#root")).to_contain_text(following_success_msg,timeout=6000)
        expect(page.locator(".brandFollow-text")).to_contain_text("Following")
        attach_element_screenshot(following_success_lbl, "BrandFollow Message")

    with allure.step("Validating Following button on PDP"):
        following_btn = page.locator("a").filter(has_text="Following")
        attach_element_screenshot(following_btn, "Following Button")
        following_btn.click()
        expect(page.locator(".brandFollow-text")).to_contain_text("Follow")
        expect(follow_button).to_be_visible()

    with allure.step("User logged out from PDP page"):
        user_icon = page.locator("#headerTop").get_by_role("button", name="header-account-icon").get_by_role("button")
        user_icon.click()
        logout_button = page.get_by_role("button", name="logoutIcon Logout")
        logout_button.click()
        user_logout_lbl =page.locator("#root")
        expect(page.locator("#root")).to_contain_text("You have been logged out")
        attach_element_screenshot(user_logout_lbl, "Loggedout message")

    with allure.step("Clicking on Women Category"):
        women_button = page.get_by_role("button", name="Women", exact=True)
        women_button.click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")
        attach_element_screenshot(women_button, "Women Button")


@allure.title("Verify tabby widget and Popup on PDP")
@allure.feature("PDP UI component")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("Sanity")
@pytest.mark.skip
def test_validate_tabby_widget_and_popup(page) -> None:
    product_name = 'BKK15495_bright-green'
    with allure.step('Reloading 6s Home Page'):
        page.reload(timeout=40000, wait_until="load")
        allure.attach(page.screenshot(full_page=True), name="Page Reloaded", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Entering product's name : {product_name} into search box"):
        search_box = page.locator("#search-field")
        search_box.press_sequentially(product_name, delay=100)
        page.wait_for_timeout(3000)
        attach_element_screenshot(search_box, "Search Box")

    with allure.step("clicking on Listed product into search popup"):
        product_image = page.locator('li[class*="productContentLayoutLink"] img')
        attach_element_screenshot(product_image, "Listed Product")
        product_image.click()
        page.wait_for_timeout(6000)


@allure.title("Verify tamara Button and Popup on PDP")
@allure.feature("PDP UI component")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("Sanity")
@pytest.mark.skip
def test_validate_tamara_widget_and_popup(page) -> None:
    product_name = "BKK15495_bright-green"
    with allure.step('Reloading 6s Home Page'):
        page.reload(timeout=40000, wait_until="load")
        allure.attach(page.screenshot(full_page=True), name="Page Reloaded", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Entering product's name : {product_name} into search box"):
        search_box = page.locator("#search-field")
        search_box.press_sequentially(product_name, delay=100)
        page.wait_for_timeout(3000)
        attach_element_screenshot(search_box, "Search Box")

    with allure.step("clicking on Listed product into search popup"):
        product_image = page.locator('li[class*="productContentLayoutLink"] img')
        attach_element_screenshot(product_image, "Listed Product")
        product_image.click()
        page.wait_for_timeout(6000)


@allure.title("Verify notifyme button on PDP")
@allure.feature("PDP UI component")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("Sanity")
#@pytest.mark.skip
def test_validate_notify_me_button(page) -> None:
    product_name = "BKK15495_bright-green"

    with allure.step('Re-loading 6s Home Page'):
        page.reload(timeout=40000, wait_until="load")
        allure.attach(page.screenshot(full_page=True), name="Page Reloaded", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Entering product's name : {product_name} into search box"):
        search_box = page.locator("#search-field")
        search_box.press_sequentially(product_name, delay=100)
        page.wait_for_timeout(3000)
        attach_element_screenshot(search_box, "Search Box")

    with allure.step("clicking on Listed product into search popup"):
        product_image = page.locator('li[class*="productContentLayoutLink"] img')
        attach_element_screenshot(product_image, "Listed Product")
        product_image.click()
        page.wait_for_timeout(6000)

    with allure.step("Validating Notify Me button"):
        notify_me_button = page.locator("button:has-text('Notify Me')")
        expect(page.locator("button:has-text('Notify Me')")).to_be_visible()
        notify_me_button.click()
        email_textbox = page.locator(".PDPAddToCart-EmailSendContainer").get_by_placeholder("Email*")
        expect(page.locator(".PDPAddToCart-EmailSendContainer").get_by_placeholder("Email*")).to_be_visible()
        attach_element_screenshot(notify_me_button,"NotifyMe Button")
        attach_element_screenshot(email_textbox, "Email TextBox")

    with allure.step("Clicking on Women Category"):
        women_button = page.get_by_role("button", name="Women", exact=True)
        women_button.click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")
        attach_element_screenshot(women_button, "Women Button")