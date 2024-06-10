from selenium.webdriver.common.by import By



class AllMenu:


    def __init__(self, driver):
        self.driver = driver

    userprofile = (By.XPATH, "//a[@title='Profile']")
    cardsprofile = (By.XPATH, "//a[contains(.,'Cards')]")
    profilecertificates = (By.XPATH, "//a[contains(.,'Certificates')]")
    profilepurchases = (By.XPATH, "//a[contains(.,'Purchases')]")
    profileverification = (By.XPATH, "//a[contains(.,'Verification')]")
    profilechangepassword = (By.XPATH, "//a[contains(.,'Change Password')]")
    menuicon = (By.XPATH, "//span[@aria-label='Menu icon']")
    coursesmenu = (By.XPATH, "//a[@title='Courses']")
    booksmenu = (By.XPATH, "//a[contains(@title,'Books')]")
    eventsmenu = (By.XPATH, "//a[contains(@title,'Events')]")
    supportmenu = (By.XPATH, "//a[contains(@title,'Support')]")

    def cards_profile(self):
        return self.driver.find_element(*AllMenu.cardsprofile)

    def user_profile(self):
        return self.driver.find_element(*AllMenu.userprofile)

    def profile_certificates(self):
        return self.driver.find_element(*AllMenu.profilecertificates)

    def profile_purchases(self):
        return self.driver.find_element(*AllMenu.profilepurchases)

    def profile_verification(self):
        return self.driver.find_element(*AllMenu.profileverification)

    def profile_change_password(self):
        return self.driver.find_element(*AllMenu.profilechangepassword)

    def menu_icon(self):
        return self.driver.find_element(*AllMenu.menuicon)

    def courses_menu(self):
        return self.driver.find_element(*AllMenu.coursesmenu)

    def books_menu(self):
        return self.driver.find_element(*AllMenu.booksmenu)

    def events_menu(self):
        return self.driver.find_element(*AllMenu.eventsmenu)

    def support_menu(self):
        return self.driver.find_element(*AllMenu.supportmenu)

