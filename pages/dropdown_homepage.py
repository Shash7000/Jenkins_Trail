import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.common import keys
from selenium.webdriver.common.keys import Keys
from utils import logger
logger = logger.get_logger()
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DropdownHome(BasePage):
    HOVER_TO_POWERTOOLS = By.XPATH,"//span[contains(text(),'Power Tools')]"
    CLICK_TO_DRILLS = By.XPATH,'//li//a[@href="/power-tools-641/drills-17960"]'
    CLICK_ON_BRAND_FILTER = By.XPATH,'//div[@id="brand_filter"]'
    CLICK_BRAND_NAME = By.XPATH,"//label//div[contains(text(),'Hillgrove (20)')]"
    APPLY_FILTER_MIN = By.XPATH,'(//div[@class="filter-body p-[10px]"]//div//div//div//input)[1]'
    APPLY_FILTER_MAX = By.XPATH,'(//div[@class="filter-body p-[10px]"]//div//div//div//input)[2]'
    ADD_TO_CART_BTN = By.XPATH,'(//div[@class="flex gap-[5px]"])[2]'
    CART_ICON = By.XPATH,"//div//a[@href='/order/cart']"
    HOVER_TO_PRICE = By.XPATH,'//div[@class="\'price"]//div//div[text()="Price Details"]'
    SELLING_PRICE_TEXT = By.XPATH,'(//div[@class="\'price"]//div//div//div//div)[1]'
    SELLING_PRICE = By.XPATH,'(//div[@class="\'price"]//div//div//div//div)[2]'
    GST_TEXT = By.XPATH,'(//div[@class="\'price"]//div//div//div//div)[3]'
    GST = By.XPATH,'(//div[@class="\'price"]//div//div//div//div)[4]'
    FINAL_PRICE_TEXT = By.XPATH,'(//div[@class="\'price"]//div//div//div//div)[5]'
    FINAL_PRICE = By.XPATH,'(//div[@class="\'price"]//div//div//div//div)[6]'

    @allure.step("Hover on Power Tools")
    def hover_powertool(self):
        logger.info("Hovering on Power Tools")
        self.hover(self.HOVER_TO_POWERTOOLS)

    @allure.step("click on drills")
    def click_drills(self):
        logger.info("Clicking on Drills")
        self.click(self.CLICK_TO_DRILLS)

    @allure.step("Validate drills page title")
    def validate_title(self):
        logger.info("Waiting for page title...")
        WebDriverWait(self.driver, 20).until(EC.title_is("Buy Quality Drills Online for Professionals"))
        title = self.get_title()
        logger.info(f"Current Page Title : {title}")
        return title

    @allure.step("Expand Brand filter")
    def click_brand_filter(self):
        logger.info("Expanding Brand filter")
        self.click(self.CLICK_ON_BRAND_FILTER)

    @allure.step("Scroll to Hillgrove brand")
    def scroll_to_brand_name(self):
        logger.info("Scrolling to Hillgrove brand")
        ele = ActionChains(self.driver)
        ele.scroll_to_element(
            self.driver.find_element(By.XPATH, "//label//div[contains(text(),'Hillgrove (20)')]")).perform()

    @allure.step("Select Hillgrove brand")
    def click_on_brand(self):
        logger.info("Selecting Hillgrove brand")
        self.click(self.CLICK_BRAND_NAME)

    @allure.step("Apply minimum price filter: ₹1300")
    def apply_price_min(self):
        logger.info("Applying minimum price filter : ₹1300")
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((self.APPLY_FILTER_MIN)))
        element.send_keys(Keys.CONTROL, "a", Keys.DELETE)
        element.send_keys("1300", Keys.ENTER)

    @allure.step("Apply maximum price filter: ₹15000")
    def apply_price_max(self):
        logger.info("Applying maximum price filter : ₹15000")
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((self.APPLY_FILTER_MAX)))
        # element = self.driver.find_element(*self.APPLY_FILTER_MAX)
        element.send_keys(Keys.CONTROL, "a", Keys.DELETE)
        element.send_keys("15000", Keys.ENTER)

    @allure.step("Click Add To Cart button")
    def click_add_to_cart_btn(self):
        logger.info("Clicking Add To Cart button")
        ele = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((self.ADD_TO_CART_BTN)))
        ele.click()

    @allure.step("Open Cart")
    def click_on_cart_icon(self):
        logger.info("Opening Cart")
        self.click(self.CART_ICON)

    @allure.step("Hover over Price Details")
    def hover_price_text(self):
        logger.info("Hovering over Price Details")
        self.hover(self.HOVER_TO_PRICE)

    @allure.step("Validate Price Details")
    def validation_price_text(self):
        logger.info("Validating Price Details")

        selling_price_text = self.get_text(self.SELLING_PRICE_TEXT)
        selling_price = self.get_text(self.SELLING_PRICE)
        gst_text = self.get_text(self.GST_TEXT)
        gst = self.get_text(self.GST)
        final_price_text = self.get_text(self.FINAL_PRICE_TEXT)
        final_price = self.get_text(self.FINAL_PRICE)

        logger.info(f"{selling_price_text} ---> {selling_price}")
        logger.info(f"{gst_text} ---> {gst}")
        logger.info(f"{final_price_text} ---> {final_price}")

        print(selling_price_text, '------->', selling_price)
        print(gst_text, '------->', gst)
        print(final_price_text, '------->', final_price)