from selenium.webdriver import ActionChains

from PageObjects.IUSide.Login import Login
from Utilities.BaseClass import BaseClass
import pytest


class TestLogin(BaseClass):

    # def __init__(self):
    #     self.driver = driver

    def test_login(self, get_mylogindata):

        try:
            BaseClass.login_to_page(self, get_mylogindata)
            global login
            login = Login(self.driver)
            action = ActionChains(self.driver)
            my_title = self.driver.title
            assert "Dashboard" in my_title

        except Exception as e:
            pytest.fail(f" An Exception Occurred: {e}")



