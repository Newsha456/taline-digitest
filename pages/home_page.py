from __future__ import annotations

import re

from playwright.sync_api import Page, expect

from config.settings import LAPTOP_CATEGORY_PATH
from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.search_box = page.locator('input[name="search-input"]').first
        self.categories_button = page.get_by_text("دسته‌بندی کالاها").first
        self.all_laptops_link = (
            page.locator(f'a[href="{LAPTOP_CATEGORY_PATH}"]')
            .filter(has_text=re.compile(r"همه محصولات لپ[\u200c\s]*تاپ"))
            .first
        )

    def open(self) -> None:
        self.goto("/")
        self.dismiss_overlays()
        self.wait_for_dom_ready()
        expect(self.search_box).to_be_visible(timeout=60_000)

    def expect_loaded(self) -> None:
        expect(self.search_box).to_be_visible()
        expect(self.categories_button).to_be_visible()
        expect(self.page).to_have_title(re.compile(r".+"))

    def open_laptop_category(self) -> None:
        self.dismiss_overlays()
        self.categories_button.click()

        laptop_item = self.page.get_by_text(re.compile(r"^لپ[\u200c\s]*تاپ$")).first
        if self.is_visible(laptop_item):
            laptop_item.hover(force=True)

        if self.is_visible(self.all_laptops_link):
            self.all_laptops_link.click()
        else:
            self.goto(LAPTOP_CATEGORY_PATH)

        expect(self.page).to_have_url(
            re.compile(r"category-notebook|notebook-netbook-ultrabook", re.IGNORECASE),
            timeout=60_000,
        )
        self.page.keyboard.press("Escape")
        self.dismiss_overlays()

        # DigiKala sometimes keeps the category URL but renders an empty home shell
        plp_ready = (
            self.page.get_by_text("گران‌ترین", exact=True)
            .or_(self.page.get_by_text(re.compile(r"مرتب[\u200c\s]*سازی")))
            .first
        )
        try:
            expect(plp_ready).to_be_visible(timeout=20_000)
        except AssertionError:
            self.goto(LAPTOP_CATEGORY_PATH)
            self.dismiss_overlays()
            expect(plp_ready).to_be_visible(timeout=45_000)
