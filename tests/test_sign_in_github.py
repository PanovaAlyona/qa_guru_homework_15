import pytest
from selene import have


@pytest.mark.parametrize(
    "browser_desktop_and_mobile",
    [(1920, 1080), (1270, 500)],
    indirect=True,
    ids=["1920*1080", "1270*500"],
)
def test_parametrize_window_general_fixture_desktop(
    browser_desktop_and_mobile,
):
    browser = browser_desktop_and_mobile
    browser.open("https://github.com")
    browser.element(".HeaderMenu-link--sign-in").click()


@pytest.mark.parametrize(
    "browser_desktop_and_mobile",
    [(390, 844), (430, 932)],
    indirect=True,
    ids=["390*844", "430*932"],
)
def test_parametrize_window_general_fixture_mobile(browser_desktop_and_mobile):
    browser = browser_desktop_and_mobile
    browser.open("https://github.com")
    browser.all(".HeaderMenu-button").element_by(have.text("Sign in")).click()
