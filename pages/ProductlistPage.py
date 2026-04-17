from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By


class ProductlistPage():

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.AvailabilityFilter = '//label[contains(text(),"In stock")][@for="mz-fss-0--1"]/.'
        self.img_ProductItem = '(//div[@class="carousel-item active"]/img[@class="lazy-load"])[3]'

    def clickOn_FilterInStock(self) :
        AvailabilityFilter = self.driver.find_element(By.XPATH, self.AvailabilityFilter)
        AvailabilityFilter.click()
    
    def select_img_ProductItem(self) :
        img_ProductItem = self.driver.find_element(By.XPATH, self.img_ProductItem)
        img_ProductItem.click()