from selenium import webdriver
from selenium.webdriver.common.by import By


def test_form_submission():
    driver = webdriver.Chrome()

    # Открыта страница https://httpbin.org/forms/post.

    driver.get("https://httpbin.org/forms/post")

    # Найдите поле ввода с названием custname.

    name_field = driver.find_element(By.NAME, "custname")
    
    #  ввод имени в поле.

    name_field.send_keys("Светлана")

    # Найдена и нажата кнопка Submit.

    submit_btn = driver.find_element(By.XPATH, "//button[text()='Submit']")
    submit_btn.click()
    
    # Проверено изменение URL после нажатия

    assert driver.current_url != "https://httpbin.org/forms/post"

    driver.quit()
    