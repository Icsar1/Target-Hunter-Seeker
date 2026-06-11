#!/usr/bin/env python3
"""
Пример 1: Поиск групп в Target Hunter
Usage: python run_search.py keyword1 keyword2 ...
"""

import sys
import json
from pathlib import Path
from target_hunter_scraper import TargetHunterScraper

def main():
    if len(sys.argv) < 2:
        print("Usage: python run_search.py keyword1 keyword2 keyword3")
        print("\nExample:")
        print("  python run_search.py 'компьютеры' 'ноутбуки' 'PC Gaming'")
        sys.exit(1)
    
    keywords = sys.argv[1:]
    
    print(f"🔍 Searching for {len(keywords)} keywords...")
    print(f"Keywords: {', '.join(keywords)}\n")
    
    # Initialize scraper (без браузера)
    scraper = TargetHunterScraper(use_browser=False)
    
    # Search
    results = scraper.search_groups(
        keywords,
        output_file="downloads/search_results.json"
    )
    
    # Show summary
    print(f"\n✅ Found {len(results)} unique groups\n")
    
    if results:
        print("Top 10 results:")
        for i, group in enumerate(results[:10], 1):
            print(f"  {i}. {group.group_name}")
            print(f"     ID: {group.group_id}, Members: {group.member_count}")
    
    print(f"\n💾 Full results saved to: downloads/search_results.json")


if __name__ == "__main__":
    main()
