import requests
from bs4 import BeautifulSoup

# Тестовый скрипт для проверки парсера Kwork

url = "https://kwork.ru/projects"

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

print(f"Загрузка: {url}")
response = requests.get(url, headers=headers, timeout=10)
print(f"Статус: {response.status_code}")

soup = BeautifulSoup(response.text, 'lxml')

# Сохраняем HTML для анализа
with open('kwork_page.html', 'w', encoding='utf-8') as f:
    f.write(soup.prettify())
print("HTML сохранен в kwork_page.html")

# Ищем ссылки на проекты - они должны быть там
print("\n=== Поиск ссылок на проекты ===")
links = soup.find_all('a', href=True)
project_links = [l for l in links if '/projects/' in l.get('href', '')]
print(f"Найдено ссылок на проекты: {len(project_links)}")

if project_links:
    print("\nПримеры ссылок:")
    for link in project_links[:5]:
        print(f"  {link.get('href')}")

# Ищем элементы с ценой
print("\n=== Поиск элементов с ценой ===")
price_elements = soup.find_all(text=lambda x: x and '₽' in str(x))
print(f"Найдено элементов с символом рубля: {len(price_elements)}")
if price_elements:
    print("Примеры:")
    for p in price_elements[:5]:
        print(f"  {p.strip()[:100]}")

# Ищем div с определенными классами
print("\n=== Поиск div с классами ===")
all_divs = soup.find_all('div')
class_counts = {}
for d in all_divs:
    classes = d.get('class', [])
    if classes:
        cls_str = ' '.join(classes)
        class_counts[cls_str] = class_counts.get(cls_str, 0) + 1

print("Топ 20 классов div:")
for cls, count in sorted(class_counts.items(), key=lambda x: x[1], reverse=True)[:20]:
    print(f"  {cls}: {count}")

# Ищем элементы с атрибутом data-*
print("\n=== Поиск элементов с data- атрибутами ===")
data_elements = soup.find_all(attrs=lambda x: x and str(x).startswith('data-'))
print(f"Найдено элементов с data- атрибутами: {len(data_elements)}")

# Показываем структуру вокруг ссылок на проекты
if project_links:
    print("\n=== Структура вокруг ссылки на проект ===")
    parent = project_links[0].parent
    for i in range(5):
        if parent:
            print(f"Уровень {i}: {parent.name} - {parent.get('class', [])}")
            parent = parent.parent
