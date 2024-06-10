from selenium.webdriver.common.by import By



class Cards:


    def __init__(self, driver):
        self.driver = driver


    deletebtn = (By.XPATH, "//button[normalize-space()='Delete']")
    deleteconfirmbtn = (By.XPATH, "//button[@type='submit']")
    addcardbtn = (By.XPATH, "//button[contains(.,'Add Card')]")
    cardholdername = (By.XPATH, "//input[@id='card-holder-name']")
    cardsavebtn = (By.XPATH, "//button[.=' Save ']")


    def delete_btn(self):
        return self.driver.find_element(*Cards.deletebtn)


    def delete_confirm_btn(self):
        return self.driver.find_element(*Cards.deleteconfirmbtn)

    def add_card_btn(self):
        return self.driver.find_element(*Cards.addcardbtn)

    def card_number(self):
        return self.driver.find_element(*Cards.cardnumber)

    def card_holder_name(self):
        return self.driver.find_element(*Cards.cardholdername)

    def card_save_btne(self):
        return self.driver.find_element(*Cards.cardsavebtn)