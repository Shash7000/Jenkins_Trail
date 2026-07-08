import time
from tests.base_test import BaseTest
from pages.add_to_cart_industry import AddToCart


class TestAddToCart(BaseTest):

    def test_search_sort_add_to_cart(self):
        a2c_obj= AddToCart(self.driver)

        a2c_obj.search_pro("washing machine")
        a2c_obj.click_low_to_high_btn()
        a2c_obj.click_first_img()
        self.driver.switch_to.window(self.driver.window_handles[1])
        time.sleep(3)
        a2c_obj.a2c_btn()
        time.sleep(2)
        a2c_obj.click_cart_btn()
        a2c_obj.click_add_quantity_btn()
        a2c_obj.validate_amount_payable()
        print("amount displayed")
        time.sleep(2)
        a2c_obj.remove_product_from_cart()
        a2c_obj.click_remove_btn()
        time.sleep(1)
        a2c_obj.validate_empty_cart()
        assert a2c_obj.validate_empty_cart() == "0"
        print("cart is empty")