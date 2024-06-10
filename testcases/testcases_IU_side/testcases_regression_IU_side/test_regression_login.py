import time
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait

from PageObjects.IUSide.AllMenu import AllMenu
from PageObjects.IUSide.Login import Login
import pytest

from Utilities.BaseClass import BaseClass
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_profile import TestRegressionUserProfile


class TestRegressionLogin:

    def __init__(self, driver):
        self.driver = driver

    def test_regression_login(self,verification_link,final_username):

        try:
            base_class = BaseClass()
            login = Login(self.driver)
            global action
            action = ActionChains(self.driver)
            all_menu = AllMenu(self.driver)
            self.driver.execute_script("window.open('');")
            window_tab = self.driver.window_handles
            self.driver.switch_to.window(window_tab[2])
            time.sleep(2)
            self.driver.get(verification_link)
            login.user_name().send_keys(final_username)
            login.my_pasword().send_keys("Admin@12345")
            time.sleep(1)
            login.user_name().click()
            login.signin_btn().click()
            time.sleep(3)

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


    def test_user_profile_update(self):
        time.sleep(3)
        IUuserprofile = TestRegressionUserProfile(self.driver)
        IUuserprofile.test_regression_user_profile()



