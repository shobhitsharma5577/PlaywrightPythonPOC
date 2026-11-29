


def test_finding_element(page)->None:
    page.goto("https://rahulshettyacademy.com/client/")
    page.locator("#userEmail").fill("test@yopmail.com")
  #  page.get_by_placeholder("enter your passsword",exact=True).fill("Test@1234")
    page.locator("input").filter(has_text="Login").click()
    page.wait_for_timeout(3000)
    expected_error = page.locator("div.ng-star-inserted").nth(1).inner_text()
    print(expected_error)
    assert "*Password is required"== expected_error
def handling_slider(page)->None:
    pass