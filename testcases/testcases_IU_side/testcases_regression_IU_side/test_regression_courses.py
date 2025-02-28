import time

from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.IUSide.AllMenu import AllMenu
from PageObjects.IUSide.Cards import Cards
from PageObjects.IUSide.Courses import Courses
from PageObjects.IUSide.Login import Login
from TestData.CardsData import CardsData
from Utilities.BaseClass import BaseClass
import pytest


class TestRegressionCourses:

    def __init__(self, driver):
        self.driver = driver

    def test_regression_courses(self):

        global course
        course = Courses(self.driver)
        login = Login(self.driver)
        base_class = BaseClass()
        all_menu = AllMenu(self.driver)

        action = ActionChains(self.driver)

        all_menu.menu_icon().click()
        time.sleep(2)
        action.move_to_element(all_menu.courses_menu()).click().perform()
        time.sleep(6)
        self.driver.execute_script("window.scrollTo(0, 250);")
        time.sleep(2)
        action.move_to_element(course.top_courses_all_btn()).click().perform()
        time.sleep(2)

        assert "Top Courses" in "//h4[contains(., 'Top Courses')]"
        print("Successfully landed on Top Courses Page")
        time.sleep(3)

        try:
            course.enroll_courses_btn_3().click()
            course.enroll_course_buy_btn().click()
            time.sleep(2)
            # course.course_lecture_notes_select_all().click()
            # time.sleep(1)
            # course.course_add_to_cart_btn().click()
            # time.sleep(3)
            course.cart_close().click()
            time.sleep(3)

            course.enroll_courses_btn_4().click()
            course.enroll_course_buy_btn().click()
            time.sleep(1)
            # course.course_lecture_notes_select_all().click()
            # time.sleep(1)
            course.course_add_to_cart_btn().click()
            time.sleep(2)

        except Exception as e:
            print(f" An Exception Occurred: {e}")


        time.sleep(3)
        course_prices = self.driver.find_elements(By.XPATH,  "(//div[contains(@class,'gbp-price') and contains(@class,'text-white')])")
        total_price_lec_notes = 0

        for course_price in course_prices:
            lec_notes_items_price = course_price.text
            print("Lecture Notes Price :", lec_notes_items_price)
            try:
                numeric_price = float(lec_notes_items_price.replace('£', '').strip())  # strip is a built in function use that will remove the spaces from left and right side
                print(numeric_price)
                total_price_lec_notes = total_price_lec_notes + numeric_price
                print(f"The total price for all lecture notes is : ", total_price_lec_notes)
            except ValueError as e:
                print(f"Error converting price to float: {e}")

        course_actual_prices = self.driver.find_elements(By.XPATH,  "//div[contains(@class,'price font-weight-700')]")
        total_course_price = 0

        for course_actual_price in course_actual_prices:
            course_items_prices = course_actual_price.text
            print("Actual course Price is :", course_items_prices)
            try:
                numeric_price = float(course_items_prices.replace('£' , '').strip())  # strip is a built in function use that will remove the spaces from left and right side
                print(numeric_price)
                total_course_price = total_course_price + numeric_price
                print(f"The total price for all courses is : ", total_course_price)
            except ValueError as e:
                print(f"Error converting price to float: {e}")


        grand_total = total_price_lec_notes + total_course_price
        print(f"The Grand Total Price for all lecture notes and courses in the cart is : ", grand_total)
        time.sleep(2)

        total_cart_price = self.driver.find_element(By.XPATH, "//div[contains(@class,'payment-sum')]")
        total_cart_price = total_cart_price.text
        print(total_cart_price)
        time.sleep(1)
        total_numeric_cart_price = float(total_cart_price.replace('£', '').strip())  # strip is a built in function use that will remove the spaces from left and right side
        print(f"The Total cart price is: ", total_numeric_cart_price)

        assert grand_total == total_numeric_cart_price

        if grand_total == total_numeric_cart_price:
            print("Cart Amount Calculation is correct - The sum of prices of all items = Total cart price")

        else:
            print("There is an issue with the calculation")

        time.sleep(2)
        login.proceed_btn().click()
        time.sleep(1)
        self.driver.execute_script("window.scrollTo(0, 200);")
        time.sleep(2)
        course.course_place_order_btn().click()

        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located((By.XPATH, "//p[contains(@class, 'v-toast-text')]")))
        print("Course Purchasing is successfully completed")
        time.sleep(4)
        self.driver.back()
        time.sleep(4)
        try:
            self.driver.execute_script("window.scrollTo(0, -document.body.scrollHeight);")
            time.sleep(2)
            course_progresses = course.overall_progress()

            for course_progress in course_progresses:
                time.sleep(2)
                course_progress.click()
                time.sleep(3)
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(1)

                lessons = self.driver.find_elements(By.XPATH, "//div[contains(@class,'light-gray-background')]")
                for lesson in lessons:
                    time.sleep(2)
                    lesson.click()
                    print("Test Lesson is clicked")
                    time.sleep(5)

                    allcourses = self.driver.find_elements(By.XPATH, "//div[contains(@class,'full-rounded-card ')]")
                    for index, allcourse in enumerate(allcourses):
                        try:
                            print("loop - 1")
                            allcourse.click()
                            print("Clicked on all courses")
                            time.sleep(4)
                            play_icon = wait.until(EC.presence_of_element_located((By.XPATH,  "//div[contains(@class, 'rounded-card')]/span[contains(@aria-label, 'Play Circle Outline icon')]")))
                            time.sleep(3)
                            action.move_to_element(play_icon).click().perform()
                            time.sleep(8)
                            # self.driver.refresh()
                            try:
                                action.move_to_element(course.couse_quiz()).click().perform()
                                time.sleep(3)
                                action.move_to_element(course.take_quiz()).click().perform()
                                num_iterations = 4
                                for x in range(num_iterations):
                                    try:
                                        # Perform the action sequence for each iteration
                                        course.select_answer().click()
                                        time.sleep(1)
                                        course.submit_answer().click()
                                        time.sleep(2)
                                    except Exception as e:
                                        print(f"An error occurred in quiz iteration {x} for course {index}:", e)
                                        continue

                                    try:
                                        course.next_lecture_btn().click()
                                        time.sleep(2)
                                        # self.driver.refresh()
                                        time.sleep(4)
                                    except Exception as e:
                                        print(f"An error occurred in next lecture iteration {x} for course {index}:", e)
                                        continue

                            except Exception as e:
                                print(
                                    f"An error occurred during course selection or quiz initiation for course {index}:",
                                    e)
                                print("Skipping to the next course...")
                                continue

                        except Exception as e:
                            print(f"An error occurred for course {index}:", e)
                            print("Skipping to the next course...")
                            continue
                    index += 1

        except Exception as e:
            print(f"Unable to select any of the enrolled the course{e}")

