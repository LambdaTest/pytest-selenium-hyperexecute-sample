import pytest
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures('driver')
class TestLink:
    def test_title(self, driver):
        driver.get('https://www.testmuai.com/selenium-playground/todo-app/')
        driver.find_element(By.NAME, "li1").click()
        driver.find_element(By.NAME, "li2").click()

        assert driver.find_element(By.NAME, "li1").is_selected()
        assert driver.find_element(By.NAME, "li2").is_selected()


    def test_item(self, driver):
        driver.get('https://www.testmuai.com/selenium-playground/todo-app/')
        sample_text = "Happy Testing at LambdaTest"
        email_text_field = driver.find_element(By.ID, "sampletodotext")
        email_text_field.send_keys(sample_text)

        driver.find_element(By.ID, "addbutton").click()

        added = driver.find_element(By.XPATH, "//input[@name='li6']/following-sibling::span")
        assert added.text == sample_text
