from __future__ import annotations

import re

from pages.base_page import BasePage


class LoginPage(BasePage):
    def is_login_required(self) -> bool:
        return bool(re.search(r"login|users/login", self.page.url, re.IGNORECASE))
