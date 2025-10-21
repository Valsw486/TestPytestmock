import requests


def get_random_cat_image():
    """
    Делает запрос к TheCatAPI для получения случайного изображения кошки.

    Returns:
        str | None: URL изображения кошки при успешном запросе,
                    None при неуспешном (статус код не 200).
    """
    url = "https://api.thecatapi.com/v1/images/search"
    try:
        response = requests.get(url)
        if response.ok:  # Проверяет, что статус код в диапазоне 200-399
            data = response.json()
            # API возвращает список объектов, берем URL из первого элемента
            return data[0]['url']
        else:
            return None
    except requests.exceptions.RequestException:
        return None
