from selenium.webdriver.common.by import By



class SignUp:


    def __init__(self, driver):
        self.driver = driver

    firstname = (By.XPATH, "(//input[@type='text'])[1]")
    lastame = (By.XPATH, "(//input[@type='text'])[2]")
    emailaddress = (By.XPATH, "//input[@type='email']")
    dateofbirth = (By.XPATH, "//input[@type='date']")
    enterpassword =  (By.XPATH, "(//input[@type='password'])[1]")
    confirmpassword =  (By.XPATH, "(//input[@type='password'])[2]")
    communicationcheckbox = (By.XPATH, "(//div[contains(@class,'custom-checkbox')])[1]")
    policycheckbox = (By.XPATH, "(//div[contains(@class,'custom-checkbox')])[2]")
    signupbtn = (By.XPATH, "//button[@type='submit']")


    def first_name(self):
        return self.driver.find_element(*SignUp.firstname)

    def last_name(self):
        return self.driver.find_element(*SignUp.lastame)

    def email_address(self):
        return self.driver.find_element(*SignUp.emailaddress)

    def date_of_birth(self):
        return self.driver.find_element(*SignUp.dateofbirth)

    def enter_password(self):
        return self.driver.find_element(*SignUp.enterpassword)

    def confirm_password(self):
        return self.driver.find_element(*SignUp.confirmpassword)


    def communication_checkbox(self):
        return self.driver.find_element(*SignUp.communicationcheckbox)


    def policy_checkbox(self):
        return self.driver.find_element(*SignUp.policycheckbox)

    def signup_btn(self):
        return self.driver.find_element(*SignUp.signupbtn)