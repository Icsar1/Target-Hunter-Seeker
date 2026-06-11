#!/usr/bin/env python3
"""
Target Hunter Full Automation
Полная автоматизация: поиск → скачивание → очистка → анализ
"""

import sys
import os
import time
import json
import logging
from pathlib import Path
from typing import List

# Selenium
try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager
    HAS_SELENIUM = True
except ImportError:
    HAS_SELENIUM = False
    print("❌ Требуется Selenium!")
    print("Установите: pip install selenium webdriver-manager")
    sys.exit(1)

# Наш скрипт
from target_hunter_scraper import TargetHunterScraper

# Логирование
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class TargetHunterFullAutomation:
    """Полная автоматизация Target Hunter"""
    
    BASE_URL = "https://vk.targethunter.ru"
    SEARCH_URL = f"{BASE_URL}/search/groups/query"
    ANALYSIS_URL = f"{BASE_URL}/analysis/group"
    
    def __init__(self, headless: bool = False):
        self.headless = headless
        self.driver = None
        self.scraper = TargetHunterScraper(use_browser=False)
        self.csv_file = None
        
    def init_browser(self):
        """Инициализация браузера"""
        logger.info("🌐 Инициализация браузера Chrome...")
        
        options = webdriver.ChromeOptions()
        
        if self.headless:
            options.add_argument("--headless")
        
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("user-agent=Mozilla/5.0")
        
        # Отключить скачивание файлов в стандартную папку
        prefs = {
            "download.default_directory": str(Path("downloads").absolute()),
            "download.prompt_for_download": False,
            "profile.default_content_settings.popups": 0
        }
        options.add_experimental_option("prefs", prefs)
        
        try:
            self.driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=options
            )
            logger.info("✓ Браузер инициализирован")
        except Exception as e:
            logger.error(f"✗ Ошибка браузера: {e}")
            sys.exit(1)
    
    def search_keywords(self, keywords: List[str], max_results: int = 5000) -> str:
        """
        Поиск по ключевым словам и скачивание CSV
        
        Args:
            keywords: Список ключевых слов
            max_results: Максимум результатов
        
        Returns:
            Путь к CSV файлу
        """
        logger.info(f"🔍 Поиск по {len(keywords)} ключевым словам...")
        
        # Перейти на страницу поиска
        self.driver.get(self.SEARCH_URL)
        wait = WebDriverWait(self.driver, 10)
        
        # Найти поле ввода ключевых слов
        try:
            keyword_input = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "textarea[placeholder*='ключевой']")
                )
            )
            logger.info("✓ Найдено поле ввода ключевых слов")
        except:
            logger.warning("⚠️  Не найдено стандартное поле, ищу альтернативное...")
            keyword_inputs = self.driver.find_elements(By.TAG_NAME, "textarea")
            if not keyword_inputs:
                logger.error("✗ Не найдено поле ввода")
                return None
            keyword_input = keyword_inputs[0]
        
        # Ввести ключевые слова
        keyword_text = "\n".join(keywords)
        keyword_input.clear()
        keyword_input.send_keys(keyword_text)
        logger.info(f"✓ Введены ключевые слова: {', '.join(keywords[:3])}...")
        
        # Нажать поиск
        logger.info("⏳ Ищу кнопку поиска...")
        time.sleep(1)
        
        try:
            search_button = self.driver.find_element(
                By.XPATH, "//button[contains(text(), 'ить') or contains(text(), 'Поиск')]"
            )
            search_button.click()
            logger.info("✓ Поиск запущен")
        except:
            logger.warning("⚠️  Кнопка не найдена, пробую Enter...")
            keyword_input.submit()
        
        # Ждем результатов
        logger.info("⏳ Ожидание результатов...")
        time.sleep(5)
        
        # Скачиваем CSV
        csv_file = self._download_csv()
        if csv_file:
            self.csv_file = csv_file
            logger.info(f"✓ CSV скачан: {csv_file}")
            return csv_file
        
        return None
    
    def _download_csv(self) -> str:
        """Нажать CSV и дождаться скачивания"""
        try:
            csv_button = self.driver.find_element(By.XPATH, "//button[text()='CSV']")
            csv_button.click()
            logger.info("✓ Кнопка CSV нажата")
            
            # Ждем скачивания (максимум 30 секунд)
            downloads_dir = Path("downloads")
            start_time = time.time()
            
            while time.time() - start_time < 30:
                csv_files = list(downloads_dir.glob("*.csv"))
                if csv_files:
                    latest_csv = max(csv_files, key=lambda f: f.stat().st_mtime)
                    logger.info(f"✓ CSV файл скачан: {latest_csv.name}")
                    return str(latest_csv)
                time.sleep(1)
            
            logger.warning("⚠️  Скачивание CSV заняло слишком долго")
            return None
        
        except Exception as e:
            logger.error(f"✗ Ошибка скачивания CSV: {e}")
            return None
    
    def process_csv(self) -> dict:
        """Обработать скачанный CSV"""
        if not self.csv_file:
            logger.error("❌ CSV файл не скачан")
            return {}
        
        logger.info("\n" + "="*60)
        logger.info("ОБРАБОТКА РЕЗУЛЬТАТОВ")
        logger.info("="*60)
        
        # Импорт
        groups = self.scraper.import_csv(self.csv_file)
        logger.info(f"📥 Импортировано: {len(groups)} групп")
        
        # Фильтрация
        filtered = self.scraper.filter_groups_by_minus_words()
        size_filtered = self.scraper.filter_by_size(filtered)
        logger.info(f"✓ После очистки: {len(size_filtered)} групп")
        
        # Топ конкурентов
        competitors = self.scraper.select_competitor_groups(size_filtered, count=10)
        logger.info(f"⭐ Топ конкурентов: {len(competitors)} групп")
        
        # Экспорт
        self.scraper.export_results("json", "downloads/filtered_full.json")
        self.scraper.export_results("txt", "downloads/final_ids.txt")
        
        return {
            "total": len(groups),
            "filtered": len(size_filtered),
            "competitors": competitors
        }
    
    def open_analysis_page(self):
        """Открыть страницу анализа"""
        logger.info("\n" + "="*60)
        logger.info("ОТКРЫТИЕ СТРАНИЦЫ АНАЛИЗА")
        logger.info("="*60)
        
        logger.info("📌 Открываю страницу анализа...")
        self.driver.get(self.ANALYSIS_URL)
        
        logger.info("\n✓ Страница анализа открыта!")
        logger.info("Действия:")
        logger.info("  1. Выберите 5 активных конкурентов из топ 10")
        logger.info("  2. Вставьте их ID в текстовое поле:")
        logger.info("     https://vk.ru/club123456 (по одному в строке)")
        logger.info("  3. Установите фильтры:")
        logger.info("     - Размер: 100-50,000")
        logger.info("     - Вывести: 10,000")
        logger.info("  4. Запустите анализ")
        logger.info("\n💡 Браузер остается открытым для ручного завершения")
        
        # Держать браузер открытым
        try:
            input("\n⏳ Нажмите Enter когда закончите анализ...")
        except KeyboardInterrupt:
            pass
    
    def close_browser(self):
        """Закрыть браузер"""
        if self.driver:
            self.driver.quit()
            logger.info("✓ Браузер закрыт")
    
    def run(self, keywords: List[str], max_results: int = 5000):
        """
        Запустить полную автоматизацию
        
        Args:
            keywords: Список ключевых слов
            max_results: Максимум результатов
        """
        try:
            # Инициализация
            self.init_browser()
            
            # Этап 1: Поиск
            logger.info("\n" + "="*60)
            logger.info("ЭТАП 1: ПОИСК В TARGET HUNTER")
            logger.info("="*60)
            csv_file = self.search_keywords(keywords, max_results)
            
            if not csv_file:
                logger.error("❌ Ошибка при скачивании CSV")
                return
            
            # Этап 2: Обработка
            results = self.process_csv()
            
            # Этап 3: Анализ (если нужен)
            logger.info("\n" + "="*60)
            logger.info("ЭТАП 2: ТОП 10 КАНДИДАТОВ")
            logger.info("="*60)
            for i, comp in enumerate(results["competitors"][:10], 1):
                logger.info(f"{i}. {comp.group_name} ({comp.member_count} членов)")
            
            # Открыть анализ
            logger.info("\n" + "="*60)
            logger.info("ЭТАП 3: АНАЛИЗ АУДИТОРИИ")
            logger.info("="*60)
            self.open_analysis_page()
            
            # Итоги
            logger.info("\n" + "="*60)
            logger.info("✅ АВТОМАТИЗАЦИЯ ЗАВЕРШЕНА")
            logger.info("="*60)
            logger.info(f"Результаты сохранены в: downloads/")
            logger.info(f"  - final_ids.txt (все ID)")
            logger.info(f"  - filtered_full.json (полная инфо)")
            
        finally:
            self.close_browser()


def main():
    print("\n" + "="*70)
    print("🚀 TARGET HUNTER FULL AUTOMATION")
    print("="*70 + "\n")
    
    # Ввод ключевых слов
    print("Введите ключевые слова (по одному в строке, пустая строка для завершения):")
    print("Пример:")
    print("  компьютеры")
    print("  ноутбуки")
    print("  PC Gaming\n")
    
    keywords = []
    while True:
        keyword = input(f"Ключевое слово {len(keywords)+1}: ").strip()
        if not keyword:
            break
        keywords.append(keyword)
    
    if not keywords:
        print("❌ Не введены ключевые слова")
        sys.exit(1)
    
    print(f"\n✓ Ключевые слова: {', '.join(keywords)}")
    
    # Запуск
    automation = TargetHunterFullAutomation(headless=False)
    automation.run(keywords, max_results=5000)


if __name__ == "__main__":
    main()
