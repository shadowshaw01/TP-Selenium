from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

class CheckoutPage():

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.lbl_GuestCheckOut = '//label[@for="input-account-guest"]'
        self.input_fillmandatory_firstname = '//input[@name="firstname"]'
        self.input_fillmandatory_lastname = '//input[@name="lastname"]'
        self.input_fillmandatory_email = '//input[@name="email"]'
        self.input_fillmandatory_tel = '//input[@name="telephone"]'
        self.input_fillmandatory_adress_1 = "input-payment-address-1"
        self.input_fillmandatory_city = '//input[@name="city"]'
        self.input_fillmandatory_postcode = '//input[@name="postcode"]'
        self.select_fillmandatory_country = 'input-payment-country'
        self.select_fillmandatory_zone = 'input-payment-zone'
        self.Click_AcceptCondition  = '//label[@for="input-agree"]'
        self.Click_btn_continue  = '//button[contains(text(),"Continue")]'



    def clickOn_lbl_GuestCheckOut(self) :
        Select_GuestCheckOut = self.driver.find_element(By.XPATH, self.lbl_GuestCheckOut)
        Select_GuestCheckOut.click()
    
    def input_Fillmandatory(self, firstname,lastname,email,tel,adress_1,city, postcode, country, zone: str) : 
        Select_Input_fillmandatory_firstname = self.driver.find_element(By.XPATH, self.input_fillmandatory_firstname)
        Select_Input_fillmandatory_firstname.send_keys(firstname)
        Select_Input_fillmandatory_lastname = self.driver.find_element(By.XPATH, self.input_fillmandatory_lastname)
        Select_Input_fillmandatory_lastname.send_keys(lastname)
        Select_Input_fillmandatory_email = self.driver.find_element(By.XPATH, self.input_fillmandatory_email)
        Select_Input_fillmandatory_email.send_keys(email)
        Select_Input_fillmandatory_tel = self.driver.find_element(By.XPATH, self.input_fillmandatory_tel)
        Select_Input_fillmandatory_tel.send_keys(tel)
        Select_Input_fillmandatory_adress_1 = self.driver.find_element(By.ID, self.input_fillmandatory_adress_1)
        Select_Input_fillmandatory_adress_1.send_keys(adress_1)
        Select_Input_fillmandatory_city = self.driver.find_element(By.XPATH, self.input_fillmandatory_city)
        Select_Input_fillmandatory_city.send_keys(city)
        Select_Input_fillmandatory_postcode = self.driver.find_element(By.XPATH, self.input_fillmandatory_postcode)
        Select_Input_fillmandatory_postcode.send_keys(postcode)
        select_element =self.driver.find_element(By.ID, self.select_fillmandatory_country)
        select_country = Select(select_element)
        select_country.select_by_visible_text(country)
        select_element =self.driver.find_element(By.ID, self.select_fillmandatory_zone)
        select_zone = Select(select_element)
        select_zone.select_by_visible_text(zone)

    def clickOn_AcceptCondition(self) :
        AcceptCondition = self.driver.find_element(By.XPATH, self.Click_AcceptCondition)
        AcceptCondition.click()
    
    def clickOn_Continue_Btn(self) :
        click_btn_continue = self.driver.find_element(By.XPATH, self.Click_btn_continue )
        click_btn_continue.click()

        