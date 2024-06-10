from selenium.webdriver.common.by import By



class Support:


    def __init__(self, driver):
        self.driver = driver


    contactsupportbtn  = (By.XPATH, "//a[contains(@class, 'contact-support')]")
    createticketbtn = (By.XPATH, "//button[contains(@class, 'btn blue-btn rounded-card')]")
    selectticketsubject = (By.XPATH, "//select[@type='text']")
    uploadfile = (By.XPATH, "//input[@type='file']")
    createticketsubmitbtn = (By.XPATH, "//button[contains(., 'Create Ticket')]")


    def contact_support_btn(self):
        return self.driver.find_element(*Support.contactsupportbtn)

    def create_ticket_btn(self):
        return self.driver.find_element(*Support.createticketbtn)

    def select_ticket_subject(self):
        return self.driver.find_element(*Support.selectticketsubject)

    def create_ticket_submit_btn(self):
        return self.driver.find_element(*Support.createticketsubmitbtn)

    def upload_file(self):
        return self.driver.find_element(*Support.uploadfile)

