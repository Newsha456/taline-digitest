from __future__ import annotations

import re

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage

_CATEGORY_URL = re.compile(r"category-notebook|notebook-netbook-ultrabook", re.IGNORECASE)
_LAPTOP_TEXT = re.compile(r"لپ[\u200c\s]*تاپ|لپتاپ|laptop|notebook", re.IGNORECASE)


class CategoryPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.most_expensive_sort = page.get_by_text("گران‌ترین", exact=True).first
        self.sort_label = page.get_by_text(re.compile(r"مرتب[\u200c\s]*سازی"))
        # Prefer real PLP cards whose title looks like a laptop — avoids homepage promo clicks
        self.product_links = page.locator(
            'main a[href*="/product/dkp-"]:not([data-cro-id*="mega-menu"])'
        ).filter(has_text=_LAPTOP_TEXT)

    def expect_loaded(self) -> None:
        self.wait_for_dom_ready()
        expect(self.page).to_have_url(_CATEGORY_URL, timeout=60_000)
        self._wait_for_listing_ui()

    def _wait_for_listing_ui(self) -> None:
        # DigiKala PLP can hydrate blank on the first paint
        ready = self.most_expensive_sort.or_(self.sort_label)
        for attempt in range(2):
            try:
                expect(self.page).to_have_url(_CATEGORY_URL, timeout=10_000)
                expect(ready.first).to_be_visible(timeout=45_000)
                expect(self.product_links.first).to_be_attached(timeout=45_000)
                return
            except Exception:
                if attempt == 1:
                    raise
                self.page.reload(wait_until="domcontentloaded")
                self.dismiss_overlays()

    def sort_by_most_expensive(self) -> None:
        self.dismiss_overlays()
        self.page.keyboard.press("Escape")
        expect(self.page).to_have_url(_CATEGORY_URL)
        expect(self.most_expensive_sort).to_be_visible()
        self.most_expensive_sort.click()
        expect(self.page).to_have_url(re.compile(r"sort=", re.IGNORECASE), timeout=30_000)
        expect(self.page).to_have_url(_CATEGORY_URL)
        expect(self.product_links.first).to_be_visible(timeout=60_000)

    def open_first_product(self) -> None:
        self.dismiss_overlays()
        self.page.keyboard.press("Escape")
        expect(self.page).to_have_url(_CATEGORY_URL)

        product = self._first_visible_product()
        expect(product).to_be_visible()
        href = product.get_attribute("href")
        if not href:
            raise AssertionError("Laptop product card has no href")

        # goto is more reliable than click when ads/overlays steal the pointer
        self.goto(href)
        expect(self.page).to_have_url(re.compile(r"/product/"), timeout=30_000)
        expect(self.page.locator("h1").first).to_contain_text(_LAPTOP_TEXT)

    def _first_visible_product(self) -> Locator:
        for i in range(self.product_links.count()):
            link = self.product_links.nth(i)
            if self.is_visible(link):
                return link
        return self.product_links.first
