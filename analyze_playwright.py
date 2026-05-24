from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import logging

logging.basicConfig(level=logging.INFO)

print("Запуск Playwright...")
with sync_playwright() as p:
    browser = p.webkit.launch(headless=True)
    page = browser.new_page()
    page.set_default_timeout(30000)
    
    print("Загрузка страницы...")
    page.goto("https://kwork.ru/projects", wait_until="networkidle")
    
    # Ждем загрузки
    import time
    time.sleep(5)
    
    # Сохраняем HTML
    html = page.content()
    with open('playwright_page.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("HTML сохранен в playwright_page.html")
    
    # Анализируем структуру
    soup = BeautifulSoup(html, 'lxml')
    
    print("\n=== Поиск карточек ===")
    
    # Ищем элементы с class содержащим 'card'
    cards = soup.find_all(class_=lambda x: x and 'card' in str(x).lower())
    print(f"Найдено элементов с 'card' в class: {len(cards)}")
    
    if cards:
        print("\nПримеры классов:")
        for card in cards[:5]:
            print(f"  {card.get('class', [])}")
    
    # Ищем элементы с class содержащим 'want'
    wants = soup.find_all(class_=lambda x: x and 'want' in str(x).lower())
    print(f"\nНайдено элементов с 'want' в class: {len(wants)}")
    
    if wants:
        print("\nПримеры классов:")
        for want in wants[:5]:
            print(f"  {want.get('class', [])}")
    
    # Ищем ссылки на проекты
    links = soup.find_all('a', href=True)
    project_links = [l for l in links if '/projects/' in l.get('href', '')]
    print(f"\nНайдено ссылок на проекты: {len(project_links)}")
    
    if project_links:
        print("\nПримеры ссылок:")
        for link in project_links[:5]:
            print(f"  {link.get('href')}")
            parent = link.parent
            print(f"    Родитель: {parent.name} - {parent.get('class', [])}")
    
    # Показываем основные классы div
    print("\n=== Топ 20 классов div ===")
    all_divs = soup.find_all('div')
    class_counts = {}
    for d in all_divs:
        classes = d.get('class', [])
        if classes:
            cls_str = ' '.join(classes)
            class_counts[cls_str] = class_counts.get(cls_str, 0) + 1
    
    for cls, count in sorted(class_counts.items(), key=lambda x: x[1], reverse=True)[:20]:
        print(f"  {cls}: {count}")
    
    browser.close()
