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
Features
Login Module
Valid Login
Invalid Login
Empty Credentials Validation
Employee Management
Add Employee
Edit Employee
Search Employee
Timesheet Management
View Employee Timesheets
Search Timesheets
Logout Module
User Logout Validation
Session Termination Verification
Reporting
Pytest HTML Report Generation
Screenshot Capture on Failure
Prerequisites
Install the following:

Python 3.10+
Google Chrome
ChromeDriver
VS Code (Recommended)
Verify installation:

python --version
pip --version
Installation
Clone Repository
git clone <repository_url>
Move into Project Directory
cd OrangeHRM_Selenium_Framework
Install Dependencies
pip install -r requirements.txt
Configuration
Update config.py

URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

USERNAME = "Admin"

PASSWORD = "admin123"
Running Tests
Run All Tests
pytest
Run Specific Test
pytest tests/test_login.py
Run with Verbose Mode
pytest -v
Generate HTML Report
pytest --html=reports/report.html --self-contained-html
After execution:

reports/
└── report.html
Open report.html in a browser to view execution results.

Screenshot Capture
Screenshots are automatically captured whenever a test case fails.

Saved Location:

screenshots/
Example:

screenshots/login_failure.png
Design Pattern Used
Page Object Model (POM)
Benefits:

Reusable code
Easy maintenance
Better readability
Reduced duplication
Scalable automation framework
Test Scenarios Covered
Module	Status
Login	Automated
Logout	Automated
Add Employee	Automated
Edit Employee	Automated
Search Employee	Automated
View Timesheets	Automated
Author
QA Automation Engineer

Skills Used
Python
Selenium WebDriver
Pytest
OOP Concepts
Page Object Model
Future Enhancements
Allure Reporting
Cross Browser Testing
Parallel Execution using Pytest-xdist
Conclusion
This framework demonstrates a professional Selenium Automation Framework for OrangeHRM using Python and Pytest. It follows industry best practices including Page Object Model, reusable utilities, configuration management, reporting, screenshot capture, and scalable project structure.