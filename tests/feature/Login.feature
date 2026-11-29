Feature: 6thstreet.com - SignIn
   As a User I want to test the login functionality with valid and invalid Scenarios

  @SignIn
  Scenario Outline: TS_SignIn_01 - Registered User of 6thstreet.com site should be able to signin
    When User clicks on login link
    And  User enters <Email> and <Password> in login popup
    And  User clicks on signin button
    Then Home page is displayed

    Examples:
      | Email                  | Password |
      | Testorder2@yopmail.com | Test@123 |
