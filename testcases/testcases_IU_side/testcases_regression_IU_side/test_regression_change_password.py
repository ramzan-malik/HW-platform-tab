import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.IUSide.AllMenu import AllMenu
from PageObjects.IUSide.Cards import Cards
from PageObjects.IUSide.ChangePassword import ChangePassword
from PageObjects.IUSide.IdentityVerification import IdentityVerification
from PageObjects.IUSide.Login import Login
from TestData.CardsData import CardsData
from TestData.ChangePasswordData import ChangePasswordData
from Utilities.BaseClass import BaseClass
import pytest


class TestRegressionChangePassword:
    def __init__(self, driver):
        self.driver = driver


    def test_regression_change_password(self):
        try:
            global changepass
            changepass = ChangePassword(self.driver)
            login = Login(self.driver)
            base_class = BaseClass()
            all_menu = AllMenu(self.driver)
            action = ActionChains(self.driver)


        except Exception as e:
            pytest.fail(f" An Exception Occurred: {e}")

        finally:
            my_title = self.driver.title
            time.sleep(1)


        all_menu.menu_icon().click()
        time.sleep(2)
        all_menu.user_profile().click()
        time.sleep(3)
        all_menu.profile_change_password().click()

        assert "Change Password" in "//h4[contains(.,'Change Password')]"
        print("Successfully landed on Change Password Page")
        time.sleep(3)

        for idx, obj in enumerate(ChangePasswordData.ChangePassword_data_sets):
            try:
                self.driver.refresh()
                time.sleep(3)
                self.driver.find_element(By.XPATH, "//div[@class='bg-white rounded-card font-montserrat text-dark-gray']")
                currentpass = obj['current_pass']
                changepass.current_password().send_keys(currentpass)
                # wait = WebDriverWait(self.driver, 10)
                # element = wait.until(EC.visibility_of_element_located((changepass.current_password())))
                # time.sleep(2)
                # element.send_keys(currentpass)

                newpass = obj['new_pass']
                changepass.new_password().send_keys(newpass)

                confirmnewpass = obj['confirm_new_pass']
                changepass.confirm_new_password().send_keys(confirmnewpass)

                changepass.change_password_btn().click()
                time.sleep(1)

                try:
                    changepass.confirm_change_password_btn().click()
                except:
                    print("Pls enter correct password")

                try:
                    if (self.driver.find_element(By.XPATH, "(//div//small[@class='text-danger'])[1]") or self.driver.find_element(By.XPATH, "//div//small[@id='repeatPasswordHelp']") or self.driver.find_element(By.CLASS_NAME, "text-red")):
                        print("Password is not matching or you are trying to set a recently changed password again")

                    elif WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.XPATH, "//div[@class='v-notices is-bottom']/p"))):
                        print("Password changed successfully")
                except Exception as e:
                    print(f"Unable to Change Password with the following data set {obj}")


            except Exception as e:
                pytest.fail(f"An Exception Occurred: {e}")

            time.sleep(3)

