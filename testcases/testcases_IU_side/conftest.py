import time
import atexit
from webbrowser import Chrome

import pytest
from select import select
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

import pytest

from TestData.LoginData import LoginData

# ------------ Hook Process means setting up cmds at run time to cmd line ---------------------
driver = None



def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome",
    )



@pytest.fixture(scope="class")
def my_setup(request):
    global driver
    browser_invoke =request.config.getoption("--browser_name")
    print(browser_invoke)

    if browser_invoke =="chrome":
        # service_obj = Service("F:\\webdrivers_automation\\chrome-win32\\chrome-win32\\chrome.exe")        # no lonfer required to used this path of chromedriver, now chrom itself manages chromedriver
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)

        prefs = {
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "download.default_directory": "path/to/download/folder"
        }

        # Add the prefs dictionary to the options object
        options.add_experimental_option("prefs", prefs)

        # driver = webdriver.Chrome(service=service_obj, options=options)       # no lonfer required to used this path of chromedriver, now chrom itself manages chromedriver
        driver = webdriver.Chrome(options=options)

    elif browser_invoke == "safari":
        driver = webdriver.Safari()

        def close_driver():
            pass

        atexit.register(close_driver)




        # o = Options()
        # # adding Chrome Profile Path
        #
        # o.add_argument = ("--user-data-dir = : C:\\Users\\Hafiz Muhammad\\AppData\\Local\\Google\\Chrome\\User Data",
        #                   "--profile-directory' : Default")
        # o.add_argument = ("--load-extension=ndgimibanhlabgdgjcpbbndiehljcpfh")
        #
        # # set chromedriver.exe path
        # driver = webdriver.Chrome(options=o)

        # options = webdriver.ChromeOptions()
        # options.add_argument("user-data-dir=C:\\Users\\Hafiz Muhammad\\AppData\\Local\\Google\\Chrome\\Default")
        #         # driver = webdriver.Chrome(executable_path="C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe", chrome_options=options)
        # #driver.get("https://www.google.co.in")
        # options = webdriver.ChromeOptions()
        # options.add_argument('--user-data-dir=C:\\Users\\Hafiz Muhammad\\AppData\\Local\\Google\\Chrome\\User Data')
        # options.add_argument('--profile-directory=Ramzan')
        # driver = webdriver.Chrome(executable_path="C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe", options=options)

    elif browser_invoke == "firefox":
        service_obj = Service("F:\webdrivers_automation\geckodriver-v0.31.0-win64\geckodriver.exe")
        driver = webdriver.Firefox(service=service_obj)
    elif browser_invoke =="ie":
        service_obj = Service("F:\ewbdrivers_automation\edgedriver_win64\msedgedriver.exe")
        driver = webdriver.Edge(service=service_obj)
    request.cls.driver = driver

    driver.implicitly_wait(25)
    # driver.get("http://localhost:3000/register")     # QA Local

    # driver.get("http://localhost:3000/login")     # QA Local - login


    driver.get("https://platform.hijazworlddev.com/register") # QA - Regression

    # driver.get("https://platform.hijazworldtest.com/register") # Test Environment


    # driver.get("https://platform.hijazworlddev.com/login") # QA - login

    driver.set_window_size(820, 1180)    # driver.set_window_size(820, 1180) # iPad Air Dimensions


    @pytest.mark.hookwrapper
    def pytest_runtest_makereport(item):
        """
            Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
            :param item:
            """
        pytest_html = item.config.pluginmanager.getplugin('html')
        outcome = yield
        report = outcome.get_result()
        extra = getattr(report, 'extra', [])

        if report.when == 'call' or report.when == "setup":
            xfail = hasattr(report, 'wasxfail')
            if (report.skipped and xfail) or (report.failed and not xfail):
                file_name = report.nodeid.replace("::", "_") + ".png"
                _capture_screenshot(file_name)
                if file_name:
                    html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                           'onclick="window.open(this.src)" align="right"/></div>' % file_name
                    extra.append(pytest_html.extras.html(html))
            report.extra = extra

    def _capture_screenshot(name):
        driver.get_screenshot_as_file(name)

@pytest.fixture(params=LoginData.Login_data_sets)
def get_mylogindata(request):
    return request.param