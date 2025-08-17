import requests
from conftest import url_random_title, url_with_title
from conftest import url_with_date, url_with_additional, url_with_id
from conftest import headers
import allure


@allure.epic("Тестирование API Кинопоиска")
@allure.severity("blocker")
@allure.title("Тестирование получения рандомного тайтла")
def test_random_title():
    with allure.step("Отправить запрос"):
        resp = requests.get(url_random_title, headers=headers)
        data = resp.json()
    with allure.step("проверить, что ответ не None"):
        assert data is not None
        assert resp.status_code == 200


@allure.epic("Тестирование API Кинопоиска")
@allure.severity("blocker")
@allure.title("Тестирование поиска по названию фильма")
def test_search_by_title():
    with allure.step("Отправить запрос"):
        resp = requests.get(url_with_title, headers=headers)
        data = resp.json()
    with allure.step("проверить, что ответ не None"):
        assert resp.status_code == 200
        assert data["docs"]
    with allure.step("проверить, что название полученного в ответе"):
        first_movie = data["docs"][0]
        assert first_movie["name"] == "Мстители"


@allure.epic("Тестирование API Кинопоиска")
@allure.severity("blocker")
@allure.title("Тестирование поиска по невалидной дате")
def test_search_by_invalid_date():
    with allure.step("Отправить запрос"):
        resp = requests.get(url_with_date, headers=headers)
    with allure.step("проверить, что результат не найден"):
        assert resp.status_code == 400


@allure.epic("Тестирование API Кинопоиска")
@allure.severity("blocker")
@allure.title("Тестирование поиска с дополнительными параметрами")
def test_search_with_additional():
    with allure.step("Отправить запрос"):
        resp = requests.get(url_with_additional, headers=headers)
        data = resp.json()
    with allure.step("проверить, что ответ не None"):
        assert resp.status_code == 200
        assert data["docs"][0]["name"]


@allure.epic("Тестирование API Кинопоиска")
@allure.severity("blocker")
@allure.title("Тестирование поиска по ID")
def test_search_by_id():
    with allure.step("Отправить запрос"):
        resp = requests.get(url_with_id, headers=headers)
        data = resp.json()
    with allure.step("проверить, что ответ не None"):
        assert resp.status_code == 200
        assert data is not None
    with allure.step("проверить, что id ответа совпадает с id запроса"):
        assert data["id"] == 666
