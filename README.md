# OrangeHRM-Selenium-Python-Pytest-Framework
OrangeHRM Selenium Automation Framework
Project Overview
OrangeHRM Selenium Automation Framework is an end-to-end test automation project developed using Python, Selenium WebDriver, and Pytest. The framework follows the Page Object Model (POM) design pattern to ensure maintainability, scalability, and reusability of test scripts.

The framework automates major functionalities of the OrangeHRM application including:

Login
Logout
Add Employee
Edit Employee
Search Employee
View Timesheets
This project is designed to demonstrate industry-standard automation framework practices used in real-time QA projects.

Tech Stack
Python
Selenium WebDriver
Pytest
Page Object Model (POM)
Pytest HTML Reports
OpenPyXL
ConfigParser
Project Structure
OrangeHRM_Selenium_Framework
│
├── locators
│   ├── login_locators.py
│   ├── add_employee_locators.py
│   ├── edit_employee_locators.py
│   ├── search_employee_locators.py
│   └── timesheet_locators.py
│
├── pages
│   ├── login_page.py
│   ├── logout_page.py
│   ├── add_employee_page.py
│   ├── edit_employee_page.py
│   ├── search_employee_page.py
│   └── view_timesheet_page.py
│
├── tests
│   ├── test_login.py
│   ├── test_logout.py
│   ├── test_add_employee.py
│   ├── test_edit_employee.py
│   ├── test_search_employee.py
│   └── test_view_timesheets.py
│
├── test_data
│   └── testdata.xlsx
│
├── utilities
│   ├── excel_utils.py
│   ├── logger.py
│   ├── screenshot.py
│   └── read_properties.py
│
├── reports
│
├── screenshots
│
├── config.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
