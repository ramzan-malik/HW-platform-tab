import time

from selenium.webdriver import ActionChains

from PageObjects.IUSide.AllMenu import AllMenu
from PageObjects.IUSide.Login import Login
from PageObjects.IUSide.UserProfile import UserProfile
from TestData.UserProfileData import UserProfileData
from Utilities.BaseClass import BaseClass
import pytest


class TestRegressionUserProfile:

    def __init__(self, driver):
        self.driver = driver

    def test_regression_user_profile(self):
        try:
            base_class = BaseClass()
            login = Login(self.driver)
            action = ActionChains(self.driver)
            all_menu = AllMenu(self.driver)
            my_user_profile = UserProfile(self.driver)

            my_title = self.driver.title
            assert "Dashboard" in my_title
            time.sleep(1)
            all_menu.menu_icon().click()
            time.sleep(2)
            all_menu.user_profile().click()
            time.sleep(2)

            for idx, obj in enumerate(UserProfileData.UserProfile_data_sets[:1]):
                try:
                    self.driver.execute_script("window.scrollTo(0, 200);")
                    time.sleep(2)
                    print(f"Going to use this Data Set for Profile {obj}")

                    user_profile_gender = obj['gender']
                    base_class.SelectbyText(my_user_profile.user_gender(), user_profile_gender)

                    user_profile_phone = obj['phone_number']
                    my_user_profile.user_phone().clear()
                    my_user_profile.user_phone().send_keys(user_profile_phone)


                    user_profile_occupation = obj['occupation']
                    base_class.SelectbyText(my_user_profile.user_occupation(), user_profile_occupation)

                    user_profile_address = obj['address']
                    my_user_profile.user_address().clear()
                    my_user_profile.user_address().send_keys(user_profile_address)

                    user_profile_city = obj['city']
                    my_user_profile.user_city().clear()
                    my_user_profile.user_city().send_keys(user_profile_city)

                    user_profile_country = obj['country']
                    my_user_profile.user_country().clear()
                    my_user_profile.user_country().send_keys(user_profile_country)

                    user_profile_postal_code = obj['postal_code']
                    my_user_profile.user_postal_code().clear()
                    my_user_profile.user_postal_code().send_keys(user_profile_postal_code)

                    my_user_profile.user_save_btn().click()

                    time.sleep(1)
                    self.driver.refresh()
                    time.sleep(3)

                except Exception as e:
                    print(f" An Exception Occurred: {e}")


        except Exception as e:
            pytest.fail(f" An Exception Occurred: {e}")



