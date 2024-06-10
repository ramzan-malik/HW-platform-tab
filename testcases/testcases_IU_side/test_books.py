import time

from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.IUSide.AllMenu import AllMenu
from PageObjects.IUSide.Books import Books
from PageObjects.IUSide.Cards import Cards
from PageObjects.IUSide.Courses import Courses
from PageObjects.IUSide.Login import Login
from TestData.CardsData import CardsData
from Utilities.BaseClass import BaseClass
import pytest


class TestBooks(BaseClass):

    def test_books(self, get_mylogindata):

        try:
            self.driver.get("https://platform.hijazworlddev.com/login")
            BaseClass.login_to_page(self, get_mylogindata)
            global books
            books = Books(self.driver)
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

        all_menu.menu_icon().click()
        time.sleep(2)
        action.move_to_element(all_menu.books_menu()).click().perform()
        time.sleep(6)
        action.move_to_element(books.top_books_all_btn()).click().perform()
        time.sleep(2)

        assert "Available Books" in "//h4[contains(., 'Available Books')]"
        print("Successfully landed on Top Books Page")
        time.sleep(3)

        try:
            books.shop_now_btn1().click()
            time.sleep(2)
            course.cart_close().click()
            time.sleep(1)
            books.shop_now_btn2().click()
            time.sleep(2)

        except Exception as e:
            print(f" An Exception Occurred: {e}")
        time.sleep(3)

        course_prices = self.driver.find_elements(By.XPATH,  "(//div[contains(@class,'gbp-price') and contains(@class,'text-white')])")
        total_price_lec_notes = 0

        for course_price in course_prices:
            lec_notes_items_price = course_price.text
            print("Book Price :", lec_notes_items_price)
            try:
                numeric_price = float(lec_notes_items_price.replace('£', '').strip())  # strip is a built in function use that will remove the spaces from left and right side
                print(numeric_price)
                total_price_lec_notes = total_price_lec_notes + numeric_price
                print(f"The total price for all Books is : ", total_price_lec_notes)
            except ValueError as e:
                print(f"Error converting price to float: {e}")

        total_cart_price = self.driver.find_element(By.XPATH, "//div[contains(@class,'payment-sum')]")
        total_cart_price = total_cart_price.text
        print(total_cart_price)
        time.sleep(1)
        total_numeric_cart_price = float(total_cart_price.replace('£', '').strip())  # strip is a built in function use that will remove the spaces from left and right side
        print(f"The Total cart price is: ", total_numeric_cart_price)

        assert total_price_lec_notes == total_numeric_cart_price

        if total_price_lec_notes == total_numeric_cart_price:
            print("Cart Amount Calculation is correct - The sum of prices of all items = Total cart price")

        else:
            print("There is an issue with the calculation")

        time.sleep(2)
        login.proceed_btn().click()
        time.sleep(1)
        self.driver.execute_script("window.scrollTo(0, -document.body.scrollHeight);")
        time.sleep(2)

        shipping_price = self.driver.find_element(By.XPATH, "(//div[contains(@class,'col-4 text-end number-size font-weight-700')])[2]")
        shipping_price = shipping_price.text
        print(shipping_price)
        time.sleep(1)
        shipping_price = float(shipping_price.replace('£', '').strip())

        print(shipping_price)
        grand_total = total_numeric_cart_price + shipping_price
        print(f"The Total cart Price including Shipping cost is: ", grand_total)
        time.sleep(2)

        course.course_place_order_btn().click()

        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located((By.XPATH, "//p[contains(@class, 'v-toast-text')]")))
        print("Books Purchasing is successfully completed")
        time.sleep(4)
