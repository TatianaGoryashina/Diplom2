from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import allure
from conftest import url_mane_page, url_online_cinema
from conftest import url_movies_1, url_movie_ticket


@allure.epic("Тестирование UI Кинопоиска")
@allure.severity("blocker")
@allure.title("Тестирование кнопки 'Онлайн кинотеатр'")
def test_open_online_cinema(driver):
    with allure.step("Открыть главную страницу"):
        driver.get(url_mane_page)
    with allure.step("Найти кнопку онлайн-кинотеатра и кликнуть"):
        driver.find_element(By.CSS_SELECTOR, '[data-tid="acc26a70"]').click()
    with allure.step("Проверить совпадение адреса,"
                     " полученного при нажатии на кнопку и"
                     " адреса онлайн-кинотеатра"):
        current_url = driver.current_url
        assert current_url == url_online_cinema, (
            f'Expected URL: {url_online_cinema}, but got: {current_url}'
        )


@allure.epic("Тестирование UI Кинопоиска")
@allure.severity("blocker")
@allure.title("Тестирование возвращения на главную "
              "страницу при нажатии на логотип")
def test_return_to_main_page(driver):
    with allure.step("Открыть страницу онлайн-кинотеатра"):
        driver.get(url_online_cinema)
    with allure.step("Найти логотип и кликнуть"):
        driver.find_element(By.CSS_SELECTOR,
                            '[aria-label="Кинопоиск"]').click()
    with allure.step("Проверить совпадение адреса"
                     " полученного при нажатии на кнопку и главной страницы"):
        current_url = driver.current_url
        assert current_url == url_mane_page, (
            f'Expected URL: {url_mane_page}, but got: {"current_url"}'
        )

# не понимаю, что не так
@allure.epic("Тестирование UI Кинопоиска")
@allure.severity("blocker")
@allure.title("Успешный поиск по названию")
def test_search_string(driver):
    with allure.step("Открыть главную страницу"):
        driver.get(url_mane_page)
    with allure.step("Найти строку поиска"):
        search_string = driver.find_element(
            By.CSS_SELECTOR, '[aria-label="Фильмы, сериалы, персоны"]'
            )
    with allure.step("Ввести название фильма и нажать enter"):
        search_string.send_keys("Мстители")
        search_string.send_keys(Keys.ENTER)
    with allure.step("Найти поле результат"):
        result = driver.find_element(By.CLASS_NAME, "search_results_topText")
        text = result.text
    with allure.step("Сравнить результат с запросом"):
        title = text.split('поиск:')[1].split('•')[0].strip()
        assert title == 'Мстители'


@allure.epic("Тестирование UI Кинопоиска")
@allure.severity("blocker")
@allure.title("Тестирование кнопки фильмы")
def test_movies_button(driver):
    with allure.step("Открыть главную страницу"):
        driver.get(url_mane_page)
    with allure.step("Найти кнопку 'фильмы' и кликнуть"):
        driver.find_element(
            By.CSS_SELECTOR, '[href="/lists/categories/movies/1/"]'
            ).click()
    with allure.step("Сравнить фактический адрес с ожидаемым адресом"):
        current_url = driver.current_url
        assert current_url == url_movies_1, (
            f'Expected URL: {url_movies_1}, but got: {current_url}'
        )


@allure.epic("Тестирование UI Кинопоиска")
@allure.severity("blocker")
@allure.title("Тестирование кнопки 'Билеты в кино")
def test_movie_ticket_button(driver):
    with allure.step("Открыть главную страницу"):
        driver.get(url_mane_page)
    with allure.step("Найти 'кнопку билеты в кино' и кликнуть"):
        driver.find_element(
            By.CSS_SELECTOR,
            '[href="/lists/movies/movies-in-cinema'
            '/?utm_source=kinopoisk&utm_term=webbutton"]'
                        ).click()
    with allure.step("Сравнить фактический адрес с ожидаемым адресом"):
        current_url = driver.current_url
        assert current_url == url_movie_ticket, (
            f'Expected URL: {url_movie_ticket}, but got: {current_url}'
        )
