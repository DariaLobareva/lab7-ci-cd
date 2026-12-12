from pathlib import Path

from selenium.webdriver.common.by import By

FORM_URL = (Path(__file__).parent / "form.html").resolve().as_uri()


class YandexFormPage:
    """Page Object для формы обратной связи (из лабы 6)"""

    NAME = (By.ID, "name")
    EMAIL = (By.ID, "email")
    MESSAGE = (By.ID, "message")
    SUBMIT = (By.ID, "submit")
    RESULT = (By.ID, "result")
    TITLE = (By.ID, "title")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(FORM_URL)
        return self

    def get_title(self):
        return self.driver.find_element(*self.TITLE).text

    def fill(self, name="", email="", message=""):
        self.driver.find_element(*self.NAME).send_keys(name)
        self.driver.find_element(*self.EMAIL).send_keys(email)
        self.driver.find_element(*self.MESSAGE).send_keys(message)
        return self

    def submit(self):
        self.driver.find_element(*self.SUBMIT).click()
        return self

    def get_result(self):
        return self.driver.find_element(*self.RESULT).text
