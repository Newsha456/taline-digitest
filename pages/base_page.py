from __future__ import annotations

import re

from playwright.sync_api import Locator, Page, expect

from config.settings import BASE_URL, DEFAULT_TIMEOUT


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.page.set_default_timeout(DEFAULT_TIMEOUT)

    def goto(self, path: str = "/") -> None:
        url = path if path.startswith("http") else f"{BASE_URL}{path}"
        self.page.goto(url, wait_until="domcontentloaded")

    def dismiss_overlays(self) -> None:
        for _ in range(3):
            modal = self.page.locator('[role="dialog"][aria-modal="true"]')
            if modal.count() == 0 or not modal.first.is_visible():
                break

            close = modal.first.get_by_role(
                "button",
                name=re.compile(r"بستن|بستن پنجره|×", re.IGNORECASE),
            )
            if close.count() > 0:
                close.first.click()
            else:
                self.page.keyboard.press("Escape")
            self.page.locator("body").wait_for(state="visible")

        for pattern in (
            r"^بستن$",
            r"متوجه شدم",
            r"انصراف",
            r"پذیرش|تایید کوکی|قبول",
        ):
            button = self.page.get_by_role("button", name=re.compile(pattern, re.IGNORECASE))
            if button.count() == 0:
                continue
            try:
                if button.first.is_visible():
                    button.first.click()
            except Exception:
                pass

    def wait_for_dom_ready(self) -> None:
        expect(self.page.locator("body")).to_be_visible()

    @staticmethod
    def is_visible(locator: Locator) -> bool:
        try:
            return locator.is_visible()
        except Exception:
            return False
