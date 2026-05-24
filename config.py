import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
CHECK_INTERVAL_MINUTES = int(os.getenv("CHECK_INTERVAL_MINUTES", "5"))

# Если TELEGRAM_CHAT_ID начинается с @, это username канала
# В противном случае это числовой ID (для лички или канала)

# Настройки фильтрации
MIN_PRICE = 500  # Минимальная цена проекта (в рублях)
MAX_RESPONSES = 5  # Максимальное количество откликов (проекты с меньшим количеством будут показаны)
CATEGORIES = [
    "Программирование",
    "Веб-разработка",
    "Мобильные приложения",
    "Боты",
]

# Шаблон отклика
RESPONSE_TEMPLATE = """Здравствуйте!

Я внимательно изучил ваше задание. Готов выполнить качественно и в срок.

Опыт:
- {experience}

Гарантирую:
- Качественный код
- Соблюдение сроков
- Поддержку после сдачи

Цена: {price} руб.

Готов приступить к работе прямо сейчас!"""
