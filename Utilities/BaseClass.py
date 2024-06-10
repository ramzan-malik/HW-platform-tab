import inspect
import logging
import time

import pytest
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

from PageObjects.IUSide.Login import Login


@pytest.mark.usefixtures("my_setup")
class BaseClass:
    verification_link = ""
    final_username = ""



    def getLopgger(self):
        testname = inspect.stack()[1][3]
        print(testname)
        #logger = logging.getLogger(__name__) # it will automatically print file / test case name where error comes
        logger = logging.getLogger(testname) # it will automatically print file / test case name where error comes
        fileHandler = logging.FileHandler("logfile.log")   #logfile will be generated automatically having logs
        formatter = logging.Formatter("%(asctime)s :%(levelname)s :%(name)s :%(message)s")  # timestamp - level means error , warning , critical etc - file name - error meesage
        fileHandler.setFormatter(formatter)         #now file handler will also have infor of formatter i.e. what to print and where to print
        logger.addHandler(fileHandler)  #object have path / features of fileHandler
        logger.setLevel(logging.DEBUG)   #it will start orinting ffrom critical no matterhow many times, a criitical message repeated
        #logger.debug("It is a debug message")
        #logger.info("It is an info message")
        #ogger.warning("it is a warning message")
        #logger.error("It is an error message")
        #logger.critical("It is a critical counntry to watch")
        return logger


    def scrollTillEndModal(self,id):
        return "document.querySelector('#"+id+" .modal-body').scrollTo(0,document.querySelector('#"+id+" .modal-body').scrollHeight)"

    def scrollTopModal(self,id):
        return "document.querySelector('#"+id+" .modal-body').scrollTo(0,0)"


    def link_presence_exp_wait(self, my_text):       #Resuable utilities should always be defined in base class
        my_wait = WebDriverWait(self.driver, 15)
        my_wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, my_text)))

    def wait_till_presence_of_element_is_clickable(self, mypath):       #Resuable utilities should always be defined in base class
        my_wait = WebDriverWait(self.driver, 15)
        my_wait.until(expected_conditions.element_to_be_clickable((By.XPATH, mypath)))


    def SelectbyText(self, locator, my_text):   # locator means object of that specific class is calling method and text is a str needsn to be passed
        drop_down = Select(locator)
        drop_down.select_by_visible_text(my_text)

    def Selectbyindex(self, locator, index):   # locator means object of that specific class is calling method and text is a str needsn to be passed
        drop_down = Select(locator)
        drop_down.select_by_index(index)

    def SelectByValue(self, locator, index):   # locator means object of that specific class is calling method and text is a str needsn to be passed
        drop_down = Select(locator)
        drop_down.select_by_value(index)

    def login_to_page(self, get_mylogindata: object) -> object:
        print("inside test class")
        action = ActionChains(self.driver)
        log = self.getLopgger()
        log.info("Hi there")

        login_page = Login(self.driver)
        print(get_mylogindata[0])
        time.sleep(1)
        login_page.user_name().send_keys(get_mylogindata[0])
        login_page.my_pasword().send_keys(get_mylogindata[1])
        print("credentials entered")
        login_page.user_name().click()
        login_page.signin_btn().click()
        time.sleep(3)



