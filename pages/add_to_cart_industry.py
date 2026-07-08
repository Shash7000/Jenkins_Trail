from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure
from utils.logger import get_logger
logger = get_logger()
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AddToCart(BasePage):
    SEARCH_BAR = By.XPATH,'//input[@placeholder="Search Products by title, sku, category, brand etc.."]'
    SEARCH_BUTTON = By.XPATH,'//img[@title="search"]'
    L2H_BUTTON = By.XPATH,"//button[contains(text(),'Price : Low to High')]"
    FIRST_PRODUCT = By.XPATH,'(//div[@class="img ani"])[1]'
    ADD_TO_CART_BUTTON = By.XPATH,"(//button[contains(.,'Add to Cart')])"
    CART_BTN = By.XPATH, "//a[@href='/order/cart']"
    ADD_QNT_BTN = By.XPATH, '((//div[@class="qty"])[1]//button)[2]'
    AMOUNT = By.XPATH, '//div[@class="text-[#000000] font-bold"]'
    CART_RMV_BTN = By.XPATH, '(//button[@title="Remove cart"])[1]'
    CLICK_REMOVE = By.XPATH, "//button[contains(text(),'Remove')]"
    EMPTY_CART = By.XPATH, '//span[@class="mat-badge-content mat-badge-active"]'



    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Search product: {product_name}")
    def search_pro(self, product_name):
        logger.info(f"Searching product : {product_name}")
        self.send_keys(self.SEARCH_BAR, product_name)
        self.click(self.SEARCH_BUTTON)
        logger.info("Search completed")

    @allure.step("Sort products: Low to High")
    def click_low_to_high_btn(self):
        logger.info("Clicking Price : Low to High")
        ele = self.wait.until(EC.visibility_of_element_located(self.L2H_BUTTON))
        ele.click()


    @allure.step("Open first product from search results")
    def click_first_img(self):
        logger.info("Opening first product")
        ele = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((self.FIRST_PRODUCT)))
        ele.click()


    @allure.step("Click Add To Cart button")
    def a2c_btn(self):
        logger.info("Clicking Add To Cart button")
        self.click(self.ADD_TO_CART_BUTTON)


    @allure.step("Open Cart")
    def click_cart_btn(self):
        logger.info("Opening Cart")
        ele = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((self.CART_BTN)))
        ele.click()

    @allure.step("Increase product quantity")
    def click_add_quantity_btn(self):
        logger.info("Increasing product quantity")
        self.click(self.ADD_QNT_BTN)

    @allure.step("Validate Amount Payable is displayed")
    def validate_amount_payable(self):
        logger.info("Validating Amount Payable")
        ele = self.driver.find_element(*self.AMOUNT)
        assert ele.is_displayed()
        logger.info("Amount Payable validated successfully")

    @allure.step("Remove product from cart")
    def remove_product_from_cart(self):
        logger.info("Removing product from cart")
        ele = self.wait.until(EC.visibility_of_element_located(self.CART_RMV_BTN))
        ele.click()

    @allure.step("Confirm Remove Product")
    def click_remove_btn(self):
        logger.info("Confirming remove product")
        ele = self.wait.until(EC.presence_of_element_located(self.CLICK_REMOVE))
        ele.click()

    @allure.step("Validate cart is empty")
    def validate_empty_cart(self):
        logger.info("Validating empty cart")
        ele = self.driver.find_element(*self.EMPTY_CART)
        logger.info("Cart validation completed")
        return ele.text
