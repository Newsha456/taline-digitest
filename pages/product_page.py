from __future__ import annotations

import re

from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from pages.login_page import LoginPage


class ProductPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title = page.locator("h1").first
        self.buy_box = page.get_by_test_id("buy-box")
        self.add_to_cart_button = self.buy_box.get_by_test_id("add-to-cart")
        self.add_to_cart_fallback = page.get_by_role(
            "button",
            name=re.compile(r"افزودن به سبد|ثبت سفارش در سبد|خرید"),
        )
        self.added_toast = page.get_by_text(re.compile(r"کالا اضافه شد|به سبد خرید اضافه شد"))
        self.go_to_cart_cta = page.get_by_text(re.compile(r"برو به سبد خرید")).first
        self.in_cart_label = page.get_by_text(re.compile(r"در سبد شما"))

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/product/"))
        expect(self.title).to_be_visible()

    def expect_purchase_section_visible(self) -> None:
        purchase = self.buy_box.or_(self.add_to_cart_button).or_(self.add_to_cart_fallback.first)
        expect(purchase.first).to_be_visible(timeout=30_000)

    def get_title_text(self) -> str:
        expect(self.title).to_be_visible()
        return self.title.inner_text().strip()

    def add_to_cart(self) -> None:
        self.dismiss_overlays()
        self.wait_for_dom_ready()

        login = LoginPage(self.page)
        if login.is_login_required():
            raise RuntimeError("Login required before add to cart")

        if self.is_visible(self.add_to_cart_button):
            self.add_to_cart_button.scroll_into_view_if_needed()
            self.add_to_cart_button.click()
        else:
            expect(self.add_to_cart_fallback.first).to_be_visible()
            self.add_to_cart_fallback.first.click()

        if login.is_login_required():
            raise RuntimeError("Login required after add to cart")

        expect(
            self.added_toast.or_(self.go_to_cart_cta).or_(self.in_cart_label).first
        ).to_be_visible(timeout=30_000)
