import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from response_generator import ResponseGenerator
from kwork_parser import KworkParser

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class KworkMonitorBot:
    def __init__(self):
        self.bot = Bot(token=TELEGRAM_BOT_TOKEN)
        self.dp = Dispatcher()
        self.parser = KworkParser()
        self.response_generator = ResponseGenerator()
        self.seen_projects = set()
        
        # Регистрируем handlers
        self._register_handlers()
    
    def _register_handlers(self):
        """Регистрирует обработчики команд"""
        self.dp.message(Command("start"))(self.cmd_start)
        self.dp.message(Command("check"))(self.cmd_check)
        self.dp.message(Command("help"))(self.cmd_help)
    
    async def cmd_start(self, message: Message):
        """Обработка команды /start"""
        keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="/check")],
                [KeyboardButton(text="/all")],
                [KeyboardButton(text="/help")],
            ],
            resize_keyboard=True
        )
        await message.answer(
            "👋 Привет! Я бот для мониторинга проектов на Kwork.\n\n"
            "Доступные команды:\n"
            "/check - Проверить новые проекты\n"
            "/all - Показать все текущие проекты\n"
            "/help - Справка\n\n"
            f"📢 Уведомления отправляются в канал: {TELEGRAM_CHAT_ID}",
            reply_markup=keyboard
        )
    
    async def cmd_check(self, message: Message):
        """Обработка команды /check"""
        await message.answer("🔍 Проверяю новые проекты...")
        
        try:
            projects = await self.parser.get_projects(max_pages=2)
            new_projects = self._filter_new_projects(projects)
            
            if not new_projects:
                await message.answer("✅ Новых проектов не найдено.")
                await self.bot.send_message(
                    chat_id=TELEGRAM_CHAT_ID if TELEGRAM_CHAT_ID.startswith('@') else int(TELEGRAM_CHAT_ID),
                    text="✅ Новых проектов не найдено."
                )
                return
            
            await message.answer(f"📊 Найдено {len(new_projects)} новых проектов. Отправляю в канал...")
            
            for project in new_projects:
                notification = self.response_generator.generate_notification(project)
                await self.bot.send_message(
                    chat_id=TELEGRAM_CHAT_ID if TELEGRAM_CHAT_ID.startswith('@') else int(TELEGRAM_CHAT_ID),
                    text=notification,
                    parse_mode="Markdown"
                )
                self.seen_projects.add(project['id'])
            
            await message.answer(f"✅ Отправлено {len(new_projects)} проектов в канал!")
            
        except Exception as e:
            logger.error(f"Ошибка при проверке проектов: {e}")
            import traceback
            traceback.print_exc()
            await message.answer(f"❌ Произошла ошибка: {e}")
    
    async def cmd_all(self, message: Message):
        """Обработка команды /all - показать все проекты"""
        await message.answer("🔍 Проверяю все текущие проекты...")
        
        try:
            projects = await self.parser.get_projects(max_pages=2)
            
            if not projects:
                await message.answer("✅ Проекты не найдены на Kwork.")
                return
            
            await message.answer(f"📊 Найдено проектов: {len(projects)}. Отправляю в канал...")
            
            for i, project in enumerate(projects[:5], 1):
                notification = self.response_generator.generate_notification(project)
                await self.bot.send_message(
                    chat_id=TELEGRAM_CHAT_ID if TELEGRAM_CHAT_ID.startswith('@') else int(TELEGRAM_CHAT_ID),
                    text=notification,
                    parse_mode="Markdown"
                )
            
            if len(projects) > 5:
                await self.bot.send_message(
                    chat_id=TELEGRAM_CHAT_ID if TELEGRAM_CHAT_ID.startswith('@') else int(TELEGRAM_CHAT_ID),
                    text=f"... и еще {len(projects) - 5} проектов"
                )
            
            await message.answer(f"✅ Отправлено {min(5, len(projects))} проектов в канал!")
            
        except Exception as e:
            logger.error(f"Ошибка при проверке проектов: {e}")
            import traceback
            traceback.print_exc()
            await message.answer(f"❌ Произошла ошибка: {e}")
    
    async def cmd_help(self, message: Message):
        """Обработка команды /help"""
        keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="/check")],
                [KeyboardButton(text="/all")],
                [KeyboardButton(text="/help")],
            ],
            resize_keyboard=True
        )
        await message.answer(
            "📖 **Справка**\n\n"
            "Команды:\n"
            "/start - Запустить бота\n"
            "/check - Проверить новые проекты\n"
            "/all - Показать все текущие проекты\n"
            "/help - Эта справка\n\n"
            "Бот автоматически проверяет новые проекты каждые 5 минут и присылает уведомления.",
            reply_markup=keyboard,
            parse_mode="Markdown"
        )
    
    def _filter_new_projects(self, projects: list) -> list:
        """Фильтрует только новые проекты"""
        return [p for p in projects if p['id'] not in self.seen_projects]
    
    async def send_notification(self, project: dict):
        """Отправляет уведомление о новом проекте в канал"""
        try:
            notification = self.response_generator.generate_notification(project)
            
            # Если chat_id начинается с @, это username канала
            chat_id = TELEGRAM_CHAT_ID
            if chat_id.startswith('@'):
                # Оставляем как есть для username
                pass
            else:
                # Преобразуем в int для числового ID
                chat_id = int(chat_id)
            
            await self.bot.send_message(
                chat_id=chat_id,
                text=notification,
                parse_mode="Markdown"
            )
            self.seen_projects.add(project['id'])
            logger.info(f"Отправлено уведомление о проекте: {project['title']} в {TELEGRAM_CHAT_ID}")
        except Exception as e:
            logger.error(f"Ошибка при отправке уведомления: {e}")
    
    async def start(self):
        """Запускает бота"""
        logger.info("Запуск бота...")
        await self.dp.start_polling(self.bot)
    
    async def stop(self):
        """Останавливает бота"""
        await self.parser.close()
        await self.bot.session.close()
