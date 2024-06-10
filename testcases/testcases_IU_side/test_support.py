import time

from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.IUSide.AllMenu import AllMenu
from PageObjects.IUSide.Books import Books
from PageObjects.IUSide.Cards import Cards
from PageObjects.IUSide.Courses import Courses
from PageObjects.IUSide.Events import Events
from PageObjects.IUSide.Login import Login
from PageObjects.IUSide.Support import Support
from TestData.CardsData import CardsData
from Utilities.BaseClass import BaseClass
import pytest


class TestSupport(BaseClass):

    def test_support(self, get_mylogindata):

        try:
            self.driver.get("https://platform.hijazworlddev.com/login")
            BaseClass.login_to_page(self, get_mylogindata)
            global support
            support = Support(self.driver)
            global course
            course = Courses(self.driver)
            login = Login(self.driver)
            base_class = BaseClass()
            all_menu = AllMenu(self.driver)

            action = ActionChains(self.driver)

            try:
                action.move_to_element(login.proceed_btn()).click().perform()
                time.sleep(3)

            except Exception as e:
                print(f" An Exception Occurred: {e}")

            try:
                action.move_to_element(login.privacy_policy_btn()).click().perform()
                time.sleep(3)

            except Exception as e:
                print(f" An Exception Occurred: {e}")

            try:
                action.move_to_element(login.notification_close_btn()).click().perform()
                time.sleep(3)

            except Exception as e:
                print(f" An Exception Occurred: {e}")

            try:
                action.move_to_element(login.proceed_btn()).click().perform()
                time.sleep(3)

            except Exception as e:
                print(f" An Exception Occurred: {e}")

            try:
                base_class.SelectByValue(login.select_country(), "United Kingdom")
                time.sleep(1.5)
                login.select_salary_scale().click()
                login.salary_scale_acknowledgement_checkbox().click()
                time.sleep(2)
                login.proceed_btn_2().click()
                time.sleep(2)

            except Exception as e:
                print(f" An Exception Occurred: {e}")

        except Exception as e:
            pytest.fail(f" An Exception Occurred: {e}")

        time.sleep(2)
        all_menu.menu_icon().click()
        time.sleep(2)
        action.move_to_element(all_menu.support_menu()).click().perform()
        time.sleep(2)

        assert "Frequently Asked Questions" in self.driver.find_element(By.XPATH, "//h4[contains(.,'Frequently Asked Questions')]").text
        print("Successfully landed on FAQ Screen")
        time.sleep(3)

        try:
            faq_categories = self.driver.find_elements(By.XPATH, "//div[contains(@class, 'py-2 px-3')]")
            for faq_category in faq_categories:
                faq_category.click()
                time.sleep(2)
                faq_category.find_element(By.XPATH, "//span[contains(@class,'chevron-down-circle-icon')]").click()
                time.sleep(2)
                ticket_content = faq_category.find_element(By.XPATH, "//div[contains(@class,'pb-3 sub-category-list')]").text
                print(ticket_content)
                time.sleep(2)

            self.driver.execute_script("window.scrollTo(0, -document.body.scrollHeight);")
            time.sleep(2)
            support.contact_support_btn().click()
            time.sleep(2)
            support.create_ticket_btn().click()
            time.sleep(2)
            base_class.Selectbyindex(support.select_ticket_subject(), 6)
            wait = WebDriverWait(self.driver, 10)
            description_element = wait.until(EC.presence_of_element_located((By.XPATH, "//textarea[@id='textarea-scroll']")))
            time.sleep(2)
            description_element.send_keys("Test Description for FAQ")
            time.sleep(2)
            support.upload_file().send_keys("//Users//mac//Desktop//test123.png")
            time.sleep(1)
            support.create_ticket_submit_btn().click()
            time.sleep(5)

        except Exception as e:
            print(f"An Exception Occurred: {e}")
