from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By


class CheckoutConfirmPage():

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.confirmOrder_btn = '//button[@id="button-confirm"]'
        

    def clickOn_ConfirmOrder_btn(self) :
        confirm_order_btn = self.driver.find_element(By.XPATH, self.confirmOrder_btn)
        confirm_order_btn.click()
    
   