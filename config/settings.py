from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

BASE_URL = os.getenv("BASE_URL", "https://www.digikala.com").rstrip("/")
HEADLESS = os.getenv("HEADLESS", "true").lower() in ("1", "true", "yes")
DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "30000"))
NAVIGATION_TIMEOUT = int(os.getenv("NAVIGATION_TIMEOUT", "60000"))
SLOW_MO = int(os.getenv("SLOW_MO", "0"))

LAPTOP_CATEGORY_PATH = "/search/category-notebook-netbook-ultrabook/"

ARTIFACTS = ROOT / "test-results"
SCREENSHOTS_DIR = ARTIFACTS / "screenshots"
TRACES_DIR = ARTIFACTS / "traces"
VIDEOS_DIR = ARTIFACTS / "videos"

for path in (ARTIFACTS, SCREENSHOTS_DIR, TRACES_DIR, VIDEOS_DIR, ROOT / "reports"):
    path.mkdir(parents=True, exist_ok=True)

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/122.0.0.0 Safari/537.36"
)
