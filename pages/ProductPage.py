from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By


class ProductPage():

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.btn_AddToCart = '(//button[contains(text(),"Add to Cart")])[2]'

    def clickOn_btn_AddToCart(self) :
        AddToCart = self.driver.find_element(By.XPATH, self.btn_AddToCart)
        AddToCart.click()
    