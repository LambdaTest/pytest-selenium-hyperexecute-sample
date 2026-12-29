import pytest
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

TODO_URL = 'https://www.testmuai.com/selenium-playground/todo-app/'


def open_todo_app(driver):
    # The page is server-rendered: clicks and typing done before React hydrates it are discarded.
    driver.get(TODO_URL)
    # Hydration runs in document order, so wait for every element the tests use.
    WebDriverWait(driver, 30, ignored_exceptions=[StaleElementReferenceException]).until(
        lambda d: all(
            d.execute_script("return Object.keys(arguments[0]).some(k => k.startsWith('__reactProps'))", element)
            for element in [d.find_element(By.NAME, "li1"), d.find_element(By.NAME, "li2"),
                            d.find_element(By.ID, "sampletodotext"), d.find_element(By.ID, "addbutton")]))


@pytest.mark.usefixtures('driver')
class TestLink:
    def test_title(self, driver):
        open_todo_app(driver)
        driver.find_element(By.NAME, "li1").click()
        driver.find_element(By.NAME, "li2").click()

        assert driver.find_element(By.NAME, "li1").is_selected()
        assert driver.find_element(By.NAME, "li2").is_selected()


    def test_item(self, driver):
        open_todo_app(driver)
        sample_text = "Happy Testing at LambdaTest"
        email_text_field = driver.find_element(By.ID, "sampletodotext")
        email_text_field.send_keys(sample_text)

        driver.find_element(By.ID, "addbutton").click()

        added = driver.find_element(By.XPATH, "//input[@name='li6']/following-sibling::span")
        # New items fade in from opacity 0, where Selenium reports their text as empty.
        WebDriverWait(driver, 10).until(EC.visibility_of(added))
        assert added.text == sample_text
