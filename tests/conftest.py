import pytest
from selene import browser
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def browser_desktop_and_mobile(request):
    """Фикстура для настройки и управления браузером Chrome через Selene"""
    width, height = request.param

    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")

    chrome_options.add_argument(f"--window-size={width},{height}")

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

    yield browser

    # Закрываем браузер после теста
    browser.quit()
