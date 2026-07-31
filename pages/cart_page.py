from __future__ import annotations

import re

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.empty_message = page.get_by_text(
            re.compile(
                r"سبد دیجی[\u200c\s]*کالای شما خالی|سبد خرید شما خالی|"
                r"کالایی در سبد|کالای موردنظر شما حذف شد",
                re.IGNORECASE,
            )
        )
        self.qty_plus = page.locator("section").get_by_test_id("quantity-increase")
        self.qty_minus = page.locator("section").get_by_test_id("quantity-decrease")
        self.cart_link = page.get_by_role("link", name=re.compile(r"سبد خرید")).first
        self.go_to_cart_cta = page.get_by_text(re.compile(r"برو به سبد خرید")).first

    def open(self) -> None:
        self.dismiss_overlays()
        if not re.search(r"cart|checkout", self.page.url, re.IGNORECASE):
            if self.is_visible(self.go_to_cart_cta):
                self.go_to_cart_cta.click()
            elif self.is_visible(self.cart_link):
                self.cart_link.click()
            else:
                self.goto("/checkout/cart/")

        expect(self.page).to_have_url(
            re.compile(r"cart|checkout", re.IGNORECASE),
            timeout=30_000,
        )
        self.wait_for_dom_ready()

    def expect_has_item(self, product_title: str | None = None) -> None:
        expect(self.qty_plus.first).to_be_visible(timeout=30_000)
        cart_section = (
            self.page.locator("section")
            .filter(has=self.page.get_by_test_id("quantity-increase"))
            .first
        )
        expect(cart_section).to_be_visible()
        if product_title:
            snippet = re.sub(r"\s+", " ", product_title).strip()[:20]
            expect(cart_section).to_contain_text(snippet)

    def remove_item(self) -> None:
        expect(self.qty_minus.first).to_be_visible()
        self.qty_minus.first.scroll_into_view_if_needed()
        self.qty_minus.first.click()

    def expect_empty(self) -> None:
        expect(self.empty_message.first).to_be_visible(timeout=30_000)
