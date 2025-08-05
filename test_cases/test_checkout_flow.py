import time

import pytest
from dataModel import add_to_cart
from dataModel import login_page
from dataModel import search_product
from dataModel import checkout_flow


class TestCheckoutCart:
    @pytest.fixture(autouse=True)
    def setup(self, setup_browser):
        self.driver = setup_browser
        self.login_pg = login_page.LoginPage(self.driver)
        self.searchPg = search_product.SearchProduct(self.driver)
        self.add_to_cart_Pg = add_to_cart.AddToCart(self.driver)
        self.checkout_flow_pg = checkout_flow.CheckoutCart(self.driver)

    def test_checkout_cart(self, register_before_login):
        self.login_pg.login_action("vedantirb@gmail.com", "Aarivrb@2014")
        self.product_items = self.searchPg.search_product_action("phone")
        self.add_to_cart_Pg.add_to_cart_action(self.product_items)
        self.add_to_cart_Pg.shopping_cart_action()
        self.checkout_flow_pg.checkout_action()
        try:
            self.checkout_flow_pg.fill_up_address()
            self.checkout_flow_pg.continue_action()
        except Exception as e:
            pass
        self.checkout_flow_pg.continue_final()
        assert 'successfully processed' in self.checkout_flow_pg.confirmation_message()
        time.sleep(3)



