from selenium.webdriver.common.by import By



class Books:


    def __init__(self, driver):
        self.driver = driver


    topbooksallbtn  = (By.XPATH, "(//button[contains(., 'ALL')])[2]")
    shopnowbtn1 = (By.XPATH, "(//div[contains(@class, 'w-100')])[2]")
    shopnowbtn2 = (By.XPATH, "(//div[contains(@class, 'w-100')])[1]")


    def top_books_all_btn(self):
        return self.driver.find_element(*Books.topbooksallbtn)

    def shop_now_btn1(self):
        return self.driver.find_element(*Books.shopnowbtn1)

    def shop_now_btn2(self):
        return self.driver.find_element(*Books.shopnowbtn2)