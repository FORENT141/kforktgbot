# Развертывание Kwork Monitor Bot на GitHub Codespaces

## Инструкция по развертыванию

### 1. Создание репозитория на GitHub

1. Зайди на https://github.com и создай новый репозиторий
2. Назови его `kwork-monitor-bot`
3. Сделай его публичным или приватным (как хочешь)
4. Не создавай README, .gitignore и лицензию (они уже есть)

### 2. Загрузка кода в GitHub

**Вариант 1: Через GitHub CLI (если установлен)**
```bash
gh repo create kwork-monitor-bot --public --source=.
git add .
git commit -m "Initial commit"
git push -u origin main
```

**Вариант 2: Через Git**
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/ТВОЙ_USERNAME/kwork-monitor-bot.git
git push -u origin main
```

### 3. Настройка Secrets в GitHub

1. Открой репозиторий на GitHub
2. Перейди в Settings → Secrets and variables → Actions
3. Добавь следующие секреты (New repository secret):

**Секреты:**
- `TELEGRAM_BOT_TOKEN` - твой токен бота от @BotFather
- `TELEGRAM_CHAT_ID` - ID канала (@kworkmefo)
- `CHECK_INTERVAL_MINUTES` - интервал проверки (5)

### 4. Запуск в Codespaces

**Вариант A: Интерактивный Codespaces (для тестирования)**

1. На странице репозитория нажми "Code" → "Codespaces"
2. Нажми "Create codespace on main"
3. Подожди 1-2 минуты пока создастся окружение
4. В терминале запусти:
```bash
python main.py
```

**Вариант B: GitHub Actions (для постоянной работы)**

1. Перейди в раздел "Actions" в репозитории
2. Найди workflow "Kwork Monitor Bot"
3. Нажми "Run workflow" → "Run workflow"
4. Бот запустится и будет работать

### 5. Ограничения GitHub Codespaces

**Бесплатный план:**
- 60 часов в месяц для личных аккаунтов
- 2 ядра CPU, 8 GB RAM
- Автоматическое выключение через 30 минут бездействия

**Для постоянной работы лучше использовать GitHub Actions:**
- 2000 минут бесплатных в месяц
- Автоматический перезапуск при ошибках
- Работает 24/7

### 6. Мониторинг

**Проверка логов:**
- GitHub Actions: Actions → Kwork Monitor Bot → Последний запуск
- Codespaces: Открой терминал в Codespaces

**Остановка бота:**
- GitHub Actions: Отмени workflow в Actions
- Codespaces: Ctrl+C в терминале или закрой Codespace

### Преимущества GitHub Codespaces

✅ Бесплатно (60 часов/месяц)
✅ Не нужна кредитная карта
✅ Мощное окружение (2 ядра, 8 GB RAM)
✅ Предустановленный Python
✅ Интеграция с GitHub
✅ Автоматическая установка зависимостей

### Недостатки

❌ Ограничение по времени (60 часов/месяц)
❌ Автоматическое выключение при бездействии
❌ Для 24/7 работы нужен GitHub Actions (2000 минут/месяц)

### Альтернатива: GitHub Actions для 24/7

Если нужно чтобы бот работал постоянно, лучше использовать GitHub Actions вместо Codespaces. Workflow уже настроен в `.github/workflows/bot.yml`.

Для этого:
1. Загрузи код в GitHub
2. Настрой Secrets
3. Запусти workflow через Actions → Run workflow
