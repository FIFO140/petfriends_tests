# PetFriends Selenium Tests

## Описание
Два теста для сайта PetFriends:
1. **test_all_pets.py** — проверка карточек питомцев с использованием неявных ожиданий (`implicitly_wait`).
2. **test_my_pets.py** — проверка таблицы питомцев с использованием явных ожиданий (`WebDriverWait`).

## Требования
- Python 3.9+
- Google Chrome
- chromedriver
- Установленные зависимости: `selenium`, `pytest`.

## Установка зависимостей
```bash
pip install selenium pytest
```

## Запуск тестов
```bash
pytest tests/
```

## Авторизация
Перед запуском теста `test_my_pets.py` убедитесь, что вы авторизованы, либо добавьте шаги авторизации в тест.
