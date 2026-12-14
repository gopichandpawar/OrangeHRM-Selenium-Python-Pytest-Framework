class SearchEmployeeLocator:
    PIM = "//a[@href='/web/index.php/pim/viewPimModule']"
    EMPLOYMENT_STATUS = "(//div[@class='oxd-select-wrapper']//div)[1]"
    PICK_UP_EMP_STATUS = "//div[@class='oxd-select-wrapper']//span[text()='Full-Time Contract']"
    SEARCH_EMPLOYEE = "//button[@type='submit']"
