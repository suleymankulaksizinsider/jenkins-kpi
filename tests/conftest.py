import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from constants.home_page_locator import BASE_URL

@pytest.fixture(params=["chrome", "firefox"])
def setup(request):
    browser = request.param

    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--disable-notifications")
        options.add_argument("--incognito")
        options.add_argument("--disable-save-password-bubble")
        options.add_argument("--disable-infobars")
        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = FirefoxOptions()
        options.headless = False  # GUI görmek istiyorsan False bırak
        # doğru geckodriver path
        service = FirefoxService(executable_path="/opt/homebrew/bin/geckodriver")
        driver = webdriver.Firefox(service=service, options=options)

    driver.maximize_window()
    driver.get(BASE_URL)

    request.cls.driver = driver

    yield driver
    driver.quit()