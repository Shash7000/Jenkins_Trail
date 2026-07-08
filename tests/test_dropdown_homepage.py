import time
from time import sleep
from pages.dropdown_homepage import DropdownHome
from tests.base_test import BaseTest


class TestProductDetails(BaseTest):
    def test_validate_product_details(self):
        product_details_obj = DropdownHome(self.driver)


        product_details_obj.hover_powertool()
        product_details_obj.click_drills()
        product_details_obj.validate_title()
        assert product_details_obj.validate_title() == "Buy Quality Drills Online for Professionals"
        print("title verified successfully")
        product_details_obj.click_brand_filter()
        product_details_obj.scroll_to_brand_name()
        product_details_obj.click_on_brand()
        product_details_obj.apply_price_min()
        product_details_obj.apply_price_max()
        product_details_obj.click_add_to_cart_btn()
        sleep(2)
        product_details_obj.click_on_cart_icon()
        product_details_obj.hover_price_text()
        product_details_obj.validation_price_text()