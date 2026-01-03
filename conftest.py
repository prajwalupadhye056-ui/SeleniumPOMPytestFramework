import os
from dotenv import load_dotenv
from selenium.webdriver.chrome.options import Options
import pytest
from selenium import webdriver

from screenshot_utility import take_screenshot

load_dotenv()
@pytest.fixture()
def driver():
    opts=Options()
    opts.add_experimental_option("prefs",{
        "credentials_enable_service:False,"
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection":False
    })
    driver=webdriver.Chrome(options=opts)
    driver.maximize_window()

    yield driver
    driver.quit()

@pytest.fixture()
def base_url():
    return os.getenv("BASE_URL")

@pytest.fixture()
def credentials():
    return {
            "username" :os.getenv("USERNAME"),
             "password":os.getenv("PASSWORD")
    }
#This is a Pytest hook used mainly in UI automation (Selenium)
# to automatically take a screenshot when a test fails.

@pytest.hookimpl(hookwrapper=True)

#pytest_runtest_makereport is a built-in Pytest hook
def pytest_runtest_makereport(item,call):

    #Yield to allow Pytest to execute the test
    #This pauses your hook

    #Pytest executes the test

    #Control returns back after test execution
    outcome = yield

    #Get the test result object
    report=outcome.get_result()

     #report.when == "call" → checks actual test execution
    # report.failed → ensures the test failed
    if report.when== "call" and report.failed:
        #item.funcargs → dictionary of test function arguments
        driver=item.funcargs.get("driver")
        if driver:
            take_screenshot(driver,f"FAILED_{item.name}")
