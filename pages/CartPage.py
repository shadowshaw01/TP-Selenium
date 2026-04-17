from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By


class CartPage():

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.btn_CheckOut = '//a[contains(text(),"Checkout")]'

    def clickOn_btn_CheckOut(self) :
        btn_CheckOut = self.driver.find_element(By.XPATH, self.btn_CheckOut)
        btn_CheckOut.click()