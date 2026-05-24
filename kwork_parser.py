from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import asyncio
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class KworkParser:
    BASE_URL = "https://kwork.ru"
    
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None
        self._initialized = False
    
    async def _init_browser(self):
        """Инициализирует Playwright браузер"""
        if self._initialized:
            return
        try:
            self.playwright = await async_playwright().start()
            # Используем chromium вместо webkit для лучшей совместимости
            self.browser = await self.playwright.chromium.launch(headless=True)
            self.page = await self.browser.new_page()
            self.page.set_default_timeout(30000)
            self._initialized = True
            logger.info("Playwright браузер инициализирован успешно")
        except Exception as e:
            logger.error(f"Ошибка инициализации браузера: {e}")
            raise
    
    async def close(self):
        """Закрывает браузер"""
        if self.browser:
            try:
                await self.browser.close()
            except:
                pass
        if self.playwright:
            try:
                await self.playwright.stop()
            except:
                pass
        self._initialized = False
    
    async def get_projects(self, category: str = None, max_pages: int = 3) -> List[Dict]:
        """Получает список проектов с Kwork"""
        await self._init_browser()
        projects = []
        
        try:
            for page in range(1, max_pages + 1):
                try:
                    url = f"{self.BASE_URL}/projects"
                    params = []
                    if category:
                        params.append(f"c={category}")
                    if page > 1:
                        params.append(f"page={page}")
                    if params:
                        url += "?" + "&".join(params)
                    
                    logger.info(f"Загрузка страницы: {url}")
                    await self.page.goto(url, wait_until="networkidle")
                    
                    # Ждем загрузки контента
                    try:
                        await self.page.wait_for_selector(".want-card", timeout=10000)
                    except:
                        logger.warning("Селектор .want-card не найден, пробуем продолжить")
                    
                    # Дополнительная пауза для полной загрузки
                    await asyncio.sleep(2)
                    
                    # Получаем HTML после рендеринга JavaScript
                    page_source = await self.page.content()
                    soup = BeautifulSoup(page_source, 'lxml')
                    page_projects = self._parse_projects_page(soup)
                    projects.extend(page_projects)
                    
                    logger.info(f"Найдено {len(page_projects)} проектов на странице {page}")
                    
                    # Небольшая пауза между запросами
                    await asyncio.sleep(2)
                    
                except Exception as e:
                    logger.error(f"Ошибка при загрузке страницы {page}: {e}")
                    continue
                    
        except Exception as e:
            logger.error(f"Критическая ошибка при получении проектов: {e}")
        
        return projects
    
    def _parse_projects_page(self, soup: BeautifulSoup) -> List[Dict]:
        """Парсит страницу с проектами"""
        projects = []
        
        # Ищем карточки проектов - Kwork использует class="want-card want-card--list want-card--hover"
        project_cards = soup.find_all('div', class_='want-card')
        
        if not project_cards:
            logger.warning("Карточки проектов не найдены, пробуем другие селекторы")
            # Пробуем другие возможные селекторы
            project_cards = soup.find_all('div', attrs={'data-card': True})
        
        logger.info(f"Найдено карточек: {len(project_cards)}")
        
        for card in project_cards:
            try:
                project = self._parse_project_card(card)
                if project:
                    projects.append(project)
            except Exception as e:
                logger.error(f"Ошибка при парсинге карточки: {e}")
                continue
        
        return projects
    
    def _parse_project_card(self, card) -> Optional[Dict]:
        """Парсит отдельную карточку проекта"""
        try:
            # Заголовок - ищем h1 с классом wants-card__header-title
            title_elem = card.find('h1', class_='wants-card__header-title')
            if not title_elem:
                # Пробуем найти ссылку внутри
                title_elem = card.find('a', class_='breakword')
            if not title_elem:
                title_elem = card.find('a')
            
            title = title_elem.get_text(strip=True) if title_elem else "Без названия"
            
            # Ссылка
            link = ""
            if title_elem and title_elem.name == 'a':
                link = title_elem['href']
            else:
                # Ищем ссылку внутри элемента
                link_elem = card.find('a')
                if link_elem:
                    link = link_elem['href']
            
            if link and not link.startswith('http'):
                link = f"{self.BASE_URL}{link}"
            
            # Цена - ищем элемент с классом wants-card__price
            price = 0
            price_elem = card.find('div', class_='wants-card__price')
            if price_elem:
                price_text = price_elem.get_text(strip=True)
                price = self._extract_price(price_text)
            else:
                # Пробуем найти цену в других элементах
                price_text = card.get_text()
                if '₽' in price_text or 'руб' in price_text:
                    price = self._extract_price(price_text)
            
            # Описание - ищем с классом wants-card__description-text
            description = ""
            desc_elem = card.find('div', class_='wants-card__description-text')
            if desc_elem:
                description = desc_elem.get_text(strip=True)
            
            # Категория - пока не найдена в структуре
            category = "Программирование"
            
            # Количество откликов - пока не найдено в структуре
            responses_count = 0
            
            # ID проекта
            project_id = link.split('/')[-1] if link else ""
            
            return {
                'id': project_id,
                'title': title,
                'description': description,
                'price': price,
                'category': category,
                'link': link,
                'responses_count': responses_count,
            }
            
        except Exception as e:
            logger.error(f"Ошибка при извлечении данных из карточки: {e}")
            return None
    
    def _extract_price(self, price_text: str) -> int:
        """Извлекает числовое значение цены из текста"""
        try:
            # Удаляем все кроме цифр
            digits = ''.join(filter(str.isdigit, price_text))
            return int(digits) if digits else 0
        except:
            return 0
    
    def _extract_number(self, text: str) -> int:
        """Извлекает первое число из текста"""
        try:
            import re
            match = re.search(r'\d+', text)
            return int(match.group()) if match else 0
        except:
            return 0
    
    async def get_project_details(self, project_url: str) -> Dict:
        """Получает детальную информацию о проекте"""
        await self._init_browser()
        try:
            await self.page.goto(project_url, wait_until="networkidle")
            
            page_source = await self.page.content()
            soup = BeautifulSoup(page_source, 'lxml')
            
            # Детальное описание
            detail_desc = soup.find('div', class_='q-content')
            description = detail_desc.get_text(strip=True) if detail_desc else ""
            
            # Требования
            requirements = []
            req_list = soup.find('ul', class_='requirements')
            if req_list:
                for req in req_list.find_all('li'):
                    requirements.append(req.get_text(strip=True))
            
            return {
                'description': description,
                'requirements': requirements,
            }
            
        except Exception as e:
            logger.error(f"Ошибка при получении деталей проекта: {e}")
            return {}
