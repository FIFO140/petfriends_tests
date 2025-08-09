import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)  # Неявное ожидание
    yield driver
    driver.quit()

def test_all_pets_cards_have_photo_name_age(driver):
    driver.get("https://petfriends.skillfactory.ru/all_pets")

    images = driver.find_elements(By.CSS_SELECTOR, ".card-deck .card-img-top")
    names = driver.find_elements(By.CSS_SELECTOR, ".card-deck .card-title")
    descriptions = driver.find_elements(By.CSS_SELECTOR, ".card-deck .card-text")

    for i in range(len(names)):
        assert images[i].get_attribute("src") != "", "Фото отсутствует"
        assert names[i].text != "", "Имя отсутствует"
        assert descriptions[i].text != "", "Описание отсутствует"
        assert ", " in descriptions[i].text, "Описание должно содержать вид и возраст"
        parts = descriptions[i].text.split(", ")
        assert len(parts[1]) > 0, "Возраст не указан"
