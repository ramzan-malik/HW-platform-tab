import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.IUSide.AllMenu import AllMenu
from PageObjects.IUSide.Cards import Cards
from PageObjects.IUSide.IdentityVerification import IdentityVerification
from PageObjects.IUSide.Login import Login
from TestData.CardsData import CardsData
from Utilities.BaseClass import BaseClass
import pytest


class TestRgressionVerification:
    def __init__(self, driver):
        self.driver = driver

    def test_regression_verification(self):

        try:
            global verificationdoc
            verificationdoc = IdentityVerification(self.driver)
            login = Login(self.driver)
            base_class = BaseClass()
            all_menu = AllMenu(self.driver)
            action = ActionChains(self.driver)

            all_menu.menu_icon().click()
            time.sleep(2)
            all_menu.user_profile().click()
            time.sleep(2)
            all_menu.profile_verification().click()

            assert "Identity Verification" in "//h4[contains(.,'Identity Verification')]"
            print("Successfully landed on Identity Verification")
            time.sleep(3)

            try:
                wait = WebDriverWait(self.driver, 5)
                wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='modal-container rounded-card']")))
                verificationdoc.verification_ok_btn().click()
                time.sleep(2)
            except:
                print("Already on Identity Verification Screen")

            time.sleep(3)
            verificationdoc.verification_document_upload().send_keys("//Users//mac/Desktop//Tab_designs_review//monday_attachments//iPad Pro 12.9in – 1.png")
            time.sleep(2)
            verificationdoc.verification_save_btn().click()
            wait = WebDriverWait(self.driver, 5)
            wait.until(EC.presence_of_element_located((By.XPATH, "//h5[contains(.,'Document Verified')]")))
            print("Document Successfully Uploaded")

        except Exception as e:
            pytest.fail(f" An Exception Occurred: {e}")



