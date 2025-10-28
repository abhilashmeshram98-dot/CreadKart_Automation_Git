import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    parser.addoption("--browser")


@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")


@pytest.fixture()
def setup(browser):
    if browser == 'chrome':
        driver = webdriver.Chrome()
        print("Launching Chrome Browser")

    elif browser == 'firefox':
        driver = webdriver.Firefox()
        print("Launching Firefox Browser")

    else:
        print("HeadlessMode")
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("headless")
        driver = webdriver.Chrome(options=chrome_options)
        driver = webdriver.Chrome()

    driver.maximize_window()
    driver.get("https://automation.credence.in/login")
    return driver


def pytest_metadata(metadata):
    metadata["Class"] = "Credence"
    metadata["Batch"] = "CT#15"
    metadata["URL"] = "https://automation.credence.in"

    metadata.pop("Platform", None)


@pytest.fixture(params=[
    ("ajinkyatest2@test.com", "ajinkya@123"),
    ("ajinkyatest3@test.com", "ajinkya@123"),
    ("ajinkyatest2@test.com", "ajinkya@1234"),
    ("ajinkyatest5@test.com", "ajinkya@1235")
])
def getDataforLogin(request):
    return request.param
