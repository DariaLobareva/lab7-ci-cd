from pages.yandex_form_page import YandexFormPage


def test_page_opens(driver):
    page = YandexFormPage(driver).open()
    assert page.get_title() == "Форма обратной связи"


def test_successful_submit(driver):
    page = YandexFormPage(driver).open()
    page.fill("Иван", "ivan@mail.ru", "Привет").submit()
    assert "Спасибо, Иван" in page.get_result()


def test_empty_name(driver):
    page = YandexFormPage(driver).open()
    page.fill("", "ivan@mail.ru", "Привет").submit()
    assert page.get_result() == "Ошибка: заполните имя"


def test_wrong_email(driver):
    page = YandexFormPage(driver).open()
    page.fill("Иван", "ivan.mail.ru", "Привет").submit()
    assert page.get_result() == "Ошибка: неверный email"
