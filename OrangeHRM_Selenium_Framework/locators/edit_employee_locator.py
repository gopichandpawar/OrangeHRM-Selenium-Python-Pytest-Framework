class EditEmployeeLocator:
    ADMIN = "//a[@href='/web/index.php/admin/viewAdminModule']"
    EDIT = "(//div[@class='oxd-table-cell-actions']//button)[2]"
    USER_ROLL = "(//div[@class='oxd-select-wrapper']//div)[1]"
    SELECT_USER_ROLL = "//div[@class='oxd-select-wrapper']//span[text()='ESS']"
    SAVE = "//button[@type='submit']"