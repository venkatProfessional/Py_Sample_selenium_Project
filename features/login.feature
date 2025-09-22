Feature: Login Functionality for Smiligence HR
  This feature verifies the login functionality of the Smiligence HR application.
  It covers valid login, invalid login (empty fields, wrong formats), and security checks.

  Scenario Outline: Verify login with different credentials
    Given I open the login page "<url>"
    When I login with "<username>" and "<password>"
    Then I should see "<expected_message>"

    Examples:
      | url                                  | username                      | password     | expected_message                         |
      | https://smiligencehr.itsfortesza.com | admin@gmail.com               | Welcome@l1  | dashboard                                |
      | https://smiligencehr.itsfortesza.com |                               |             | The email field is required.             |
      | https://smiligencehr.itsfortesza.com | test@example.com              |             | The password field is required.          |
      | https://smiligencehr.itsfortesza.com | testexample.com               | Password123!| The email must be a valid email address. |
      | https://smiligencehr.itsfortesza.com | test@                         | Password123!| The email must be a valid email address. |
      | https://smiligencehr.itsfortesza.com | @example.com                  | Password123!| The email must be a valid email address. |
      | https://smiligencehr.itsfortesza.com | test@@example.com             | Password123!| The email must be a valid email address. |
      | https://smiligencehr.itsfortesza.com | admin' OR 1=1 --              | wrongpass   | The email must be a valid email address. |
      | https://smiligencehr.itsfortesza.com | <script>alert('xss')</script> | pass123     | The email must be a valid email address. |
