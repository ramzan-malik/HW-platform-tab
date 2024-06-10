import random
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from PageObjects.IUSide.SignUp import SignUp
from Utilities.BaseClass import BaseClass
import pytest

from TestData.TestSignUpData import TestSignUpData
class TestProgram(BaseClass):

    def test_signup_process(self):

        for idx, obj in enumerate(TestSignUpData.SignUp_data_sets):

            try:
                self.driver.refresh()
                global sign_up
                sign_up = SignUp(self.driver)
                action = ActionChains(self.driver)
                wait = WebDriverWait(self.driver, 3)

                firstname = obj['first_name'] + str(random.randrange(1,99))
                sign_up.first_name().send_keys(firstname)
                lastname = obj['last_name'] +str(random.randrange(1, 99))
                sign_up.last_name().send_keys(lastname)
                emailadress = obj['email_address']
                sign_up.email_address().send_keys(emailadress)
                sign_up.date_of_birth().send_keys(obj['date_of_birth'])
                mypasswords = obj['enter_password']
                sign_up.enter_password().send_keys(mypasswords)
                sign_up.confirm_password().send_keys(mypasswords)
                time.sleep(1)
                print(f"Used this Data Set for verification {obj}")
                sign_up.communication_checkbox().click()
                sign_up.policy_checkbox().click()
                self.driver.switch_to.frame(0)
                time.sleep(2)
                action.move_to_element(self.driver.find_element(By.XPATH, "//div[@id='checkbox']")).click().perform()
                wait.until(EC.invisibility_of_element_located((By.XPATH,"//iframe")))
                time.sleep(1)
                self.driver.switch_to.default_content()
                action.move_to_element(sign_up.signup_btn()).click().perform()
                time.sleep(1)

            except Exception as e:
                pytest.fail(f" An Exception Occurred: {e}")


            finally:

                if self.driver.find_elements(By.CLASS_NAME,"text-red"):
                    print("Invalid Data Set")
                else:
                    print("Testcase Passed with Valid Data Set")
                time.sleep(1)
