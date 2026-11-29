from pytest_bdd import scenario, given, when, then, parsers

# Link the feature file and scenario
@scenario('Login_feature', "Registered User of 6thstreet.com site should be able to signin")
def test_login_feature():
    pass


# Step definitions
@when("User clicks on login link")
def user_clicks_login_link():
    # Add Playwright step to click login
    pass


@when(parsers.parse("User enters {Email} and {Password} in login popup"))
def user_enters_email_and_password(Email, Password):
    # Use Playwright to fill email and password fields
    pass


@when("User clicks on signin button")
def user_clicks_signin_button():
    # Use Playwright to click sign-in
    pass


@then("Home page is displayed")
def home_page_is_displayed():
    # Use Playwright to validate the home page
    pass
