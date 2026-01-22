import pytest
from selene import browser
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(params=["desktop", "mobile"])
def setup_browser(request):
    """Фикстура для настройки и управления браузером Chrome через Selene"""

    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")

    if request.param == "desktop":
        chrome_options.add_argument("--window-size=1920,1080")
    elif request.param == "mobile":
        chrome_options.add_argument("--window-size=390,844")
    else:
        raise ValueError(f"Передан некорректный параметр '{request.param}'")

    driver = webdriver.Chrome(options=chrome_options)

    driver.execute_cdp_cmd(
        "Page.addScriptToEvaluateOnNewDocument",
        {
            "source": """
            window.localStorage.setItem('WELCOME_MODAL_DONT_SHOW', 'true');
        """
        },
    )

    browser.config.driver = driver

    browser.config.base_url = "https://github.com"
    browser.config.timeout = 10
    browser.config.save_page_source_on_failure = False

    return browser, request.param
