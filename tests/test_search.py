from tests.base_test import BaseTest
from pages.search import Search

class TestSearch(BaseTest):


    def test_valid_search(self):
        search = Search(self.driver)
        search.valid_search("washing machine")

    def test_invalid_search(self):
        search = Search(self.driver)
        search.invalid_search("asdfghj")
        assert search.validate_no_result_message() == "We couldn't find any matches!"
        print("invalid search validated successfully")

    def test_empty_search(self):
        search = Search(self.driver)
        search.empty_search()

    def test_special_char(self):
        search = Search(self.driver)
        search.special_char_search("!@#$%^&*")
        assert search.validate_no_result_message()== "We couldn't find any matches!"
        print("special character validated successfully")

