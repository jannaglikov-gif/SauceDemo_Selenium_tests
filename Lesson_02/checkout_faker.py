from selenium import webdriver
from selenium.webdriver.common.by import By
from faker import Faker

fake = Faker()
options = webdriver.ChromeOptions()
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False
})
driver = webdriver.Chrome(options=options)
driver.maximize_window()

try:
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.CSS_SELECTOR, '[data-test="username"]').send_keys("standard_user")
    driver.find_element(By.XPATH, '//input[@id="password"]').send_keys("secret_sauce")
    driver.find_element(By.CSS_SELECTOR, " .submit-button").click()

    driver.find_element(
        By.XPATH,
        "//div[text()='Sauce Labs Bolt T-Shirt']/ancestor::div[@class='inventory_item']//button").click()

    driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()
    print("URL после клика на корзину:", driver.current_url)
    driver.find_element(By.XPATH, "//button[@data-test='checkout']").click()

    driver.find_element(By.CSS_SELECTOR, '[data-test="firstName"]').send_keys(fake.first_name())
    driver.find_element(By.CSS_SELECTOR, '[data-test="lastName"]').send_keys(fake.last_name())
    driver.find_element(By.CSS_SELECTOR, '[data-test="postalCode"]').send_keys(fake.postcode())

    driver.find_element(By.CSS_SELECTOR, '[data-test="continue"]').click()

    title_text = driver.find_element(By.CSS_SELECTOR, ".title").text
    assert title_text == "Checkout: Overview", f"Ожидали 'Checkout: Overview', а получили '{title_text}'"
    print("Заказ успешно оформлен! Урок 2 закрыт на 100% 🚀")

finally:
    driver.quit()