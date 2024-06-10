from selenium.webdriver.common.by import By



class Login:


    def __init__(self, driver):
        self.driver = driver

    username = (By.XPATH, "(//input[@type='text'])[1]")
    mypassword = (By.XPATH, "(//input[@type='password'])[1]")
    signinbtn = (By.XPATH, "//button[normalize-space()='Sign In']")
    privacypolicybtn = (By.XPATH, "//button[contains(.,' Accept and continue ')]")
    notificationclosebtn = (By.XPATH, "//span[@aria-label='Close icon']")
    proceedbtn = (By.XPATH, "//button[contains(.,'Proceed')]")
    proceedbtn2 = (By.XPATH, "//button[contains(.,'PROCEED')]")

    selectcountry = (By.XPATH, "//select[@class='col form-field select-field cursor-pointer w-100']")
    selectsalaryscale = (By.XPATH, "//div[contains(text(),'£15,000 to £29,999 per year')]")
    salaryscaleacknowledgementcheckbox = (By.XPATH, "//div[@class='d-flex justify-content-center align-items-center cursor-pointer checkbox']")


    def user_name(self):
        return self.driver.find_element(*Login.username)

    def my_pasword(self):
        return self.driver.find_element(*Login.mypassword)

    def signin_btn(self):
        return self.driver.find_element(*Login.signinbtn)

    def privacy_policy_btn(self):
        return self.driver.find_element(*Login.privacypolicybtn)

    def notification_close_btn(self):
        return self.driver.find_element(*Login.notificationclosebtn)

    def proceed_btn(self):
        return self.driver.find_element(*Login.proceedbtn)

    def proceed_btn_2(self):
        return self.driver.find_element(*Login.proceedbtn2)

    def select_country(self):
        return self.driver.find_element(*Login.selectcountry)

    def select_salary_scale(self):
        return self.driver.find_element(*Login.selectsalaryscale)

    def salary_scale_acknowledgement_checkbox(self):
        return self.driver.find_element(*Login.salaryscaleacknowledgementcheckbox)