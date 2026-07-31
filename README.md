# DigiKala E2E

Playwright + Python smoke tests for digikala.com  
(home → laptop category → sort by گران‌ترین → PDP → cart → cleanup).

# Requirements

- Python 3.12+

# Installation

```bash
cd digi-playtest
python3 -m venv .venv
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

```bash
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
```

# Run

```bash
pytest
```

Headed:

```bash
HEADLESS=false pytest
```

# Tests

```bash
pytest
pytest tests/test_laptop_cart_smoke.py
pytest -m smoke
```

HTML report: `reports/report.html`  
Failure artifacts: `test-results/`

# Project Structure

```
config/     env + timeouts
pages/      page objects
tests/      pytest specs
conftest.py browser fixtures
```
