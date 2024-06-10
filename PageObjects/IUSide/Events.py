from selenium.webdriver.common.by import By



class Events:


    def __init__(self, driver):
        self.driver = driver


    eventcards  = (By.XPATH, "(//div[contains(@class, 'calendar-item text-dark-gray')])")

    def event_cards(self):
        return self.driver.find_elements(*Events.eventcards)