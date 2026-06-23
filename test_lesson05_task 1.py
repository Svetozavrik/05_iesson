from selenium import webdriver
from selenium.webdriver.common.by import By


def test_navigation():
    driver = webdriver.Chrome()
  
    # переход на страницу https://httpbin.org/.

    driver.get("https://httpbin.org/")

   #  Найдена и кликнута ссылка "HTML Forms"

    driver.find_element(By.LINK_TEXT, "HTML Form").click()

   #  Проверено изменение URL на /forms/post.

    assert "/form/post" in driver.current_url == "https://httpbin.org/"

   #  Реализован возврат на главную страницу через driver.back()

    driver.back()

    #  Проверен исходный URL после возврата.

    assert driver.current_url == "https://httpbin.org/"

  
    driver.quit()
