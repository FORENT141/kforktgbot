import asyncio
import signal
import sys
from telegram_bot import KworkMonitorBot
from scheduler import ProjectScheduler


async def main():
    """Главная функция"""
    bot = KworkMonitorBot()
    scheduler = ProjectScheduler(bot)
    
    # Запускаем планировщик
    scheduler.start()
    
    # Обработка сигналов для корректного завершения
    def signal_handler(sig, frame):
        print("\nЗавершение работы...")
        scheduler.shutdown()
        asyncio.create_task(bot.stop())
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Запускаем бота
    await bot.start()


if __name__ == "__main__":
    asyncio.run(main())
