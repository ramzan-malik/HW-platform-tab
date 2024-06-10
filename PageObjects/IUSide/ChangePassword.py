from selenium.webdriver.common.by import By



class ChangePassword:


    def __init__(self, driver):
        self.driver = driver


    currentpassword = (By.XPATH, "(//div[@class='d-flex flex-column mb-4']//input[@type='password'])[1]")
    newpassword = (By.XPATH, "(//div[@class='d-flex flex-column mb-4']//input[@type='password'])[2]")
    confirmnewpassword = (By.XPATH, "(//div[@class='d-flex flex-column mb-4']//input[@type='password'])[3]")
    changepasswordbtn = (By.XPATH, "//button[contains(.,'Change Password')]")
    confirmchangepasswordbtn = (By.XPATH, "//button[contains(., 'OK')]")




    def current_password(self):
        return self.driver.find_element(*ChangePassword.currentpassword)

    def new_password(self):
        return self.driver.find_element(*ChangePassword.newpassword)


    def confirm_new_password(self):
        return self.driver.find_element(*ChangePassword.confirmnewpassword)

    def change_password_btn(self):
        return self.driver.find_element(*ChangePassword.changepasswordbtn)

    def confirm_change_password_btn(self):
        return self.driver.find_element(*ChangePassword.confirmchangepasswordbtn)

