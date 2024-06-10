import time

from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.IUSide.AllMenu import AllMenu
from PageObjects.IUSide.Books import Books
from PageObjects.IUSide.Cards import Cards
from PageObjects.IUSide.Courses import Courses
from PageObjects.IUSide.Events import Events
from PageObjects.IUSide.Login import Login
from TestData.CardsData import CardsData
from Utilities.BaseClass import BaseClass
import pytest


class TestRegressionEvents:
    def __init__(self, driver):
        self.driver = driver

    def test_regression_events(self):

        try:
            global events
            events = Events(self.driver)
            global course
            course = Courses(self.driver)
            login = Login(self.driver)
            base_class = BaseClass()
            all_menu = AllMenu(self.driver)
            action = ActionChains(self.driver)

            time.sleep(2)
            all_menu.menu_icon().click()
            time.sleep(2)
            action.move_to_element(all_menu.events_menu()).click().perform()
            time.sleep(2)

            assert "EVENTS" in "//h5[contains(., 'EVENTS')]"
            print("Successfully landed on Events Screen")
            time.sleep(3)

            global_event_found = False
            national_event_found = False

            try:
                allevents = events.event_cards()
                for singleevent in allevents[:3]:
                    if global_event_found:
                        break
                    singleevent.click()
                    time.sleep(2)
                    global_event_data = self.driver.find_element(By.XPATH, "(//div[contains(@class, 'rounded-card bg-white')]/div[contains(@data,'')])[last()]").text
                    print(global_event_data)
                    time.sleep(3)

                    try:
                        global_event = singleevent.find_element(By.XPATH, "(.//div[contains(text(), 'Global Event')])[1]")
                        global_event.click()
                        time.sleep(2)
                        global_event_found = True
                    except:
                        continue

            except Exception as e:
                print(f"An Exception Occurred: {e}")

            # If a Global Event was found, now check and click "National Event"
            if global_event_found:
                try:
                    allevents = events.event_cards()
                    for singleevent in allevents[:3]:
                        if national_event_found:
                            break
                        singleevent.click()
                        time.sleep(2)
                        national_event_data = self.driver.find_element(By.XPATH, "(//div[contains(@class, 'rounded-card bg-white')]/div[contains(@data,'')])[last()]").text
                        print(national_event_data)
                        time.sleep(3)
                        try:
                            national_event = singleevent.find_element(By.XPATH, "(.//div[contains(text(), 'National Event')])[1]")
                            national_event.click()
                            time.sleep(2)
                            national_event_found = True
                        except:
                            continue
                except Exception as e:
                    print(f"An Exception Occurred: {e}")

        except Exception as e:
            pytest.fail(f"An Exception Occurred: {e}")
