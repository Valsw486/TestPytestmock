import pytest
from cat_api import get_random_cat_image


def test_successful_request_returns_image_url(mocker):
    """
    Проверяет, что функция возвращает правильный URL при успешном запросе.
    """
    # Мокируем requests.get
    mock_get = mocker.patch('cat_api.requests.get')

    # Создаем мок успешного ответа
    mock_response = mocker.Mock()
    mock_response.ok = True
    mock_response.json.return_value = [
        {
            "id": "abc123",
            "url": "https://cdn2.thecatapi.com/images/abc123.jpg",
            "width": 640,
            "height": 480
        }
    ]
    mock_get.return_value = mock_response

    # Вызываем тестируемую функцию
    image_url = get_random_cat_image()

    # Проверяем результаты
    assert image_url == "https://cdn2.thecatapi.com/images/abc123.jpg"
    mock_get.assert_called_once_with("https://api.thecatapi.com/v1/images/search")


def test_failed_request_returns_none(mocker):
    """
    Проверяет, что функция возвращает None при неуспешном запросе (статус код 404).
    """
    # Мокируем requests.get
    mock_get = mocker.patch('cat_api.requests.get')

    # Создаем мок ответа с ошибкой 404
    mock_response = mocker.Mock()
    mock_response.ok = False  # Статус код не в диапазоне 200-399
    mock_get.return_value = mock_response

    # Вызываем тестируемую функцию
    image_url = get_random_cat_image()

    # Проверяем, что функция вернула None
    assert image_url is None
    mock_get.assert_called_once_with("https://api.thecatapi.com/v1/images/search")
