# Python Selenium Test Automation Demo

A data-driven UI test automation framework built with **Python, Selenium and pytest**, using the **Page Object Model**. The sample scenarios search for flights on [Yatra](https://www.yatra.com): a one-way search with a "stops" filter check, and a multi-city search.

## Features

- Page Object Model: page classes in `pages/`, reusable waits and scrolling in `base/base_driver.py`
- Data-driven tests (`ddt`) with data from Excel, CSV, JSON or YAML (`testdata/`)
- Cross-browser: Chrome, Firefox and Edge, chosen from the command line
- Headless mode for CI
- Soft assertions (`softest`): one run reports every mismatch
- HTML report (`pytest-html`) with an automatic screenshot on failure
- File logging (`automation.log`)
- `Jenkinsfile` for running the suite in a Jenkins pipeline

## Project structure

```
base/         BaseDriver: common waits, scrolling, frame switching
pages/        Page objects (home page, search results)
testcases/    Tests and conftest.py (browser setup, report hooks)
testdata/     Test data (xlsx, csv, json, yaml)
utilities/    Helpers: data readers, logger, custom assertions
reports/      Generated HTML report and failure screenshots
Jenkinsfile   CI pipeline
```

## Setup

Requires Python 3.9+ and the browser you want to test on.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Selenium 4 downloads the matching browser driver automatically.

## Running the tests

```bash
# Defaults: Chrome, https://www.yatra.com
pytest --html=reports/report.html

# Choose the browser and URL
pytest --browser firefox --url https://www.yatra.com --html=reports/report.html

# Headless (for CI)
pytest --browser chrome --headless --html=reports/report.html --self-contained-html

# Run one test
pytest -k "n_Stops" --html=reports/report.html
```

Open `reports/report.html` to see results. Screenshots of failed tests are saved next to it.

## Test data

Edit `testdata/Test_Data_Yatra.xlsx`: `Sheet1` holds one-way searches (from, to, date, stops) and `Sheet2` holds multi-city searches. Dates use the format `31,January,2025`. CSV, JSON and YAML versions are included, and you can switch data sources by changing the decorator in `testcases/test_search_flights.py`.

## Running in Jenkins

1. Create a Pipeline job pointing at this repo (Pipeline script from SCM).
2. Install the **HTML Publisher** plugin.
3. Make sure the agent has Python 3 and Chrome installed.
4. Build with parameters: choose the browser and URL.

The pipeline installs dependencies in a virtual environment, runs the tests headless, archives the report, screenshots and log, and publishes the HTML report. Test failures mark the build unstable so the report is always available.

## Notes and known limitations

- The tests run against a live public site, so locators can break when the site changes.
- Some locators use auto-generated CSS class names. Stable `data-testid` attributes would be more reliable.
- A few fixed `sleep()` calls remain and should become explicit waits.
- Planned: parallel runs with `pytest-xdist` and retries for flaky tests.
