from env import BROWSER
from selenium import webdriver


def get_driver_builder():
    lookup = {
        "firefox": webdriver.Firefox,
        "chrome": webdriver.Chrome,
        "safari": webdriver.Safari,
    }
    return lookup.get(BROWSER, webdriver.Firefox)
