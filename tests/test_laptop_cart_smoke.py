from __future__ import annotations

import pytest
from playwright.sync_api import Page

from pages.cart_page import CartPage
from pages.category_page import CategoryPage
from pages.home_page import HomePage
from pages.product_page import ProductPage


@pytest.mark.smoke
def test_sort_by_most_expensive_add_to_cart_then_empty_cart(page: Page) -> None:
    home = HomePage(page)
    category = CategoryPage(page)
    product = ProductPage(page)
    cart = CartPage(page)

    home.open()
    home.expect_loaded()

    home.open_laptop_category()
    category.expect_loaded()

    category.sort_by_most_expensive()

    category.open_first_product()
    product.expect_loaded()
    product.expect_purchase_section_visible()

    title = product.get_title_text()
    product.add_to_cart()

    cart.open()
    cart.expect_has_item(title)

    cart.remove_item()
    cart.expect_empty()
