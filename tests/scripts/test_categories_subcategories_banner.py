import allure
import  pytest
from playwright.sync_api import  expect


@allure.feature("Validate all L0 Categories")
@allure.severity(allure.severity_level.MINOR)
@pytest.mark.order(1)
#@pytest.mark.skip
def test_all_menu_l0_category(page) -> None:
    with allure.step("Reloading 6s Page"):
        page.reload(timeout=40000)
    with allure.step("Clicking on Women Category"):
        page.get_by_role("button", name="Women", exact=True).click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")
    with allure.step("Clicking on Men Category"):
        page.get_by_role("button", name="Men", exact=True).click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/men.html")
    with allure.step("Clicking on Kids Category"):
        page.get_by_role("button", name="Kids").click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/kids.html")
    with allure.step("Clicking on Premium Category"):
        page.get_by_role("button", name="Premium").click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/home.html")
    with allure.step("Clicking on Women Category"):
        page.get_by_role("button", name="Women", exact=True).click()
        expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")


@pytest.mark.order(2)
@pytest.mark.skip
def test_all_categories_top_banner(page)->None:
    #page.reload(timeout=40000, wait_until="load")
    page.get_by_role("button", name="Women", exact=True).click()
    banner_women =page.locator("div[id*='tns']").first
    banner_women.scroll_into_view_if_needed()
    banner_women.click()
    expect(page).not_to_have_url("https://en-ae.6thstreet.com/women.html")
    expect(page.locator("#Products-Lists")).to_be_visible(timeout=30000)
    expect(page.get_by_role("button", name="Sort by")).to_be_visible()
    page.go_back()
    expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")
    expect(page.get_by_role("button", name="Sort by")).not_to_be_visible()
    page.get_by_role("button", name="Men", exact=True).click()
    expect(page).to_have_url("https://en-ae.6thstreet.com/men.html")
    banner_men = page.locator("div[class*='tns-outer'] div[class='tns-inner'] div").first
    banner_men.scroll_into_view_if_needed()
    banner_men.click()
    expect(page.locator("#Products-Lists")).to_be_visible(timeout=30000)
    expect(page.get_by_role("button", name="Sort by")).to_be_visible()
    page.go_back()
    expect(page).to_have_url("https://en-ae.6thstreet.com/men.html")
    expect(page.get_by_role("button", name="Sort by")).not_to_be_visible()
    page.get_by_role("button", name="Kids").click()
    page.wait_for_timeout(2000)
    expect(page).to_have_url("https://en-ae.6thstreet.com/kids.html")

    banner_kids = page.locator("div[id*='tns']").first
    banner_kids.first.scroll_into_view_if_needed()
    banner_kids.first.click()
    expect(page.locator("#Products-Lists")).to_be_visible(timeout=30000)
    expect(page.get_by_role("button", name="Sort by")).to_be_visible()
    page.go_back()
    expect(page.get_by_role("button", name="Sort by")).not_to_be_visible()
    expect(page).to_have_url("https://en-ae.6thstreet.com/kids.html")
    page.get_by_role("button", name="Premium").click()
    expect(page).to_have_url("https://en-ae.6thstreet.com/home.html")
    page.wait_for_timeout(3000)
    banner_home = page.locator("div[class='DynamicContentGrid'] a[data-banner-type='grid']").first
    banner_home.first.scroll_into_view_if_needed()
    banner_home.first.click()
    expect(page.locator("#Products-Lists")).to_be_visible(timeout=30000)
    expect(page.get_by_role("button", name="Sort by")).to_be_visible()
    page.go_back()
    expect(page.get_by_role("button", name="Sort by")).not_to_be_visible()
    expect(page).to_have_url("https://en-ae.6thstreet.com/home.html")

@allure.feature("Validating Women - subcategory - L1 and L2")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.order(3)
@pytest.mark.skip
def test_women_subcategory_menu(page)->None:
    #page.reload(timeout=40000, wait_until="load")
    with allure.step("Clicking on 6s Logo"):
        page.get_by_role("link", name="6thstreet_logo").click()
    with allure.step("Clicking on Women Category"):
        page.get_by_role("button", name="Women", exact=True).click()
    with allure.step("Validating Women URL"):
        expect(page).to_have_url("https://en-ae.6thstreet.com/women.html")
        page.wait_for_timeout(3000)
    with allure.step("Validating Menu Bar of Women Category"):
        expect(page.locator(".Menu-Container")).to_be_visible()
        menu = page.locator(".Menu-Container div[class*='women-menu']")
    with allure.step("Mouse HOvering on  Women-Clothing Category"):
        menu.locator(".MenuCategory div:has-text('Clothing')").hover()
        page.wait_for_timeout(2000)
    with allure.step("Validating SHOP BY CATEGORY & BRAND Heading"):
        expect(page.get_by_text("SHOP BY CATEGORY")).to_be_visible()
        expect(page.get_by_text("SHOP BY BRAND")).to_be_visible()
        expect(page.locator("#headerTop")).to_contain_text("SHOP BY BRAND")
        page.get_by_role("link", name="DRESSES", exact=True).hover()
    with allure.step("Clicking on Women - Dresses subCategory"):
        page.get_by_role("link", name="DRESSES", exact=True).click()
        page.wait_for_timeout(4000)
    with allure.step("Validating PLP of Women Dresses and sort by button"):
        expect(page.locator("#Products-Lists")).to_be_visible(timeout=30000)
        expect(page.get_by_role("button", name="Sort by")).to_be_visible()
        page.go_back()


@pytest.mark.order(4)
@pytest.mark.skip
def test_men_subcategory_menu(page)->None:

    #page.reload(timeout=40000, wait_until="load")
    page.get_by_role("link", name="6thstreet_logo").click()
    page.get_by_role("button", name="Men", exact=True).click()
    expect(page).to_have_url("https://en-ae.6thstreet.com/men.html")
    page.wait_for_timeout(3000)
    expect(page.locator(".Menu-Container")).to_be_visible()
    menu = page.locator(".Menu-Container div[class*='men-menu']")
    menu.locator(".MenuCategory div:has-text('Accessories')").hover()
    page.wait_for_timeout(2000)

    expect(page.get_by_text("SHOP BY CATEGORY")).to_be_visible()
    expect(page.get_by_text("SHOP BY BRAND")).to_be_visible()
    expect(page.locator("#headerTop")).to_contain_text("SHOP BY BRAND")
    page.get_by_role("link", name="SUNGLASSES", exact=True).hover()
    page.get_by_role("link", name="SUNGLASSES", exact=True).click()
    page.wait_for_timeout(4000)
    expect(page.locator("#Products-Lists")).to_be_visible(timeout=30000)
    expect(page.get_by_role("button", name="Sort by")).to_be_visible()
    page.go_back()


@pytest.mark.order(5)
@pytest.mark.skip
def test_kids_subcategory_menu(page)->None:

   # page.reload(timeout=40000, wait_until="load")
    page.get_by_role("link", name="6thstreet_logo").click()
    page.get_by_role("button", name="Kids").click()
    page.wait_for_timeout(3000)
    expect(page.locator(".Menu-Container")).to_be_visible()
    menu = page.locator(".Menu-Container div[class*='kids-menu']")
    menu.locator(".MenuCategory div:has-text('Bags')").hover()
    page.wait_for_timeout(2000)
    expect(page.get_by_text("SHOP BY CATEGORY")).to_be_visible()
    expect(page.get_by_text("Shop By Product")).to_be_visible()
    expect(page.get_by_text("SHOP BY BRAND")).to_be_visible()

    expect(page.locator("#headerTop")).to_contain_text("SHOP BY BRAND")

    page.get_by_role("link", name="School Bags", exact=True).hover()
    page.get_by_role("link", name="School Bags", exact=True).click()
    page.wait_for_timeout(4000)
    page.go_back()