from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure
from utils.logger import get_logger
logger = get_logger()


class Search(BasePage):
    SEARCH_BAR = By.XPATH, '//input[@placeholder="Search Products by title, sku, category, brand etc.."]'
    SEARCH_BUTTON = By.XPATH, '//img[@title="search"]'
    NO_RESULT = By.XPATH,'//div[@class="text-[20px] mb-[15px]"]'



    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("enter valid keywords")
    def valid_search(self,product):
        logger.info("entering valid keywords")
        self.send_keys(self.SEARCH_BAR,product)
        self.click(self.SEARCH_BUTTON)
        logger.info("keywords entered")

    def invalid_search(self,product):
        logger.info("enter invalid keywords")
        self.send_keys(self.SEARCH_BAR,product)
        self.click(self.SEARCH_BUTTON)
        logger.info("entering invalid keywords")

    def empty_search(self):
        logger.info("checking empty search")
        self.click(self.SEARCH_BUTTON)
        logger.info("checked empty search")

    def special_char_search(self,product):
        logger.info("enter special characters")
        self.send_keys(self.SEARCH_BAR,product)
        self.click(self.SEARCH_BUTTON)
        logger.info("entered special characters")

    @allure.step("Validate no search results message")
    def validate_no_result_message(self):
        return self.get_text(self.NO_RESULT)
