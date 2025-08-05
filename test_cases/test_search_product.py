import pytest

from dataModel import search_product

class TestProduct:
    @pytest.fixture(autouse=True)
    def setup(self, setup_browser):
        self.product_pg = search_product.SearchProduct(setup_browser)

    @pytest.mark.smoke
    @pytest.mark.parametrize("search_item", ["phone", "books"])
    def test_search_product_item(self, search_item):
        product_items = self.product_pg.search_product_action(search_item)
        print(product_items)
        print(len(product_items))
        if len(product_items)> 0:
            assert True
        else:
            assert False, f"Search result not appear for {search_item}"




