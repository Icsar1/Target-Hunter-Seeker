#!/usr/bin/env python3
"""
Пример 2: Фильтрация групп по минус-словам и размеру
Usage: python run_filter.py --input search_results.json --output filtered.json
"""

import sys
import json
import argparse
from pathlib import Path
from target_hunter_scraper import TargetHunterScraper

def main():
    parser = argparse.ArgumentParser(description="Filter Target Hunter groups")
    parser.add_argument("--input", default="downloads/search_results.json",
                       help="Input file with search results")
    parser.add_argument("--output", default="downloads/filtered_results.json",
                       help="Output file for filtered results")
    parser.add_argument("--min-size", type=int, default=100,
                       help="Minimum group size")
    parser.add_argument("--max-size", type=int, default=50000,
                       help="Maximum group size")
    parser.add_argument("--export-format", choices=["json", "csv", "txt"],
                       default="json", help="Export format")
    
    args = parser.parse_args()
    
    # Check input file
    if not Path(args.input).exists():
        print(f"❌ Input file not found: {args.input}")
        sys.exit(1)
    
    print(f"📂 Loading from: {args.input}")
    
    # Initialize scraper
    scraper = TargetHunterScraper(use_browser=False)
    
    # Load results
    with open(args.input, 'r', encoding='utf-8') as f:
        data = json.load(f)
        scraper.search_results = [
            type('TargetGroup', (), item)() 
            for item in data.get('audiences', [])
        ]
    
    print(f"📊 Loaded {len(scraper.search_results)} groups\n")
    
    # Filter by minus-words
    print("🚫 Applying minus-words filter...")
    filtered = scraper.filter_groups_by_minus_words()
    
    # Filter by size
    print(f"📏 Filtering by size: {args.min_size}-{args.max_size}...")
    size_filtered = scraper.filter_by_size(filtered, args.min_size, args.max_size)
    
    # Export
    print(f"\n💾 Exporting to: {args.output}")
    scraper.export_results(args.export_format, args.output)
    
    print(f"✅ Done! {len(size_filtered)} groups after filtering")


if __name__ == "__main__":
    main()
