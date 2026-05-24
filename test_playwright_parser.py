from kwork_parser import KworkParser
import logging

logging.basicConfig(level=logging.INFO)

print("Инициализация парсера...")
parser = KworkParser()

print("\nПолучение проектов...")
projects = parser.get_projects(max_pages=1)

print(f"\nНайдено проектов: {len(projects)}")

if projects:
    print("\nПримеры проектов:")
    for i, project in enumerate(projects[:3], 1):
        print(f"\n--- Проект {i} ---")
        print(f"Название: {project['title']}")
        print(f"Цена: {project['price']} руб")
        print(f"Категория: {project['category']}")
        print(f"Откликов: {project.get('responses_count', 0)}")
        print(f"Ссылка: {project['link']}")
else:
    print("Проекты не найдены")

print("\nЗакрытие браузера...")
del parser
