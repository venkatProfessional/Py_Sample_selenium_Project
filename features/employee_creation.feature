Feature: Employee Creation
  As an HR Admin
  I want to create employees using UI
  So that they are registered in the system

  @excel
  Scenario: Create multiple employees from Excel
    Given I navigate to employee creation form
    When I fill employee details from "data/Exceldatas/employee_creation.xlsx"
    Then I should see employees created successfully

  @faker
  Scenario: Create random employees using Faker
    Given I navigate to employee creation form
    When I create 2 employees with Faker
    Then I should see employees created successfully
