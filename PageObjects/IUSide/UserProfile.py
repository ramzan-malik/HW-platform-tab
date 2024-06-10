from selenium.webdriver.common.by import By



class UserProfile:


    def __init__(self, driver):
        self.driver = driver

    usergender = (By.XPATH, "//select[contains(.,'Select Gender')]")
    userphone = (By.XPATH, "(//input[@type='text'])[4]")
    useroccupation = (By.XPATH, "//select[contains(.,'Select Occupation')]")
    useraddress = (By.XPATH, "(//input[@type='text'])[6]")
    usercity = (By.XPATH, "(//input[@type='text'])[7]")
    usercountry = (By.XPATH, "(//input[@type='text'])[8]")
    usercpostalcode = (By.XPATH, "(//input[@type='text'])[9]")
    usersavebtn = (By.XPATH, "//button[normalize-space()='Save']")




    def user_gender(self):
        return self.driver.find_element(*UserProfile.usergender)

    def user_phone(self):
        return self.driver.find_element(*UserProfile.userphone)

    def user_occupation(self):
        return self.driver.find_element(*UserProfile.useroccupation)

    def user_address(self):
        return self.driver.find_element(*UserProfile.useraddress)

    def user_city(self):
        return self.driver.find_element(*UserProfile.usercity)

    def user_country(self):
        return self.driver.find_element(*UserProfile.usercountry)

    def user_postal_code(self):
        return self.driver.find_element(*UserProfile.usercpostalcode)

    def user_save_btn(self):
        return self.driver.find_element(*UserProfile.usersavebtn)