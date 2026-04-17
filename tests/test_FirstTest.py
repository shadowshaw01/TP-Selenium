import sys
import os

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")) # .. on remontepip

from helpers.BaseTest import BaseTest
from pages.HomePage import HomePage
from pageFragments.HeaderPageFragment import HeaderPageFragment
from time import sleep
from pages.ProductlistPage import  ProductlistPage
from pages.ProductPage import ProductPage
from pageFragments.AddToCartPopUpPage import AddToCartPopUpPage
from pages.CartPage import CartPage
from pages.CheckoutPage import CheckoutPage
from pages.CheckoutConfirmPage import CheckoutConfirmPage
from pages.CheckoutSucessPage import CheckoutSucessPage

class Test_FirstTest(BaseTest): # héritage

    @pytest.mark.test_FirstTest
    def test_MyFirstTest(self):
        self.open_application()

        home = HomePage(self.driver)
        home.is_page_visible("Your Store")

        header = HeaderPageFragment(self.driver)
        header.select_menu()
        header.select_subMenu()
        
        sleep(5)

        productlist = ProductlistPage(self.driver)
        productlist.clickOn_FilterInStock()
        sleep (3)
        productlist.select_img_ProductItem()

        productpage = ProductPage(self.driver)
        productpage.clickOn_btn_AddToCart()
        
        sleep (1)
        addtocartpopuppage = AddToCartPopUpPage(self.driver)
        addtocartpopuppage.clickOn_btn_ViewCart()
        
        sleep (1)

        checkout_btn = CartPage(self.driver)
        checkout_btn.clickOn_btn_CheckOut()
        
        sleep (1)

        guest_checkout_lbl = CheckoutPage(self.driver)
        guest_checkout_lbl.clickOn_lbl_GuestCheckOut()
        sleep (0.5)
        fillmandatory = CheckoutPage(self.driver)
        fillmandatory.input_Fillmandatory('toto','tata','toto@mail.com','0125635874','29 rue de brest','Brest','29200','France, Metropolitan','Finistère')
        
        acceptCondition_lbl = CheckoutPage(self.driver)
        acceptCondition_lbl.clickOn_AcceptCondition()
        sleep (1)
        continue_btn = CheckoutPage(self.driver)
        continue_btn.clickOn_Continue_Btn()
        sleep(3)
        confirm_btn = CheckoutConfirmPage(self.driver)
        confirm_btn.clickOn_ConfirmOrder_btn()

        sleep(2)

        success_message = CheckoutSucessPage(self.driver)
        success_message.confirmSuccess('Your order has been placed!')
