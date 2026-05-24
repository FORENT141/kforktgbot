import asyncio
import logging
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from telegram_bot import KworkMonitorBot
from config import CHECK_INTERVAL_MINUTES, MIN_PRICE, MAX_RESPONSES, CATEGORIES

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ProjectScheduler:
    def __init__(self, bot: KworkMonitorBot):
        self.bot = bot
        self.scheduler = AsyncIOScheduler()
    
    async def check_projects(self):
        """Периодическая проверка новых проектов"""
        logger.info("Запуск проверки проектов...")
        
        try:
            # Получаем проекты
            projects = await self.bot.parser.get_projects(max_pages=3)
            
            # Фильтруем по цене
            filtered_projects = [
                p for p in projects 
                if p['price'] >= MIN_PRICE
            ]
            
            # Фильтруем по количеству откликов
            filtered_projects = [
                p for p in filtered_projects
                if p.get('responses_count', 0) < MAX_RESPONSES
            ]
            
            # Фильтруем по категориям (если указаны)
            if CATEGORIES:
                filtered_projects = [
                    p for p in filtered_projects
                    if any(cat.lower() in p['category'].lower() for cat in CATEGORIES)
                ]
            
            # Отправляем уведомления о новых проектах
            new_projects = self.bot._filter_new_projects(filtered_projects)
            
            for project in new_projects:
                await self.bot.send_notification(project)
            
            if new_projects:
                logger.info(f"Найдено {len(new_projects)} новых проектов")
            else:
                logger.info("Новых проектов не найдено")
                
        except Exception as e:
            logger.error(f"Ошибка при проверке проектов: {e}")
    
    def start(self):
        """Запускает планировщик"""
        self.scheduler.add_job(
            self.check_projects,
            'interval',
            minutes=CHECK_INTERVAL_MINUTES,
            id='check_projects'
        )
        self.scheduler.start()
        logger.info(f"Планировщик запущен. Интервал: {CHECK_INTERVAL_MINUTES} мин.")
    
    async def shutdown(self):
        """Останавливает планировщик"""
        self.scheduler.shutdown()
        await self.bot.parser.close()
    
    def shutdown(self):
        """Останавливает планировщик"""
        self.scheduler.shutdown()
