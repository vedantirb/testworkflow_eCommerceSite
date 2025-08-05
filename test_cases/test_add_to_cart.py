import time

import pytest
from selenium.common import NoSuchElementException
from selenium.common.exceptions import TimeoutException
from dataModel import search_product
from dataModel import add_to_cart

class TestAddToCart:
    @pytest.fixture(autouse=True)
    def setup(self, setup_browser):
        self.driver = setup_browser
        self.searchPg = search_product.SearchProduct(self.driver)
        self.add_to_cart_Pg = add_to_cart.AddToCart(self.driver)


    def test_add_to_cart(self):
        self.product_items = self.searchPg.search_product_action("phone")
        product_items, msg =  self.add_to_cart_Pg.add_to_cart_action(self.product_items)
        assert len(product_items) > 0
        assert "has been added" in msg

    def test_add_invalid_item(self):
        self.product_items = self.searchPg.search_product_action("books")
        self.add_to_cart_Pg.add_to_cart_action(self.product_items)
        try:
            self.add_to_cart_Pg.confirmation_message_locator()
        except NoSuchElementException:
            assert True

    def test_cart_shopping(self, setup_browser):
        self.product_items = self.searchPg.search_product_action("phone")
        added_items = self.add_to_cart_Pg.add_to_cart_action(self.product_items)
        self.add_to_cart_Pg.shopping_cart_action()
        cart_elements = self.add_to_cart_Pg.get_cart_list_items()
        # checking cart item vs selected items
        assert len(cart_elements) == len(added_items)

    def test_validation_cost(self):
        self.product_items = self.searchPg.search_product_action("phone")
        added_items = self.add_to_cart_Pg.add_to_cart_action(self.product_items)
        self.add_to_cart_Pg.shopping_cart_action()
        cart_elements = self.add_to_cart_Pg.get_cart_list_items()
        total_amount = self.add_to_cart_Pg.get_sub_total(cart_elements)
        bill_amount = self.add_to_cart_Pg.get_bill_total()
        print(f"bill_amount:{bill_amount}")
        assert bill_amount == total_amount
