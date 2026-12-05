from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.CSS_SELECTOR, '[data-test="username"]').send_keys("standard_user")
    driver.find_element(By.XPATH, '//input[@id="password"]').send_keys("secret_sauce")
    driver.find_element(By.CSS_SELECTOR, " .submit-button").click()

    assert "inventory.html" in driver.current_url

finally:
    driver.quit()