from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By


class CheckoutSucessPage():

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.verify_message = '//h1'

    def confirmSuccess(self, desiredMessage: str):
        displayedMessage = self.driver.find_element(By.XPATH, self.verify_message).text
        assert displayedMessage == desiredMessage