import os.path
import time

import pytest
from selenium import webdriver

@pytest.fixture(autouse=True)
def setup(request,browser,_url):
    global driver
    headless = request.config.getoption("--headless")
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Edge(options=options)
    else:
        raise ValueError("Please enter a valid browser: chrome, firefox or edge")
    if not headless:
        driver.maximize_window()
    driver.get(_url)
    request.cls.driver = driver
    yield
    driver.quit()

def pytest_addoption(parser):
    parser.addoption("--browser", default="chrome")
    parser.addoption("--url", default="https://www.yatra.com")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run the browser without a visible window (for CI)")

@pytest.fixture(autouse=True)
def browser(request):
    return request.config.getoption("--browser")

@pytest.fixture(autouse=True)
def _url(request):
    return request.config.getoption("--url")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report,"extra",[])
    if report.when == "call":
        #always add url to report
        extra.append(pytest_html.extras.url("https://www.yatra.com"))
        xfail = hasattr(report,"wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            #only add additional html  on failure
            report_directory = os.path.dirname(item.config.option.htmlpath)
            # file_name = str(int(round(time.time()*1000))) + ".png"
            file_name = report.nodeid.replace("::","_") + ".png"
            destination_file = os.path.join(report_directory,file_name)
            driver.save_screenshot(destination_file)
            if file_name:
                html =  ('<div><img src="%s" alt="screenshot" style="width:300px;height:200px" onclick="window.open(this.src)" align="right"/></div>'%file_name)
            extra.append(pytest_html.extras.html(html))
        report.extra = extra

def pytest_html_report_title(report):
    report.title="TestFrameWork Demo Report"