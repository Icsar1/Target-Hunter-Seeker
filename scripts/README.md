# Target Hunter Scraper — Python Automation

Автоматизация поиска, фильтрации и анализа VK аудиторий в Target Hunter.

## Установка

### 1. Требования
```bash
pip install selenium
```

### 2. WebDriver (для браузера)
Для использования браузер-автоматизации нужен ChromeDriver:
- Скачать: https://chromedriver.chromium.org/
- Или установить через pip:
```bash
pip install webdriver-manager
```

## Структура

```
scripts/
├── target_hunter_scraper.py      # Основной класс
├── target_hunter_config.json     # Конфигурация (минус-слова, параметры)
├── run_search.py                 # Пример 1: Поиск
├── run_filter.py                 # Пример 2: Фильтрация
└── run_analysis.py               # Пример 3: Анализ
```

## Использование

### Вариант 1: Базовая работа (без браузера)

```python
from target_hunter_scraper import TargetHunterScraper

scraper = TargetHunterScraper(use_browser=False)

# Поиск по ключевым словам
keywords = ["компьютеры", "PC Gaming", "ноутбуки"]
results = scraper.search_groups(keywords, "downloads/search_results.json")

# Очистка от минус-слов
filtered = scraper.filter_groups_by_minus_words()

# Фильтр по размеру
size_filtered = scraper.filter_by_size(filtered, min_size=100, max_size=50000)

# Выбрать топ конкурентов
competitors = scraper.select_competitor_groups(size_filtered, count=5)

# Экспорт
scraper.export_results("txt", "downloads/ids.txt")
```

### Вариант 2: С браузер-автоматизацией

```python
scraper = TargetHunterScraper(use_browser=True, headless=False)

# Браузер откроется и будет автоматически выполнять поиск
results = scraper.search_groups(["компьютеры"])

# Требует логина в Target Hunter
# Браузер должен оставаться открытым

scraper.close()
```

### Вариант 3: Командная строка

```bash
# Поиск
python run_search.py "компьютеры" "ноутбуки" "PC Gaming"

# Фильтрация с экспортом
python run_filter.py --input downloads/search_results.json --output downloads/filtered.json

# Анализ
python run_analysis.py --groups 123456 234567 345678
```

## Методы класса

### search_groups(keywords, output_file=None)
Поиск групп по ключевым словам

```python
results = scraper.search_groups(
    keywords=["компьютеры", "ноутбуки"],
    output_file="downloads/search.json"
)
```

### filter_groups_by_minus_words(groups=None, minus_words=None)
Удалить группы, содержащие минус-слова

```python
filtered = scraper.filter_groups_by_minus_words()
# Или с кастомным списком минус-слов
custom_minus = ["спам", "реклама", "бот"]
filtered = scraper.filter_groups_by_minus_words(minus_words=custom_minus)
```

### filter_by_size(groups=None, min_size=None, max_size=None)
Фильтр по размеру сообщества

```python
filtered = scraper.filter_by_size(min_size=100, max_size=50000)
```

### select_competitor_groups(groups=None, count=5)
Выбрать топ групп (для ручного отбора конкурентов)

```python
candidates = scraper.select_competitor_groups(count=5)
```

### set_analysis_groups(group_ids)
Установить группы для анализа аудитории

```python
scraper.set_analysis_groups([123456, 234567, 345678])
```

### analyze_target_audience(competitor_group_ids, ...)
Анализ целевой аудитории на основе конкурентов

```python
results = scraper.analyze_target_audience(
    competitor_group_ids=[123456, 234567, 345678, 456789, 567890],
    min_group_size=100,
    max_group_size=50000,
    output_count=10000
)
```

### export_results(output_format='json', output_file=None)
Экспорт результатов в различных форматах

```python
# JSON с полной информацией
scraper.export_results("json", "downloads/audiences.json")

# CSV
scraper.export_results("csv", "downloads/audiences.csv")

# Текст (только ID, по одному в строке)
scraper.export_results("txt", "downloads/ids.txt")
```

## Конфигурация (target_hunter_config.json)

```json
{
  "minus_words": [
    "список", "минус", "слов", "которые", "исключат"
  ],
  "min_group_size": 100,
  "max_group_size": 50000,
  "min_last_post_days": 7,
  "analysis_output_count": 10000,
  "pause_between_requests": 1.0
}
```

Редактируйте этот файл, чтобы добавлять новые минус-слова и менять параметры фильтрации.

## Workflow согласно вашему методу

### Этап 1: Поиск
```python
scraper = TargetHunterScraper(use_browser=False)
results = scraper.search_groups([
    "компьютерный магазин",
    "продажа компьютеров",
    "ноутбуки купить"
])
```

### Этап 2: Очистка вручную
Смотрите результаты в `downloads/search_results.json` и определяйте новые минус-слова.

### Этап 3: Автоматическая фильтрация
```python
filtered = scraper.filter_groups_by_minus_words()
size_filtered = scraper.filter_by_size(filtered)
scraper.export_results("json", "downloads/filtered.json")
```

### Этап 4: Отбор конкурентов
```python
# Выберите вручную 5 активных конкурентов из отфильтрованного списка
# Введите их ID:
scraper.set_analysis_groups([123456, 234567, 345678, 456789, 567890])
```

### Этап 5: Анализ аудитории
```python
# Требует браузер + ручная настройка в Target Hunter
# После анализа в браузере - экспортируйте результаты
scraper.export_results("txt", "downloads/final_audiences.txt")
```

## Примеры файлов

### search_results.json
```json
{
  "export_date": "2026-06-09T12:30:45",
  "total_count": 45,
  "audiences": [
    {
      "group_id": 123456,
      "group_name": "Компьютерный магазин Moscow",
      "group_url": "https://vk.com/gid123456",
      "member_count": 5000,
      "last_post_date": "unknown",
      "match_percentage": null,
      "source": "search"
    }
  ]
}
```

### final_audiences.txt
```
123456
234567
345678
456789
567890
```

## Ограничения и Требования

✅ **Готово**:
- Поиск по ключевым словам
- Фильтр по минус-словам
- Фильтр по размеру
- Экспорт в JSON/CSV/TXT
- Встроенная логирование

❌ **Требует доработки**:
- Парсинг даты последнего поста (нужны CSS селекторы)
- Автоматический анализ аудитории (сложная браузер-автоматизация)
- Обработка пагинации (нужна информация о структуре)

## Следующие Шаги

1. Дайте мне **CSS селекторы** из Target Hunter для:
   - Названия группы
   - Количества членов
   - Даты последнего поста
   - Любых других полей

2. Если нужна **полная автоматизация** этапа анализа - подробнее опишите:
   - Как вы вводите группы в анализ
   - Какие кнопки нажимаете
   - Что нужно скрапить из результатов

## Контакты / Поддержка

Вопросы? Пишите подробно о:
- Какой этап не работает
- Какие ошибки
- Нужны ли CSS селекторы / XPath из браузера
