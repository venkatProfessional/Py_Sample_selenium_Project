import json
import os
import time
import traceback
import uuid

import pandas as pd
from selenium.common import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from utils.excel_utils import read_excel, write_excel
from faker import Faker
import random
import uuid
import time
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common import ElementClickInterceptedException
from selenium.webdriver.support.ui import WebDriverWait

fake = Faker('en_IN')  # Indian locale for names, addresses, phones
class EmployeeCreationPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

        self.employee_maintenance_DD = (
            By.XPATH,
            "//div[@data-i18n='Employee Maintenance']"
        )

        self.employee_list = (
            By.XPATH,
            "//div[@data-i18n='Employee List']"
        )

        self.create_btn =(
            By.XPATH,
            "//a[normalize-space()='Create']"
        )

        self.employee_name=(By.XPATH,'//*[@id="username"]')
        self.gender_dropdown=(By.XPATH,"/html/body/div/div[1]/div[3]/div/div/div/div[2]/form/div/div[2]/select")
        self.role_dropdown=(By.XPATH,'//*[@id="role"]')
        self.officialmail = (By.XPATH,'//*[@id="email"  and @placeholder="john.doe@example.com"]')
        self.personalmail = (By.XPATH,"//input[@id='personal_email']")
        self.emp_type_dropdown = (By.XPATH,'//*[@id="emptype"]')
        self.emp_desig_dropdown = (By.XPATH,'//*[@id="designation"]')
        self.emp_exp_dropdown = (By.XPATH,'//*[@id="emp_experience"]')
        self.joining_date = (By.XPATH,"//input[@id='joining_date']")
        self.DOBdate = (By.XPATH,"//input[@id='date_of_birth']")
        self.phone_number = (By.XPATH,"//input[@id='phoneNumber']")
        self.password_input = (By.XPATH,"//input[@id='password']")
        self.aadhar = (By.XPATH,"//input[@id='aadhar']")
        self.bloodgroupselect = (By.XPATH,"//select[@id='blood_group']")
        self.address = (By.XPATH,"//textarea[@id='address']")
        self.submitbtn = (By.XPATH,"//span[normalize-space()='Submit']")
        self.pftypeselect = (By.XPATH,"//select[@id='salary_type']")
        self.basic_salary_input = (By.XPATH,"//input[@id='total']")

    #     salary info box
        self.salary_info_box = (By.XPATH,"//button[normalize-space()='Salary Information']")

    #     validate employee creation

    validate_created_successfully = (By.XPATH, "//div[@id='flashMessageMessage']")
    message = "New Employee Created"

    def navigating_employee_list(self):
        self.wait_and_click(self.employee_maintenance_DD)
        self.wait_and_click(self.employee_list)
        time.sleep(1)
        self.wait_and_click(self.create_btn)


    def fill_basic_details_from_excel(self):
        excel_path = r"data/Exceldatas/employee_creation.xlsx"  # Original file (read-only)
        output_path = r"data/Exceldatas/employee_creation_results.xlsx"  # New result file

        try:
            # Read employee data from Excel file using utility
            df = read_excel(excel_path)

            # Ensure Result column exists
            if 'Result' not in df.columns:
                df['Result'] = ''

            def select_option_with_fallback(select_element, visible_text):
                """Select by visible text if available else select option at index 1"""
                select_obj = Select(select_element)
                options = [opt.text.strip() for opt in select_obj.options]
                if visible_text in options:
                     select_obj.select_by_visible_text(visible_text)
                elif len(options) > 1:
                    select_obj.select_by_index(1)  # fallback: 2nd option
                else:
                    select_obj.select_by_index(0)

            # Convert date columns to datetime with explicit format
            df['Joining Date'] = pd.to_datetime(df['Joining Date'], format='%d-%m-%Y', errors='coerce')
            df['DOB'] = pd.to_datetime(df['DOB'], format='%d-%m-%Y', errors='coerce')

            wait = WebDriverWait(self.driver, 10)

            for index, employee_data in df.iterrows():
                print(f"\n🔁 Processing Employee Row {index + 1}: {employee_data.get('Name', 'Unnamed')}")
                try:
                    # Generate unique EmpID if not present or duplicate
                    if pd.isna(employee_data.get('EmpID')) or employee_data.get('EmpID') in df['EmpID'].iloc[
                        :index].values:
                        df.at[index, 'EmpID'] = f"EMP{uuid.uuid4().hex[:6].upper()}"

                    # Step 1: Typing employee name
                    self.slow_typing(self.employee_name, str(employee_data["Name"]))

                    # Step 2: Selecting gender
                    gender_dropdown_ele = wait.until(EC.element_to_be_clickable(self.gender_dropdown))
                    select_option_with_fallback(gender_dropdown_ele, str(employee_data["Gender"]))

                    # Step 3: Selecting role
                    role_dropdown_ele = wait.until(EC.element_to_be_clickable(self.role_dropdown))
                    select_option_with_fallback(role_dropdown_ele, str(employee_data["Role"]))

                    # Step 4: Selecting employee type
                    emp_type_dropdown_ele = wait.until(EC.element_to_be_clickable(self.emp_type_dropdown))
                    select_option_with_fallback(emp_type_dropdown_ele, str(employee_data["Type"]))

                    # Step 5: Selecting designation
                    emp_desig_dropdown_ele = wait.until(EC.element_to_be_clickable(self.emp_desig_dropdown))
                    select_option_with_fallback(emp_desig_dropdown_ele, str(employee_data["Designation"]))

                    # Step 6: Selecting experience
                    emp_exp_dropdown_ele = wait.until(EC.element_to_be_clickable(self.emp_exp_dropdown))
                    select_option_with_fallback(emp_exp_dropdown_ele, str(employee_data["Experience"]))

                    # Step 7: Official email
                    self.enter_text(self.officialmail, str(employee_data["Official Email"]))

                    # Step 8: Personal email
                    personal_email_field = wait.until(
                        EC.element_to_be_clickable((By.XPATH, "//input[@id='personal_email']")))
                    personal_email_field.clear()
                    self.enter_text(personal_email_field, str(employee_data["Personal Email"]))

                    # Step 9: Joining date
                    joining_date_field = wait.until(EC.element_to_be_clickable(self.joining_date))
                    joining_date_field.clear()
                    joining_date = employee_data["Joining Date"]
                    if pd.notna(joining_date):
                        formatted_joining_date = joining_date.strftime('%d-%m-%Y')
                        joining_date_field.send_keys(formatted_joining_date)

                    # Step 10: DOB
                    dob_field = wait.until(EC.element_to_be_clickable(self.DOBdate))
                    dob_field.clear()
                    dob = employee_data["DOB"]
                    if pd.notna(dob):
                        formatted_dob = dob.strftime('%d-%m-%Y')
                        dob_field.send_keys(formatted_dob)

                    # Step 11: Phone number
                    self.enter_text(self.find_element(self.phone_number), str(employee_data["Phone"]))

                    # Step 12: Password
                    self.enter_text(self.find_element(self.password_input), str(employee_data["Password"]))

                    # Step 13: Aadhar number
                    aadhar_field = wait.until(EC.element_to_be_clickable(self.aadhar))
                    aadhar_field.clear()
                    aadhar_field.send_keys(str(employee_data["Aadhar Number"]))

                    # Step 14: Blood group
                    bloodgroupselect_ele = wait.until(EC.element_to_be_clickable(self.bloodgroupselect))
                    select_option_with_fallback(bloodgroupselect_ele, str(employee_data["Blood Group"]))

                    # Step 15: Address
                    self.find_element(self.address).send_keys(str(employee_data["Address"]))

                    # Salary Info
                    salary_box_element = wait.until(EC.element_to_be_clickable(self.salary_info_box))
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", salary_box_element)
                    try:
                        salary_box_element.click()
                    except ElementClickInterceptedException:
                        self.driver.switch_to.frame(self.driver.find_element(By.TAG_NAME, "iframe"))
                        salary_box_element = wait.until(EC.element_to_be_clickable(self.salary_info_box))
                        self.driver.execute_script("arguments[0].scrollIntoView(true);", salary_box_element)
                        salary_box_element.click()
                        self.driver.switch_to.default_content()

                    # PF Type
                    selectpf_element = wait.until(EC.element_to_be_clickable(self.pftypeselect))
                    select_option_with_fallback(selectpf_element, employee_data.get("PF Type", "Yes"))

                    # Basic Salary
                    basic_salary_ele = wait.until(EC.element_to_be_clickable(self.basic_salary_input))
                    basic_salary_ele.clear()
                    self.enter_text(basic_salary_ele, str(employee_data.get("Basic Salary", "25000")))

                    # Submit - Ensure element is clickable with retry
                    submit_element = wait.until(EC.element_to_be_clickable(self.submitbtn))
                    max_attempts = 3
                    for attempt in range(max_attempts):
                        try:
                            submit_element.click()
                            break
                        except ElementClickInterceptedException as e:
                            if attempt < max_attempts - 1:
                                print(f"⚠️ Click intercepted. Attempt {attempt + 1}/{max_attempts}. Retrying...")
                                time.sleep(2)  # Wait before retry
                            else:
                                # Fallback to JavaScript click
                                self.driver.execute_script("arguments[0].click();", submit_element)
                                print(f"⚠️ Used JavaScript click due to interception.")
                                break

                    # Wait for page to stabilize (e.g., URL change or loading to complete)
                    wait.until(EC.url_contains("https://smiligencehr.itsfortesza.com/user"))
                    time.sleep(2)  # Additional buffer for stability

                    # ✅ Success / Fail check
                    if self.driver.current_url == "https://smiligencehr.itsfortesza.com/user":
                        self.wait_for_seconds(4)
                        df.at[index, 'Result'] = 'Employee created'
                        print(f"✅ Employee {employee_data['Name']} created successfully! (Employee created)")
                        self.wait_for_seconds(3)
                        self.wait_and_click(self.create_btn)
                    else:
                        df.at[index, 'Result'] = 'Employee creation issue may be a validation issue'
                        print(
                            f"⚠️ Employee {employee_data['Name']} creation failed (Employee creation issue may be a validation issue).")
                        self.scroll_to_element(self.employee_name)
                        self.wait_for_seconds()
                        self.take_screenshot("employee_cration-error")
                        print("going for next data")
                        self.driver.back()
                        print("validation issue")
                        self.wait_and_click(self.create_btn)

                except Exception as e:
                    df.at[index, 'Result'] = 'Employee creation issue may be a validation issue'
                    print(f"❌ Error processing row {index}: {str(e)}")
                    print(traceback.format_exc())  # Added for full stack trace

            # Save the updated DataFrame to a separate result file
            write_excel(df, output_path)

        except Exception as e:
            print(f"❌ An error occurred: {str(e)}")
            print(traceback.format_exc())  # Added for full stack trace

    def fill_basic_details_with_faker(self, num_employees=1):
        """
        Generate random employee data using Faker, fill the form, assert flash message,
        and save all data + results to Excel in a style similar to fill_project_form_by_faker.
        """
        wait = WebDriverWait(self.driver, 10)
        excel_dir = "data/Exceldatas"
        excel_path = os.path.join(excel_dir, "fakeremployeecreation.xlsx")
        os.makedirs(excel_dir, exist_ok=True)

        # Initialize or load Excel file
        if os.path.exists(excel_path):
            df_excel = pd.read_excel(excel_path)
        else:
            columns = [
                "Name", "Gender", "Role", "Type", "Designation", "Experience",
                "Official Email", "Personal Email", "Joining Date", "DOB",
                "Phone", "Password", "Aadhar Number", "Blood Group",
                "Address", "PF Type", "Basic Salary", "Expected Result", "Actual Result", "Test Status"
            ]
            df_excel = pd.DataFrame(columns=columns)

        def select_option_with_fallback(select_element, visible_text):
            select_obj = Select(select_element)
            options = [opt.text.strip() for opt in select_obj.options]
            if visible_text in options:
                select_obj.select_by_visible_text(visible_text)
            elif len(options) > 1:
                select_obj.select_by_index(1)
            else:
                select_obj.select_by_index(0)

        genders = ['Male', 'Female', 'Other']
        roles = ['Employee']
        emp_types = ['Permanent']
        designations = ['Software Engineer', 'Junior Admin Executive', 'Internship Trainee', 'Manager', "Tester"]
        experiences = ['Fresher', 'Experience']
        blood_groups = ['A+', 'A-', 'B+', 'B-', 'O+', 'O-', 'AB+', 'AB-']
        pf_types = ['No', 'No']

        for i in range(num_employees):
            print(f"\n🔁 Generating Employee {i + 1}")

            # Default result values
            expected_result = "Employee Created Successfully"
            actual_result = ""
            test_status = "Fail"

            try:
                # Generate random data
                name = fake.name()
                gender = random.choice(genders)
                role = random.choice(roles)
                emp_type = random.choice(emp_types)
                designation = random.choice(designations)
                experience = random.choice(experiences)
                official_email = fake.company_email()
                personal_email = fake.email()
                joining_date = fake.date_between(start_date='-3y', end_date='today').strftime('%d-%m-%Y')
                dob = fake.date_of_birth(minimum_age=22, maximum_age=60).strftime('%d-%m-%Y')
                phone = fake.numerify(text='9#########')
                password = "Welcome@l1"
                aadhar = ''.join([str(random.randint(0, 9)) for _ in range(12)])
                blood_group = random.choice(blood_groups)
                address = fake.address().replace('\n', ', ')
                pf_type = random.choice(pf_types)
                basic_salary = str(random.randint(20000, 80000))

                # Fill form fields
                self.slow_typing(self.employee_name, name)
                select_option_with_fallback(wait.until(EC.element_to_be_clickable(self.gender_dropdown)), gender)
                select_option_with_fallback(wait.until(EC.element_to_be_clickable(self.role_dropdown)), role)
                select_option_with_fallback(wait.until(EC.element_to_be_clickable(self.emp_type_dropdown)), emp_type)
                select_option_with_fallback(wait.until(EC.element_to_be_clickable(self.emp_desig_dropdown)),
                                            designation)
                select_option_with_fallback(wait.until(EC.element_to_be_clickable(self.emp_exp_dropdown)), experience)

                self.enter_text(wait.until(EC.element_to_be_clickable(self.officialmail)), official_email)
                personal_email_field = wait.until(EC.element_to_be_clickable(self.personalmail))
                personal_email_field.clear()
                personal_email_field.send_keys(personal_email)

                joining_field = wait.until(EC.element_to_be_clickable(self.joining_date))
                joining_field.clear()
                joining_field.send_keys(joining_date)
                self.enter_date_with_fallback(
                    locator=self.joining_date,
                    value=joining_date,
                    input_format="%d-%m-%Y",
                    send_format="%d-%m-%Y"
                )

                dob_field = wait.until(EC.element_to_be_clickable(self.DOBdate))
                dob_field.clear()
                dob_field.send_keys(dob)

                self.enter_text(wait.until(EC.element_to_be_clickable(self.phone_number)), phone)
                self.enter_text(wait.until(EC.element_to_be_clickable(self.password_input)), password)

                aadhar_field = wait.until(EC.element_to_be_clickable(self.aadhar))
                aadhar_field.clear()
                aadhar_field.send_keys(aadhar)

                select_option_with_fallback(wait.until(EC.element_to_be_clickable(self.bloodgroupselect)), blood_group)
                self.find_element(self.address).send_keys(address)

                # Salary info
                salary_box_element = wait.until(EC.element_to_be_clickable(self.salary_info_box))
                self.driver.execute_script("arguments[0].scrollIntoView(true);", salary_box_element)
                try:
                    salary_box_element.click()
                except ElementClickInterceptedException:
                    self.driver.switch_to.frame(self.driver.find_element(By.TAG_NAME, "iframe"))
                    salary_box_element = wait.until(EC.element_to_be_clickable(self.salary_info_box))
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", salary_box_element)
                    salary_box_element.click()
                    self.driver.switch_to.default_content()

                select_option_with_fallback(wait.until(EC.element_to_be_clickable(self.pftypeselect)),
                                            "PF not Applicable")

                basic_salary_ele = wait.until(EC.element_to_be_clickable(self.basic_salary_input))
                basic_salary_ele.clear()
                basic_salary_ele.send_keys(basic_salary)

                # Submit
                self.wait_and_click(self.submitbtn)

                # Assert flash message
                self.assert_flash_message(self.validate_created_successfully, self.message)
                actual_result = expected_result
                test_status = "Pass"
                print(f"✅ Employee {name} created successfully!")

                # Prepare for next entry
                self.wait_and_click(self.create_btn)
                time.sleep(1)

            except Exception as e:
                actual_result = str(e)
                test_status = "Fail"
                self.navigate_back()
                print("there might be any validation issue")
                print(f"❌ Error creating employee {i + 1}: {actual_result}")

            finally:
                # Save data and results to Excel
                df_excel = pd.concat([df_excel, pd.DataFrame([{
                    "Name": name,
                    "Gender": gender,
                    "Role": role,
                    "Type": emp_type,
                    "Designation": designation,
                    "Experience": experience,
                    "Official Email": official_email,
                    "Personal Email": personal_email,
                    "Joining Date": joining_date,
                    "DOB": dob,
                    "Phone": phone,
                    "Password": password,
                    "Aadhar Number": aadhar,
                    "Blood Group": blood_group,
                    "Address": address,
                    "PF Type": pf_type,
                    "Basic Salary": basic_salary,
                    "Expected Result": expected_result,
                    "Actual Result": actual_result,
                    "Test Status": test_status
                }])], ignore_index=True)

        # Save Excel file at the end
        df_excel.to_excel(excel_path, index=False)
        print(f"\n📊 All employee data saved to {excel_path}")














































