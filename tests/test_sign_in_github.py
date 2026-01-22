import pytest
from selene import have


def test_desktop_sign_in(setup_browser):
    browser, device = setup_browser
    if device == "mobile":
        pytest.skip("Этот тест только для desktop")
    browser.open("https://github.com")
    browser.element(".HeaderMenu-link--sign-in").click()


def test_mobile_sign_in(setup_browser):
    browser, device = setup_browser
    if device == "desktop":
        pytest.skip("Этот тест только для mobile")
    browser.open("https://github.com")
    browser.all(".HeaderMenu-button").element_by(have.text("Sign in")).click()
    pass
