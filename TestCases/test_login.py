from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By


class Test_CredKart_Login():
    def test_pageTitle_001(self, setup):
        self.driver = setup
        if self.driver.title == "CredKart":
            self.driver.save_screenshot(".\\ScreenShots\\test_pageTitle_001_pass.PNG")
            self.driver.close()
            assert True
        else:
            self.driver.save_screenshot(".\\ScreenShots\\test_pageTitle_001_fail.PNG")
            self.driver.close()
            assert False

    def test_CredKart_Login_002(self, setup):
        self.driver = setup
        self.driver.get("https://automation.credence.in/login")
        self.driver.find_element(By.XPATH, "//input[@class='form-control']").send_keys("ajinkyatest2@test.com")
        self.driver.find_element(By.CSS_SELECTOR, "input[id='password']").send_keys("ajinkya@123")
        self.driver.find_element(By.XPATH, "//button[@class='btn btn-primary']").click()
        try:
            self.driver.find_element(By.XPATH, "//h2[normalize-space()='CredKart']")
            print("Login TestCase is Passed")
            self.driver.save_screenshot(".\\ScreenShots\\test_CredKart_Login_002_pass.PNG")
            self.driver.close()
            assert True

        except:
            print("Login TestCase is Failed")
            self.driver.save_screenshot(".\\ScreenShots\\test_CredKart_Login_002_fail.PNG")
            self.driver.close()
            assert False
