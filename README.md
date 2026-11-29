# Playwright Python Automation POC

End-to-end UI test automation for [6thstreet.com](https://en-ae.6thstreet.com) built with **Playwright**, **Pytest**, **pytest-bdd** and **Allure** reporting.

## Tech stack

| Tool | Purpose |
|------|---------|
| [Playwright](https://playwright.dev/python/) 1.52 | Browser automation |
| Pytest 8.4 | Test runner and fixtures |
| pytest-bdd 8.1 | Gherkin / BDD scenarios |
| pytest-xdist | Parallel execution |
| pytest-check | Soft assertions |
| allure-pytest | HTML test reports |

## Project structure

```
├── pages/                  # Page Object Model classes (HomePage, LoginPage)
├── tests/
│   ├── feature/            # Gherkin feature files (Login.feature)
│   ├── stepDefinition/     # pytest-bdd step definitions
│   └── scripts/            # Pytest test scripts + conftest.py fixtures
├── utilities/              # Config and helper utilities
├── Playwrightlearning/     # Playwright practice examples
└── pytestlearning/         # Pytest practice examples (fixtures, markers, parametrize)
```

### Test suites (`tests/scripts`)

- `test_user_login_script.py` – registered user sign-in
- `test_guest_user_script.py` – guest user flow
- `test_categories_subcategories_banner.py` – category / sub-category navigation and banners
- `test_pdp_component_script.py` – product detail page components
- `test_plp_flow_script.py` – product listing page (filters, sort, cart) — *placeholders*

## Framework features

- Browser and page fixtures in `conftest.py` (Chrome by default, Firefox supported)
- Auto-navigation to the base URL before each test
- Video recording (`Videos/`) and Playwright tracing (`Traces/Traces.zip`)
- Automatic full-page screenshot on failure, saved to `screenshots/failed/` and attached to Allure

## Setup

Requires Python 3.13+ and Google Chrome.

```bash
git clone https://github.com/shobhitsharma5577/PlaywrightPythonPOC.git
cd PlaywrightPythonPOC

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install playwright pytest pytest-playwright pytest-bdd pytest-xdist pytest-check allure-pytest
playwright install
```

## Running tests

```bash
cd tests/scripts

# Run all tests
pytest

# Run a single file
pytest test_user_login_script.py

# Run with Allure results
pytest --alluredir=allure-results
```

## Reports and debugging

Generate and open the Allure report (requires the [Allure CLI](https://allurereport.org/docs/install/)):

```bash
allure serve allure-results
```

View a recorded trace:

```bash
playwright show-trace Traces/Traces.zip
```
