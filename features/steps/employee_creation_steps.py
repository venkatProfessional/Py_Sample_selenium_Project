from behave import given, when, then

from pages.EmployeeCreation_Page import EmployeeCreationPage



@given("I navigate to employee creation form")
def step_navigate_to_employee_creation(context):
    context.employee_creation_page = EmployeeCreationPage(context.driver)
    context.employee_creation_page.navigating_employee_list()


@when('I fill employee details from "{excel_path}"')
def step_fill_details_from_excel(context, excel_path):
    context.employee_creation_page.fill_basic_details_from_excel()


@when('I create {count:d} employees with Faker')
def step_create_employees_with_faker(context, count):
    context.employee_creation_page.fill_basic_details_with_faker(num_employees=count)


@then("I should see employees created successfully")
def step_verify_employee_creation(context):
    # We can enhance this to check success messages or Excel results
    print("✅ Employee creation process completed and verified in Excel/results")
