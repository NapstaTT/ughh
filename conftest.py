import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


def pytest_addoption(parser):
    parser.addoption(
        "--language",
        action="store",
        default="en",
        help="Language for browser locale, e.g. es, fr, ru"
    )
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run: chrome or firefox"
    )


@pytest.fixture(scope="function")
def browser(request):
    language = request.config.getoption("--language")
    browser_name = request.config.getoption("--browser")

    if browser_name == "firefox":
        options = FirefoxOptions()
        options.set_preference("intl.accept_languages", language)
        driver = webdriver.Firefox(options=options)
    else:
        options = ChromeOptions()
        options.add_argument(f"--lang={language}")
        options.add_experimental_option(
            "prefs", {"intl.accept_languages": f"{language},en"}
        )
        driver = webdriver.Chrome(options=options)

    yield driver
    driver.quit()