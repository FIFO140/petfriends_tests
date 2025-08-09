import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_my_pets_table(driver):
    driver.get("https://petfriends.skillfactory.ru/my_pets")
    
    wait = WebDriverWait(driver, 10)
    pet_table = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#all_my_pets")))

    rows = pet_table.find_elements(By.TAG_NAME, "tr")

    for row in rows[1:]:  # пропускаем заголовок
        cells = row.find_elements(By.TAG_NAME, "td")
        assert cells[0].text != "", "Имя питомца пустое"
        assert cells[1].text != "", "Порода питомца пустая"
        assert cells[2].text != "", "Возраст питомца пустой"
