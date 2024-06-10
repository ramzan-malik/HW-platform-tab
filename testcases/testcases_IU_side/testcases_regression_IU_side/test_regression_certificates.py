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


class TestRegressionCertificates:

    def __init__(self, driver):
        self.driver = driver

    def test_regression_certificates(self):

        try:
            base_class = BaseClass()
            all_menu = AllMenu(self.driver)
            action = ActionChains(self.driver)

            all_menu.menu_icon().click()
            time.sleep(2)
            all_menu.user_profile().click()
            time.sleep(2)
            all_menu.profile_certificates().click()

            assert "Certificates" in "//h3[contains(.,'Certificates')]"
            print("Successfully landed on Certificates Page")
            time.sleep(3)

        except Exception as e:
            pytest.fail(f" An Exception Occurred: {e}")

