---
name: target-hunter-automation
description: "Automated VK audience discovery and analysis via Target Hunter. Full pipeline: search, CSV download, cleanup, competitor selection, and analysis."
keywords:
  - target-hunter
  - vk-ads
  - audience-targeting
  - vk-marketing
  - automation
  - web-scraping
categories:
  - marketing
  - automation
  - advertising
---

# Target Hunter Audience Automation Skill

Automate VK audience discovery, competitor analysis, and audience cleaning for targeted advertising campaigns through Target Hunter.

## 🎯 What This Does

Complete workflow automation for finding target audiences:

1. **🔍 Search** - Automated keyword search in Target Hunter
2. **📥 Download** - CSV export of search results
3. **🚫 Clean** - Remove spam/irrelevant groups via minus-words
4. **⭐ Filter** - By group size and activity
5. **🎯 Analyze** - Find competing audiences in Target Hunter
6. **📊 Export** - Ready-to-use audience IDs for VK targeting

## 📦 What's Included

### 🐍 Python Tools
- **target_hunter_scraper.py** - Core automation engine
- **run_full_automation.py** - Complete end-to-end automation
- **run_csv_workflow.py** - Fast CSV processing
- **run_search.py** - Keyword search CLI
- **run_filter.py** - Filtering CLI
- **run_analysis.py** - Analysis prep CLI

### ⚙️ Configuration
- **target_hunter_config.json** - Editable minus-words and filters

### 📚 Documentation
- **QUICKSTART_FULL.md** - Quick start (full automation)
- **FULL_AUTOMATION.md** - Complete guide
- **CSV_WORKFLOW.md** - Fast CSV workflow
- **README.md** - Full API reference
- **STRUCTURE.md** - Project overview

### 🤖 VS Code Integration
- **target-hunter-audience.agent.md** - Custom agent
- **target-hunter-audience.instructions.md** - Agent instructions

## 🚀 Quick Start

### Option 1: Full Automation (Recommended)

```bash
# Install dependencies
pip install -r scripts/requirements-automation.txt

# Run full automation
cd scripts
python run_full_automation.py
```

Then:
1. Enter keywords (one per line)
2. Watch as script searches, downloads, and analyzes
3. Select 5 competitors manually
4. Get ready-to-use audience IDs

**Time**: 1-2 minutes  
**Browser**: Chrome (auto-managed)

### Option 2: CSV Workflow (If you have CSV)

```bash
# Place your CSV in scripts/downloads/
cd scripts
python run_csv_workflow.py
```

**Time**: 30 seconds  
**Requirements**: Just Python

## 📋 Usage Example

### Full Automation
```bash
$ python run_full_automation.py

Введите ключевые слова (по одному в строке):
Ключевое слово 1: компьютеры
Ключевое слово 2: ноутбуки
Ключевое слово 3: 

✓ Ключевые слова: компьютеры, ноутбуки

🌐 Инициализация браузера Chrome...
🔍 Поиск по 2 ключевым словам...
✓ Поиск запущен
✓ CSV файл скачан

📥 Импортировано: 172979 групп
✓ После очистки: 92300 групп
⭐ Топ конкурентов: 10 групп

1. Компьютерный магазин Moscow (45000 членов)
2. PC Gaming Russia (42300 членов)
...

✓ Страница анализа открыта!
⏳ Нажмите Enter когда закончите анализ...
```

## 🎯 How It Works

### Workflow

```
Keywords Input
    ↓
Chrome Browser Opens (auto)
    ↓
Search in Target Hunter
    ↓
CSV Download (auto)
    ↓
CSV Import & Processing
    ↓
Minus-word Filtering
    ↓
Size Filtering
    ↓
Top 10 Competitors
    ↓
Manual Selection (5 competitors)
    ↓
Analysis Page (manual completion)
    ↓
Ready-to-Use Audience IDs
```

### Key Features

✅ **Automated Search** - No manual Target Hunter navigation  
✅ **Auto CSV Download** - No manual clicking  
✅ **Smart Filtering** - Configurable minus-words  
✅ **Size-Based** - 100-50,000 member groups  
✅ **Multiple Formats** - JSON, CSV, TXT export  
✅ **Logging** - Clear progress reporting  
✅ **VS Code Integration** - Custom agent available  

## 📁 Structure

```
target-hunter-automation/
├── SKILL.md                              # This file
├── QUICKSTART_FULL.md                    # Quick start guide
├── FULL_AUTOMATION.md                    # Full documentation
│
├── scripts/
│   ├── target_hunter_scraper.py          # Main engine
│   ├── run_full_automation.py            # Full automation (recommended)
│   ├── run_csv_workflow.py               # CSV workflow
│   ├── target_hunter_config.json         # Editable config
│   ├── requirements-automation.txt       # Dependencies
│   └── downloads/                        # Results here
│
├── agents/
│   ├── target-hunter-audience.agent.md   # VS Code agent
│   └── target-hunter-audience.instructions.md
│
└── README.md                             # Full API docs
```

## ⚙️ Configuration

Edit `scripts/target_hunter_config.json`:

```json
{
  "minus_words": [
    "купить",
    "продам",
    "спам",
    "бот",
    "реклама"
    // Add your minus-words here
  ],
  "min_group_size": 100,
  "max_group_size": 50000,
  "analysis_output_count": 10000
}
```

## 📊 Results

After automation completes:

```
downloads/
├── search_export_YYYY-MM-DD.csv    # All search results
├── final_ids.txt                    # Ready-to-use IDs
└── filtered_full.json               # Full group info
```

## 🔧 Installation

### Requirements

- **Python** 3.7+
- **Chrome browser** (auto-downloaded via webdriver-manager)
- **pip** (Python package manager)

### Setup

```bash
# Clone or download this skill
cd your-project/skills/target-hunter-automation

# Install dependencies
pip install -r scripts/requirements-automation.txt

# Verify installation
python -c "from selenium import webdriver; print('✓ Selenium ready')"
```

## 🎓 VS Code Integration

### Using the Custom Agent

Add to your workspace:

```bash
# Copy agent files to your project
.github/agents/target-hunter-audience.agent.md
.github/instructions/target-hunter-audience.instructions.md
```

Then invoke via:
```
@target-hunter-audience Find audiences for computer store
```

## 📈 Performance

| Operation | Time | Notes |
|-----------|------|-------|
| Browser init | 3 sec | One-time |
| Keyword entry | 2 sec | Per search |
| Search execution | 3-5 sec | Target Hunter |
| CSV download | 5-20 sec | Depends on internet |
| Processing | 2 sec | All filtering |
| **Total** | **15-35 sec** | Full automation |

CSV workflow only: **30 seconds**

## ❓ FAQ

**Q: Do I need to log in to Target Hunter?**  
A: No, search is public. Premium features may require login (handled manually).

**Q: Is this safe?**  
A: Yes. Uses official Selenium WebDriver, only inputs data and clicks buttons.

**Q: What if Target Hunter changes their HTML?**  
A: CSS selectors may break. Report issue and we'll fix it.

**Q: Can I use Firefox or Edge?**  
A: Currently Chrome only. Customizable if needed.

**Q: How do I add new minus-words?**  
A: Edit `target_hunter_config.json` and re-run script.

**Q: Can I automate the analysis page?**  
A: Partially - it's JavaScript-heavy. Currently requires manual selection (5 seconds).

## 🚀 Advanced Usage

### Batch Processing Multiple Searches

```bash
for keyword in "компьютеры" "ноутбуки" "PC Gaming"; do
  echo "$keyword" | python run_full_automation.py
done
```

### Using CSV-only Workflow (faster)

```bash
# If you already downloaded CSV from Target Hunter
python run_csv_workflow.py
```

### Custom Filtering

Edit `target_hunter_config.json`:
```json
{
  "min_group_size": 500,      // Increase minimum
  "max_group_size": 100000    // Increase maximum
}
```

## 📝 Workflow Examples

### Example 1: Computer Store

**Input**: компьютеры, ноутбуки, PC Gaming

**Result**: 
- 172,979 groups found
- 92,300 after cleaning
- Top competitors: gaming communities, tech shops
- Audience: gamers, tech enthusiasts, young professionals

### Example 2: E-commerce

**Input**: магазин, интернет магазин, покупки

**Result**:
- Filter out: "買い物" (buying), "скидки" (discounts), "реклама" (ads)
- Keep: active shopping communities
- Audience: online shoppers, young consumers

## 📞 Support

### Common Issues

**Issue**: Browser not opening  
**Solution**: Check Chrome is installed: `google-chrome --version`

**Issue**: CSV download times out  
**Solution**: Increase timeout in `run_full_automation.py` line ~200

**Issue**: Too many irrelevant results  
**Solution**: Add more minus-words to `target_hunter_config.json`

## 📚 Additional Resources

- [Target Hunter Official](https://vk.targethunter.ru/)
- [Selenium Documentation](https://selenium.dev/)
- [VK API Reference](https://vk.com/dev)

## 📄 License

Part of Wordstat RSYA project. Use for internal advertising workflows.

## 🎉 Ready to Start?

```bash
# Full automation (recommended)
python scripts/run_full_automation.py

# Or quick CSV processing
python scripts/run_csv_workflow.py
```

Choose keywords → watch the magic happen → get audience IDs → profit! 🚀

---

**Last Updated**: 2026-06-09  
**Status**: ✅ Production Ready  
**Python**: 3.7+  
**Browser**: Chrome  
**Maintained**: Active
