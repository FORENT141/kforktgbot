import requests
import json

# Попробуем найти API Kwork
url = "https://kwork.ru/projects"

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
    'Referer': 'https://kwork.ru/',
    'Origin': 'https://kwork.ru',
}

# Попробуем API эндпоинт
api_urls = [
    "https://kwork.ru/api/projects",
    "https://kwork.ru/api/v2/projects",
    "https://kwork.ru/api/wants",
    "https://kwork.ru/api/v2/wants",
]

for api_url in api_urls:
    print(f"Пробую: {api_url}")
    try:
        response = requests.get(api_url, headers=headers, timeout=10)
        print(f"Статус: {response.status_code}")
        if response.status_code == 200:
            print(f"Content-Type: {response.headers.get('Content-Type')}")
            print(f"Ответ: {response.text[:500]}")
            break
    except Exception as e:
        print(f"Ошибка: {e}")
    print()

# Попробуем с параметрами
print("\nПробую с параметрами:")
params = {
    'limit': 20,
    'page': 1,
}

for api_url in api_urls[:2]:
    print(f"Пробую: {api_url} с параметрами")
    try:
        response = requests.get(api_url, headers=headers, params=params, timeout=10)
        print(f"Статус: {response.status_code}")
        if response.status_code == 200:
            print(f"Content-Type: {response.headers.get('Content-Type')}")
            try:
                data = response.json()
                print(f"JSON ответ: {json.dumps(data, indent=2)[:500]}")
                break
            except:
                print(f"Текст ответа: {response.text[:500]}")
    except Exception as e:
        print(f"Ошибка: {e}")
    print()
