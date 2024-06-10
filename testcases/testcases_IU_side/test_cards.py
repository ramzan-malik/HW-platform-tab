import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.IUSide.AllMenu import AllMenu
from PageObjects.IUSide.Cards import Cards
from PageObjects.IUSide.Login import Login
from TestData.CardsData import CardsData
from Utilities.BaseClass import BaseClass
import pytest


class TestCards(BaseClass):

    def test_cards(self, get_mylogindata):

        try:
            self.driver.get("https://platform.hijazworlddev.com/login")
            BaseClass.login_to_page(self, get_mylogindata)
            global cards
            cards = Cards(self.driver)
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

            finally:
                my_title = self.driver.title
                assert "Dashboard" in my_title
                time.sleep(1)


        except Exception as e:
            pytest.fail(f" An Exception Occurred: {e}")

        all_menu.menu_icon().click()
        time.sleep(2)
        all_menu.user_profile().click()
        time.sleep(3)
        all_menu.cards_profile().click()
        time.sleep(2)


        for idx, obj in enumerate(CardsData.Cards_data_sets):
            try:
                self.driver.execute_script("window.scrollTo(0, -document.body.scrollHeight);")
                time.sleep(2)
                wait = WebDriverWait(self.driver, 5)
                try:
                    wait.until(EC.element_to_be_clickable(cards.delete_btn())).click()
                    wait.until(EC.element_to_be_clickable(cards.delete_confirm_btn())).click()
                except:
                    print("Card is not yet present, Pls add one")
                    time.sleep(2)
                wait.until(EC.element_to_be_clickable(cards.add_card_btn())).click()
                time.sleep(2)
                self.driver.execute_script("window.scrollTo(0, 200);")
                time.sleep(2)
                print(f"Going to use this Data Set for Profile {obj}")

                wait.until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe")))
                mycard_number = self.driver.find_element(By.XPATH, "//input[@name='cardnumber']")
                cardnum = obj['card_number']
                mycard_number.send_keys(cardnum)
                self.driver.switch_to.default_content()

                wait.until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "(//iframe)[2]")))
                mycard_expiry = self.driver.find_element(By.XPATH, "//input[@name='exp-date']")
                cardexpiry = obj['expiry_date']
                mycard_expiry.send_keys(cardexpiry)
                self.driver.switch_to.default_content()

                name = obj['card_name']
                cards.card_holder_name().send_keys(name)

                wait.until(EC.frame_to_be_available_and_switch_to_it((By.XPATH, "(//iframe)[3]")))
                mycard_cvc = self.driver.find_element(By.XPATH, "//input[@name='cvc']")
                cardcvc = obj['cvc']
                mycard_cvc.send_keys(cardcvc)
                self.driver.switch_to.default_content()

                cards.card_save_btne().click()
                time.sleep(5)
                self.driver.refresh()
                time.sleep(3)

            except Exception as e:
                pytest.fail(f" An Exception Occurred: {e}")

            finally:

                if self.driver.find_elements(By.CLASS_NAME, "text-red"):
                    print("Invalid Data Set")
                else:
                    print("Testcase Passed, Above Data Set is used")
                time.sleep(2)



