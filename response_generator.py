from typing import Dict


class ResponseGenerator:
    """Генерирует готовый текст для отклика на проект"""
    
    def __init__(self, experience: str = "5+ лет в разработке"):
        self.experience = experience
    
    def generate_response(self, project: Dict) -> str:
        """Генерирует уникальный отклик на основе данных проекта"""
        
        # Извлекаем ключевые слова из названия проекта
        title = project.get('title', '').lower()
        description = project.get('description', '').lower()
        
        # Определяем тип проекта по ключевым словам
        project_type = self._detect_project_type(title, description)
        
        # Формируем персонализированный отклик
        response_text = f"""Здравствуйте!

Внимательно изучил ваше задание: "{project['title']}".

{self._get_personalized_intro(project_type, title)}

Мой опыт:
- {self.experience}
- Реализация проектов подобного типа
- Качественный код и соблюдение сроков

Гарантирую:
- {self._get_guarantees(project_type)}
- Поддержку после сдачи проекта
- Честную цену без скрытых платежей

Цена: {project['price']} руб.

Готов приступить к работе прямо сейчас! Давайте обсудим детали."""

        return response_text
    
    def _detect_project_type(self, title: str, description: str) -> str:
        """Определяет тип проекта по ключевым словам"""
        text = title + " " + description
        
        if any(word in text for word in ['сайт', 'web', 'веб', 'landing', 'интернет-магазин']):
            return 'web'
        elif any(word in text for word in ['бот', 'telegram', 'bot', 'автоматизация', 'парсер']):
            return 'bot'
        elif any(word in text for word in ['приложение', 'app', 'ios', 'android', 'мобильное']):
            return 'mobile'
        elif any(word in text for word in ['дизайн', 'верстка', 'ui', 'ux', 'figma']):
            return 'design'
        else:
            return 'general'
    
    def _get_personalized_intro(self, project_type: str, title: str) -> str:
        """Генерирует персонализированное вступление"""
        intros = {
            'web': "Имею большой опыт в веб-разработке. Создам современный, быстрый и адаптивный сайт.",
            'bot': "Разрабатываю ботов и автоматизирую процессы. Ваша задача идеально подходит под мой опыт.",
            'mobile': "Специализируюсь на мобильной разработке. Создам удобное и стабильное приложение.",
            'design': "Внимательно отношусь к дизайну и UX. Сделаю красивое и функциональное решение.",
            'general': "Готов выполнить вашу задачу качественно и в срок."
        }
        return intros.get(project_type, intros['general'])
    
    def _get_guarantees(self, project_type: str) -> str:
        """Генерирует гарантии в зависимости от типа проекта"""
        guarantees = {
            'web': "SEO-оптимизированный код, кроссбраузерность, быстрая загрузка",
            'bot': "Стабильная работа, масштабируемость, интеграция с нужными сервисами",
            'mobile': "Нативный интерфейс, работа с API, оптимизация производительности",
            'design': "Пиксельная точность, соблюдение бренд-бука, адаптивность",
            'general': "Чистый код, документация, тестирование"
        }
        return guarantees.get(project_type, guarantees['general'])
    
    def generate_notification(self, project: Dict) -> str:
        """Генерирует уведомление о новом проекте"""
        
        notification = f"🔔 **Новый проект на Kwork!**\n\n"
        notification += f"📌 **{project['title']}**\n\n"
        notification += f"💰 **Цена:** {project['price']} руб.\n"
        notification += f"📂 **Категория:** {project['category']}\n"
        notification += f"👥 **Откликов:** {project.get('responses_count', 0)}\n\n"
        
        if project['description']:
            # Обрезаем длинное описание
            desc = project['description'][:300]
            if len(project['description']) > 300:
                desc += "..."
            notification += f"📝 **Описание:** {desc}\n\n"
        
        notification += f"🔗 **Ссылка:** {project['link']}\n\n"
        notification += "---\n\n"
        notification += "📋 **Готовый отклик:**\n\n"
        notification += self.generate_response(project)
        
        return notification
