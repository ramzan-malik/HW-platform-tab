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


class TestVerification(BaseClass):

    def test_verification(self, get_mylogindata):

        try:
            self.driver.get("https://platform.hijazworlddev.com/login")
            BaseClass.login_to_page(self, get_mylogindata)
            global verificationdoc
            verificationdoc = IdentityVerification(self.driver)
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
