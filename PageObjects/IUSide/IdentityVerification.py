from selenium.webdriver.common.by import By



class IdentityVerification:


    def __init__(self, driver):
        self.driver = driver


    verificationdocumentupload = (By.XPATH, ".//input[@id='file-upload']")
    vrificationokbtn = (By.XPATH, "//button[contains(.,'OK')]")
    verificationsavebtn = (By.XPATH, "//button[contains(.,'Save')]")




    def verification_document_upload(self):
        return self.driver.find_element(*IdentityVerification.verificationdocumentupload)

    def verification_save_btn(self):
        return self.driver.find_element(*IdentityVerification.verificationsavebtn)


    def verification_ok_btn(self):
        return self.driver.find_element(*IdentityVerification.vrificationokbtn)

