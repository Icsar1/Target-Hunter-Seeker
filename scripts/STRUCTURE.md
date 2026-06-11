# 📦 Структура проекта Target Hunter Automation

## Папки и файлы

```
scripts/
├── 📄 QUICKSTART.md                    # Быстрый старт (НАЧНИТЕ ОТСЮДА)
├── 📄 CSV_WORKFLOW.md                  # Полный гайд CSV workflow ⭐ РЕКОМЕНДУЕТСЯ
├── 📄 README.md                        # Подробная документация (API)
│
├── 🐍 target_hunter_scraper.py         # Главный класс (основной код)
├── 🐍 run_csv_workflow.py              # ⭐ ОСНОВНОЙ СКРИПТ (запуск для CSV)
├── 🐍 run_search.py                    # Поиск по ключевым словам (legacy)
├── 🐍 run_filter.py                    # Фильтрация результатов (legacy)
├── 🐍 run_analysis.py                  # Подготовка анализа (legacy)
│
├── ⚙️ target_hunter_config.json        # Конфигурация (минус-слова, параметры)
│
└── 📂 downloads/                       # Результаты здесь
    ├── *.csv                           # Скачанные CSV из Target Hunter
    ├── all_group_ids.txt               # Все ID (по одному в строке)
    ├── filtered_groups.csv             # Отфильтрованный CSV
    ├── filtered_groups_full.json       # Полная информация
    └── top_10_competitors.json         # Топ 10 кандидатов
```

---

## 📖 Гайды (выбирайте по ситуации)

| Файл | Для кого | Когда использовать |
|------|----------|-------------------|
| **QUICKSTART.md** | Новички | Первый запуск, нужны быстрые инструкции |
| **CSV_WORKFLOW.md** | Основные пользователи | Работа с CSV (РЕКОМЕНДУЕТСЯ) |
| **README.md** | Разработчики | Понимание API, расширение функций |

---

## 🚀 Быстрый старт (3 минуты)

### 1. Скачайте CSV
```
https://vk.targethunter.ru/search/groups/query
→ Введите ключевые слова
→ Нажмите CSV
→ Сохраните в downloads/
```

### 2. Запустите скрипт
```bash
cd scripts
python run_csv_workflow.py
```

### 3. Отберите конкурентов
Выберите 5 активных групп из топ 10.

### 4. Анализируйте в Target Hunter
```
https://vk.targethunter.ru/analysis/group
→ Вставьте 5 ID
→ Установите фильтры
→ Запустите анализ
```

---

## 🎯 Основной скрипт

### `run_csv_workflow.py` ⭐

**Назначение**: Автоматическая очистка и анализ CSV-экспорта

**Использование**:
```bash
python run_csv_workflow.py
```

**Что происходит**:
1. ✅ Находит CSV в папке `downloads/`
2. ✅ Импортирует данные
3. ✅ Очищает от минус-слов
4. ✅ Фильтрует по размеру
5. ✅ Показывает топ 10 кандидатов
6. ✅ Экспортирует результаты (JSON, CSV, TXT)

**Результаты**:
- `all_group_ids.txt` — все ID
- `filtered_groups.csv` — CSV формат
- `filtered_groups_full.json` — полная информация
- `top_10_competitors.json` — топ кандидатов

---

## 🔧 Конфигурация

### `target_hunter_config.json`

```json
{
  "minus_words": [
    "купить",           // Удалять группы с этим словом
    "продам",           // в названии
    "спам",
    "бот",
    "реклама",
    "заработок",
    "деньги"
    // ДОБАВЛЯЙТЕ СЮДА НОВЫЕ МИНУС-СЛОВА
  ],
  "min_group_size": 100,         // Минимум членов
  "max_group_size": 50000,       // Максимум членов
  "analysis_output_count": 10000 // Вывести в анализе
}
```

**Как редактировать**:
1. Откройте файл в текстовом редакторе
2. Добавьте новые слова в массив `minus_words`
3. Сохраните
4. Пересчитайте: `python run_csv_workflow.py`

---

## 📊 Главный класс: `TargetHunterScraper`

### Основные методы

```python
from target_hunter_scraper import TargetHunterScraper

scraper = TargetHunterScraper()

# Импорт из CSV
groups = scraper.import_csv("downloads/export.csv")

# Фильтрация
filtered = scraper.filter_groups_by_minus_words()
size_filtered = scraper.filter_by_size(filtered)

# Выбор конкурентов
competitors = scraper.select_competitor_groups(size_filtered, count=5)

# Экспорт
scraper.export_results("txt", "downloads/ids.txt")
```

---

## 🔄 Типичный workflow

```
1️⃣  ПОИСК В TARGET HUNTER
    https://vk.targethunter.ru/search/groups/query
    → Введите ключевые слова
    → Скачайте CSV
    ↓
    
2️⃣  ИМПОРТ И ОЧИСТКА
    python run_csv_workflow.py
    → Автоматическая фильтрация
    → Показывает топ 10
    ↓
    
3️⃣  РУЧНОЙ ОТБОР КОНКУРЕНТОВ
    Выберите 5 активных групп
    → Проверьте их страницы
    → Получите 5 ID
    ↓
    
4️⃣  АНАЛИЗ В TARGET HUNTER
    https://vk.targethunter.ru/analysis/group
    → Вставьте 5 ID
    → Установите фильтры
    → Запустите анализ
    ↓
    
5️⃣  ЭКСПОРТ АУДИТОРИИ
    → Скачайте результаты
    → Используйте для VK таргета
```

---

## 📁 Файлы для разных ситуаций

### Если вы новичок
→ Прочитайте **QUICKSTART.md**
→ Запустите **run_csv_workflow.py**

### Если хотите полное руководство
→ Прочитайте **CSV_WORKFLOW.md**

### Если хотите писать свой код
→ Прочитайте **README.md**
→ Используйте `TargetHunterScraper` класс

### Если нужна браузер-автоматизация (advanced)
→ Используйте `run_search.py` с Selenium
→ Требует ChromeDriver и настройки

---

## 🎯 Что нужно знать

### CSV Workflow vs Browser
| Аспект | CSV | Browser |
|--------|-----|---------|
| Сложность | ⭐ Легко | ⭐⭐⭐⭐ Сложно |
| Скорость | ⚡ Быстро | ⏳ Долго |
| Надежность | ✅ Высокая | ⚠️ Зависит от сайта |
| Рекомендация | ✅ **ИСПОЛЬЗУЙТЕ ЭТО** | ❌ Только если нужна автоматизация поиска |

### Где находится конфигурация
- **Минус-слова**: `target_hunter_config.json`
- **Размер групп**: `target_hunter_config.json`
- **Фильтры анализа**: На странице Target Hunter вручную

---

## 🆘 Помощь

### Ошибка: "CSV не найден"
```bash
# Решение:
# 1. Откройте https://vk.targethunter.ru/search/groups/query
# 2. Нажмите CSV (экспортирует все результаты)
# 3. Сохраните файл в папку scripts/downloads/
# 4. Повторите: python run_csv_workflow.py
```

### Ошибка: "Слишком много мусора в результатах"
```bash
# Решение:
# 1. Откройте target_hunter_config.json
# 2. Добавьте новые минус-слова
# 3. Повторите: python run_csv_workflow.py
```

### Вопрос: "Как использовать с браузер-автоматизацией?"
```bash
# Требует больше настроек, см. README.md
pip install selenium
python run_search.py "ваши ключевые слова"
```

---

## 📈 Результаты (пример)

```
Original groups:     172,979
After filtering:      92,300
Top competitors:          10
Selected for analysis:     5
Analysis results:      38,500 audience members

Generated files:
✓ all_group_ids.txt
✓ filtered_groups.csv
✓ filtered_groups_full.json
✓ top_10_competitors.json
```

---

## 🎓 Чек-лист

- [ ] Прочитал QUICKSTART.md
- [ ] Скачал CSV из Target Hunter
- [ ] Сохранил в downloads/
- [ ] Запустил run_csv_workflow.py
- [ ] Отобрал 5 конкурентов
- [ ] Запустил анализ в Target Hunter
- [ ] Экспортировал аудиторию
- [ ] Использовал для таргета

---

**Готово к работе!** 🚀

Начните с: `python run_csv_workflow.py`
