import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


base_url = "https://api.kinopoisk.dev/v1.4/"
url_random_title = base_url + "movie/random"
url_with_title = base_url + "movie/search?page=1&limit=10&query=Мстители"
url_with_date = base_url + "movie?page=1&limit=10&year=1800"
url_with_id = base_url + "movie/666"
url_with_additional = (
    base_url +
    "movie?page=1&limit=10&selectFields=name&type=anime"
    "&status=completed&year=2010-2020"
)


headers = {
        "X-API-KEY": "***"
    }


@pytest.fixture
def driver(scope='module'):
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(50)
    driver.maximize_window()
    yield driver
    driver.quit()


url_mane_page = 'https://www.kinopoisk.ru/'
url_online_cinema = 'https://hd.kinopoisk.ru/'
url_movies_1 = 'https://www.kinopoisk.ru/lists/categories/movies/1/'
url_movie_ticket = 'https://www.kinopoisk.ru/lists/movies/movies-in-cinema/?utm_source=kinopoisk&utm_term=webbutton'
