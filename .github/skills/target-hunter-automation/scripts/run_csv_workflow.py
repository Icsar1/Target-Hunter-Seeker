#!/usr/bin/env python3
"""
Target Hunter CSV Workflow
Работает с CSV-экспортом из Target Hunter

Workflow:
1. Экспортируете CSV из Target Hunter поиска
2. Скрипт очищает от минус-слов, фильтрует по размеру
3. Показывает топ конкурентов для ручного отбора
4. Экспортирует список ID для анализа
"""

import sys
import json
from pathlib import Path
from target_hunter_scraper import TargetHunterScraper

def main():
    print("\n" + "="*60)
    print("🎯 TARGET HUNTER CSV WORKFLOW")
    print("="*60 + "\n")
    
    # Find CSV file
    csv_files = list(Path("downloads").glob("*.csv"))
    
    if not csv_files:
        print("❌ No CSV files found in 'downloads/' folder")
        print("\n📋 To fix:")
        print("  1. Go to: https://vk.targethunter.ru/search/groups/query")
        print("  2. Enter your search keywords")
        print("  3. Click 'CSV' button to download")
        print("  4. Place CSV file in 'downloads/' folder")
        print("  5. Run this script again\n")
        sys.exit(1)
    
    if len(csv_files) > 1:
        print("Multiple CSV files found:")
        for i, f in enumerate(csv_files, 1):
            print(f"  {i}. {f.name}")
        choice = input("\nSelect file (number): ").strip()
        csv_path = csv_files[int(choice) - 1]
    else:
        csv_path = csv_files[0]
    
    print(f"\n📥 Using: {csv_path}")
    
    # Initialize scraper
    scraper = TargetHunterScraper()
    
    # ===== STAGE 1: IMPORT =====
    print("\n" + "-"*60)
    print("STAGE 1: IMPORT CSV")
    print("-"*60)
    
    groups = scraper.import_csv(str(csv_path))
    if not groups:
        print("❌ Failed to import CSV")
        sys.exit(1)
    
    # ===== STAGE 2: FILTER BY MINUS-WORDS =====
    print("\n" + "-"*60)
    print("STAGE 2: FILTER BY MINUS-WORDS")
    print("-"*60)
    
    filtered = scraper.filter_groups_by_minus_words()
    
    # ===== STAGE 3: FILTER BY SIZE =====
    print("\n" + "-"*60)
    print("STAGE 3: FILTER BY GROUP SIZE")
    print("-"*60)
    
    size_filtered = scraper.filter_by_size(filtered)
    
    # ===== STAGE 4: SELECT COMPETITORS =====
    print("\n" + "-"*60)
    print("STAGE 4: SELECT COMPETITOR CANDIDATES")
    print("-"*60)
    
    competitors = scraper.select_competitor_groups(size_filtered, count=10)
    
    print("\n💡 Instructions:")
    print("  1. Review the top candidates above")
    print("  2. Select 5 LIVE, ACTIVE competitors from this list")
    print("  3. Check their VK pages to confirm:")
    print("     - Recent posts (last week)")
    print("     - Active members")
    print("     - Relevant niche")
    print("  4. Get their IDs from list below")
    
    # ===== STAGE 5: EXPORT RESULTS =====
    print("\n" + "-"*60)
    print("STAGE 5: EXPORT RESULTS")
    print("-"*60)
    
    scraper.export_results("txt", "downloads/all_group_ids.txt")
    scraper.export_results("json", "downloads/filtered_groups_full.json")
    scraper.export_results("csv", "downloads/filtered_groups.csv")
    
    # Export top 10 for reference
    top_10_data = {
        "export_date": __import__('datetime').datetime.now().isoformat(),
        "count": len(competitors),
        "competitors": [
            {
                'id': g.group_id,
                'name': g.group_name,
                'url': g.group_url,
                'members': g.member_count
            } for g in competitors
        ]
    }
    
    with open("downloads/top_10_competitors.json", 'w', encoding='utf-8') as f:
        json.dump(top_10_data, f, ensure_ascii=False, indent=2)
    
    print("✓ downloads/all_group_ids.txt")
    print("✓ downloads/filtered_groups_full.json")
    print("✓ downloads/filtered_groups.csv")
    print("✓ downloads/top_10_competitors.json")
    
    # ===== STAGE 6: INSTRUCTIONS FOR NEXT STEP =====
    print("\n" + "="*60)
    print("📋 NEXT STEPS")
    print("="*60)
    
    print("\n1️⃣  Review top competitors above")
    print("   Select 5 LIVE groups (check their pages)")
    
    print("\n2️⃣  Get their IDs:")
    print("   - Go to each group page")
    print("   - Copy the URL: https://vk.ru/club[ID]")
    print("   - Extract just the numbers (ID)")
    
    print("\n3️⃣  Go to Analysis tool:")
    print("   https://vk.targethunter.ru/analysis/group")
    
    print("\n4️⃣  Paste IDs (one per line):")
    print("   - Example format:")
    print("   https://vk.ru/club123456")
    print("   https://vk.ru/club234567")
    print("   https://vk.ru/club345678")
    print("   https://vk.ru/club456789")
    print("   https://vk.ru/club567890")
    
    print("\n5️⃣  Set filters:")
    print("   - Group size: 100-50,000 members")
    print("   - Show: 10,000 people")
    
    print("\n6️⃣  Run analysis and review results")
    
    print("\n" + "="*60)
    print("✅ SUMMARY")
    print("="*60)
    print(f"Original groups:     {len(groups):,}")
    print(f"After filtering:     {len(size_filtered):,}")
    print(f"Top competitors:     {len(competitors)}")
    print("\nResults saved to: downloads/")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
