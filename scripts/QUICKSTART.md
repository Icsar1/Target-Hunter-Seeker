# 🎯 Target Hunter Automation — Quick Start

## Что создано

Полный набор инструментов для автоматизации поиска и анализа VK аудиторий через Target Hunter:

### 📦 Основные файлы

| Файл | Назначение |
|------|-----------|
| `target_hunter_scraper.py` | Основной класс со всеми методами |
| `target_hunter_config.json` | Конфигурация (минус-слова, параметры) |
| `run_search.py` | Скрипт для поиска по ключевым словам |
| `run_filter.py` | Скрипт для фильтрации результатов |
| `run_analysis.py` | Скрипт для подготовки анализа |
| `README.md` | Полная документация |

### 🏗️ Структура папок

```
scripts/
├── target_hunter_scraper.py      # Основной класс
├── target_hunter_config.json     # Конфиг
├── run_search.py                 # Пример 1
├── run_filter.py                 # Пример 2
├── run_analysis.py               # Пример 3
├── README.md                     # Документация
└── downloads/                    # Результаты здесь
    ├── search_results.json
    ├── filtered_results.json
    └── ...
```

## 🚀 Быстрый старт

### Установка

```bash
# 1. Перейти в папку scripts
cd scripts

# 2. Установить зависимость (если использовать браузер)
pip install selenium
```

### Использование - CSV Workflow (Рекомендуемый)

**ШАГ 1: Скачайте CSV из Target Hunter**
1. Перейдите на https://vk.targethunter.ru/search/groups/query
2. Введите ключевые слова
3. Нажмите кнопку **CSV** (экспортирует ВСЕ результаты)
4. Сохраните файл в папку `downloads/`

**ШАГ 2: Запустите скрипт очистки**
```bash
python run_csv_workflow.py
```

Скрипт автоматически:
- 📥 Импортирует CSV
- 🚫 Удаляет минус-слова
- 📏 Фильтрует по размеру группы
- ⭐ Выбирает топ 10 кандидатов
- 💾 Экспортирует результаты

**ШАГ 3: Отберите конкурентов**
- Проверьте топ 10 кандидатов (выводятся на экран)
- Выберите 5 АКТИВНЫХ конкурентов
- Проверьте их страницы: последние посты, активные члены

**ШАГ 4: Анализ в Target Hunter**
1. Перейдите на https://vk.targethunter.ru/analysis/group
2. Вставьте 5 ID конкурентов (по одному в строке)
3. Установите фильтры:
   - Размер группы: 100-50,000
   - Показать: 10,000 человек
4. Запустите анализ

---

### Использование - Командная строка (Legacy)

```bash
# Вариант 1: Поиск
python run_search.py "компьютеры" "ноутбуки"

# Вариант 2: Фильтрация
python run_filter.py --input downloads/search_results.json

# Вариант 3: Подготовка анализа
python run_analysis.py --competitors 123456 234567 345678 456789 567890
```

## 🔄 Workflow (по вашему методу)

### Шаг 1: Поиск конкурентов в Target Hunter
```
https://vk.targethunter.ru/search/groups/query
```
- Введите ключевые слова (конкуренты, ниша, продукт)
- Нажмите **CSV** → сохраните файл в `downloads/`

### Шаг 2: Автоматическая очистка
```bash
python run_csv_workflow.py
```
Скрипт покажет:
- ✓ Количество импортированных групп
- ✓ Результаты после очистки минус-слов
- ✓ Результаты после фильтра по размеру
- ✓ Топ 10 кандидатов для ручного отбора

### Шаг 3: Ручной отбор конкурентов
Из топ 10 выберите **5 АКТИВНЫХ, ЖИВЫХ** групп:
- Проверьте: https://vk.ru/club[ID]
- Посмотрите: последние посты (эта неделя?)
- Оцените: активность членов
- Убедитесь: релевантность теме

### Шаг 4: Анализ в Target Hunter
```
https://vk.targethunter.ru/analysis/group
```
1. Вставьте 5 ID (по одному в строке)
   ```
   https://vk.ru/club123456
   https://vk.ru/club234567
   https://vk.ru/club345678
   https://vk.ru/club456789
   https://vk.ru/club567890
   ```

2. Установите фильтры:
   - **Размер группы**: 100-50,000 членов
   - **Вывести**: 10,000 человек

3. Запустите анализ

4. Изучите результаты (категории, типы сообществ)

### Шаг 5: Экспорт финальной аудитории
- Target Hunter → Export → CSV
- Сохраните финальный список ID для таргета

## 📝 Python API

### Минимальный пример

```python
from target_hunter_scraper import TargetHunterScraper

# Инициализация
scraper = TargetHunterScraper(use_browser=False)

# Поиск
results = scraper.search_groups(["компьютеры", "ноутбуки"])

# Фильтрация
filtered = scraper.filter_groups_by_minus_words()
size_filtered = scraper.filter_by_size(filtered)

# Экспорт
scraper.export_results("txt", "downloads/ids.txt")
```

### Выбор конкурентов

```python
# Показать топ 5 групп
top_competitors = scraper.select_competitor_groups(size_filtered, count=5)

# Или установить конкретные ID
scraper.set_analysis_groups([123456, 234567, 345678, 456789, 567890])
```

## 📊 Форматы экспорта

### JSON (полная информация)
```json
{
  "export_date": "2026-06-09T12:30:45",
  "total_count": 45,
  "audiences": [
    {
      "group_id": 123456,
      "group_name": "Компьютерный магазин",
      "member_count": 5000,
      "source": "search"
    }
  ]
}
```

### CSV
```
group_id,group_name,member_count,source
123456,Компьютерный магазин,5000,search
234567,PC Gaming Russia,3200,analysis
```

### TXT (только ID)
```
123456
234567
345678
```

## 🔧 Конфигурация

Отредактируйте `target_hunter_config.json`:

```json
{
  "minus_words": [
    "купить",      // Добавляйте свои минус-слова
    "продам",
    "спам",
    "бот"
    // ... 
  ],
  "min_group_size": 100,        // Минимальный размер
  "max_group_size": 50000,      // Максимальный размер
  "analysis_output_count": 10000 // Сколько выводить в анализе
}
```

## ⚙️ Расширенные опции

### Использование браузер-автоматизации

```python
# Требует Selenium и ChromeDriver
scraper = TargetHunterScraper(use_browser=True, headless=False)

# Браузер откроется и будет автоматически выполнять поиск
# Требует активной сессии логина в Target Hunter
results = scraper.search_groups(["компьютеры"])

scraper.close()
```

### Кастомные минус-слова

```python
custom_minus = ["реклама", "спам", "бот", "купить"]
filtered = scraper.filter_groups_by_minus_words(minus_words=custom_minus)
```

### Сохранение на промежуточных этапах

```python
# Сохранить результаты поиска
search_results = scraper.search_groups(keywords)
scraper.export_results("json", "downloads/step1_search.json")

# Сохранить после фильтрации
filtered = scraper.filter_groups_by_minus_words()
scraper.export_results("json", "downloads/step2_filtered.json")

# Сохранить финальный список
scraper.export_results("txt", "downloads/step3_final_ids.txt")
```

## 🆘 Решение проблем

**Q: Selenium не найден?**  
A: Установите: `pip install selenium webdriver-manager`

**Q: Много неправильных результатов?**  
A: Добавьте новые минус-слова в `target_hunter_config.json`

**Q: Как найти CSS селекторы?**  
A: Откройте браузер (F12), наведитесь на элемент, скопируйте селектор

**Q: Нужна ли браузер-автоматизация?**  
A: Нет, базовый скрипт работает без браузера. Требуется браузер только для анализа.

## 📞 Контакты

Если нужна помощь:
1. Опишите какой шаг не работает
2. Покажите ошибку
3. Предоставьте CSS селекторы из Target Hunter (если нужна браузер-автоматизация)

---

**Готово к использованию!** ✅

Начните с шага 1: `python run_search.py "ваш ключ1" "ваш ключ2"`
