from selenium import webdriver

# 1. Инициализируем драйвер (Selenium Manager сам подтянет нужный chromedriver)
driver = webdriver.Chrome()

try:
    # 2. Открываем тренировочный сайт
    driver.get("https://www.saucedemo.com/")

    # 3. Разворачиваем окно на весь экран
    driver.maximize_window()

    # 4. Получаем заголовок вкладки и текущий URL
    page_title = driver.title
    current_url = driver.current_url

    print(f"Заголовок страницы: {page_title}")
    print(f"Текущий URL: {current_url}")

    # 5. Простейшая проверка (утверждение)
    assert "Swag Labs" in page_title, f"Ожидали 'Swag Labs', но получили '{page_title}'"
    print("Тест пройден успешно!")

finally:
    # 6. Обязательно закрываем браузер и завершаем процесс драйвера
    driver.quit()