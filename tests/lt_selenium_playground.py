import pytest
from selenium import webdriver
import sys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
from selenium.webdriver.support.ui import Select

@pytest.mark.usefixtures('driver')
class TestLink:

    @pytest.mark.order(1)
    def test_input_forms(self, driver):
        wait = WebDriverWait(driver, 30)
        driver.get('https://www.testmuai.com/selenium-playground/')

        wait.until(EC.element_to_be_clickable((By.XPATH, "//a[.='Input Form Submit']"))).click()

        # The page is server-rendered: wait until React has attached the submit handler,
        # otherwise submitting just reloads the page.
        WebDriverWait(driver, 30).until(lambda d: d.execute_script(
            "const e = document.querySelector('#seleniumform');"
            "return !!e && Object.keys(e).some(k => k.startsWith('__reactProps'));"))

        URL = driver.current_url
        # Print the current URL, assert if required
        print("Current URL" + URL)

        name = driver.find_element(By.XPATH, "//input[@id='name']")
        name.send_keys("Testing")

        email_address = driver.find_element(By.XPATH, "//input[@id='inputEmail4']")
        email_address.send_keys("testing@testing.com")

        password = driver.find_element(By.XPATH, "//input[@id='inputPassword4']")
        password.send_keys("password")

        company = driver.find_element(By.CSS_SELECTOR, "#company")
        company.send_keys("LambdaTest")

        website = driver.find_element(By.CSS_SELECTOR, "#websitename")
        website.send_keys("https://wwww.lambdatest.com")

        country_dropdown = Select(driver.find_element(By.XPATH, "//select[@name='country']"))
        country_dropdown.select_by_visible_text("United States")

        city = driver.find_element(By.XPATH, "//input[@id='inputCity']")
        city.send_keys("San Jose")

        address1 = driver.find_element(By.CSS_SELECTOR, "[placeholder='Address 1']")
        address1.send_keys("Googleplex, 1600 Amphitheatre Pkwy")

        address2 = driver.find_element(By.CSS_SELECTOR, "[placeholder='Address 2']")
        address2.send_keys(" Mountain View, CA 94043")

        state = driver.find_element(By.CSS_SELECTOR, "#inputState")
        state.send_keys("California")

        zipcode = driver.find_element(By.CSS_SELECTOR, "#inputZip")
        zipcode.send_keys("94088")

        # Click on the Submit button
        submit_button = driver.find_element(By.CSS_SELECTOR, "#seleniumform > div.text-right.mt-20 > button")
        submit_button.click()

        # The success message is in the page but hidden until the form is submitted
        message = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".success-msg"))).text
        assert "Thanks for contacting us, we will get back to you shortly" in message

        print("Input Form Demo complete")
