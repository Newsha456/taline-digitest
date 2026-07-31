# DigiKala E2E

Playwright + Python smoke tests for digikala.com  
(home > laptop category > sort by highest price > PDP cart > cleanup).

# Requirements

- Python 3.12+

# Quick Start
Just run this in the CLI

```bash
git clone https://github.com/Newsha456/taline-digitest.git && cd taline-digitest && chmod +x setup.sh && ./setup.sh
```

# Manual Setup

# Installation

```bash
cd digi-playtest
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```


```bash
pip install -r requirements.txt
playwright install chromium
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
