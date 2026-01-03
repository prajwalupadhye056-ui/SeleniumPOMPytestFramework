import time

from pages.login_Page import LoginPage


def test_login(driver,base_url,credentials):
    login = LoginPage(driver)
    login.load(base_url)
    login.login(credentials["username"],credentials["password"])
    time.sleep(5)

    assert "wrong url" in driver.current_url,"Login Failed -URL does not Match"

