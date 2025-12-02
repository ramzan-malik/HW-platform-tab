import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from PageObjects.IUSide.SignUp import SignUp
from Utilities.BaseClass import BaseClass
import pytest
import re
from TestData.TestSignUpData import TestSignUpData
from testcases.testcases_IU_side.testcases_regression_IU_side.test__regression_purchases import TestRegressionPurchases
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_cards import TestRegressionCards
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_certificates import TestRegressionCertificates
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_change_password import \
    TestRegressionChangePassword
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_courses import TestRegressionCourses
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_events import TestRegressionEvents
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_identity_verification import TestRgressionVerification
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_login import TestRegressionLogin
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_profile import TestRegressionUserProfile
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regression_support import TestRegressionSupport
from testcases.testcases_IU_side.testcases_regression_IU_side.test_regresssion_books import TestRegressionBooks


class TestRegressionSignUp(BaseClass):

    def test_signup_process(self):

        for idx, obj in enumerate(TestSignUpData.SignUp_data_sets[:1]):

            try:
                self.driver.refresh()
                global sign_up

                sign_up = SignUp(self.driver)
                global action
                action = ActionChains(self.driver)
                wait = WebDriverWait(self.driver, 5)

                firstname = obj['first_name']
                sign_up.first_name().send_keys(firstname)
                lastname = obj['last_name']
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
                time.sleep(2)
                self.driver.switch_to.default_content()
                time.sleep(1)
                action.move_to_element(sign_up.signup_btn()).click().perform()
                time.sleep(1)

            except Exception as e:
                pytest.fail(f" An Exception Occurred: {e}")

            finally:

                if self.driver.find_elements(By.CLASS_NAME,"text-red"):
                    print("Invalid Data Set")
                else:
                    print("Testcase Passed with Valid Data Set")
                time.sleep(2)

    def test_signup_authentication(self):
        self.driver.execute_script("window.open('');")
        window_tab = self.driver.window_handles
        self.driver.switch_to.window(window_tab[1])
        time.sleep(1)
        self.driver.get("https://outlook.office.com/mail/qa_automation@hijazworld.com/")
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//input[@type='email']").send_keys("ramzan.malik@itroadway.com")
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@type='submit']").click()
        wait = WebDriverWait(self.driver, 5)
        outlook_password = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='passwd']")))
        outlook_password.send_keys("QAautomation@12345")
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//input[@type='submit']").click()
        time.sleep(1)
        wait = WebDriverWait(self.driver, 25)
        wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='display-sign-container']")))
        time.sleep(2)
        wait = WebDriverWait(self.driver, 25)
        wait.until(EC.invisibility_of_element_located((By.XPATH, "//div[@class='display-sign-container']")))
        time.sleep(5)
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='checkbox']"))).click()
        time.sleep(2)
        wait.until(EC.presence_of_element_located((By.ID, "idBtn_Back"))).click()
        time.sleep(3)
        wait = WebDriverWait(self.driver, 10)
        search_field = wait.until(EC.presence_of_element_located((By.ID, "searchBoxId-Mail")))
        time.sleep(2)
        search_field.click()
        time.sleep(2)
        searchbox = self.driver.find_element(By.ID, "topSearchInput")
        searchbox.send_keys("Verification Email")
        time.sleep(2)
        searchbox.send_keys(Keys.ENTER)
        time.sleep(8)
        wait = WebDriverWait(self.driver, 5)
        selectemail = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//div[contains(@role, 'option') and contains(@aria-label,'HijazWorld Verification Email')]")))
        time.sleep(3)
        selectemail.click()
        # action.move_to_element(self.driver.find_element(By.XPATH, "(//div//span[contains(., 'Verification Email')])[1]")).click().perform()
        time.sleep(7)
        element = self.driver.find_element(By.XPATH, "//div[contains(@id,'UniqueMessageBody')]")
        time.sleep(3)

        text_content = element.text
        print(text_content)

        verification_links = re.findall(r'https://platform\.hijazworlddev\.com/\?verification_token=([^\s]+)',
                                        text_content)
        usernames = re.findall(r'Please note your login-id \(username\)\s+([^\s]+)', text_content)

        # Assuming there is at least one verification link and username
        token = verification_links[0]
        BaseClass.final_username = usernames[0]

        # Print the verification link and system-generated username
        BaseClass.verification_link = f'https://platform.hijazworlddev.com/?verification_token={token}'
        print("Verification Link:", BaseClass.verification_link)
        print("System-generated Username:", BaseClass.final_username)

        # return BaseClass.verification_link, BaseClass.final_username

    def test_my_login(self):
        time.sleep(5)
        mylogin = TestRegressionLogin(self.driver)
        mylogin.test_regression_login(BaseClass.verification_link, BaseClass.final_username)
        # mylogin.test_user_profile_update()


    def test_my_profile(self):
        print("Adding Profile Data")
        myprofile = TestRegressionUserProfile(self.driver)
        myprofile.test_regression_user_profile()


    def test_my_cards(self):
        print("Testing Credit Cards Functionality")
        mycards = TestRegressionCards(self.driver)
        mycards.test_regression_cards()


    def test_my_identity_verification(self):
        print("Verifying Documents Uploading for verification")
        my_purchases = TestRgressionVerification(self.driver)
        my_purchases.test_regression_verification()


    def test_my_certificates(self):
        print("Verifying landing page of Certificates Screen")
        my_certificates = TestRegressionCertificates(self.driver)
        my_certificates.test_regression_certificates()


    def test_my_purchases(self):
        print("Verifying landing page of Purchases Screen")
        my_purchases = TestRegressionPurchases(self.driver)
        my_purchases.test_regression_purchases()


    def test_change_password(self):
        print("Verifying landing page of Change Password Screen")
        change_password = TestRegressionChangePassword(self.driver)
        change_password.test_regression_change_password()


    def test_my_courses(self):
        print("Verifying landing page of Courses Screen")
        mycourse = TestRegressionCourses(self.driver)
        mycourse.test_regression_courses()


    def test_my_books(self):
        print("Verifying landing page of Books Screen")
        mybooks = TestRegressionBooks(self.driver)
        mybooks.test_regression_books()


    def test_my_events(self):
        print("Verifying landing page of Events Screen")
        myevents = TestRegressionEvents(self.driver)
        myevents.test_regression_events()

    def test_my_support(self):
        print("Verifying the landing page of Support Screen")
        mysupport = TestRegressionSupport(self.driver)
        mysupport.test_regression_support()

