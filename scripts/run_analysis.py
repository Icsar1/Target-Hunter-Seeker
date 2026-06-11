#!/usr/bin/env python3
"""
Пример 3: Выбор конкурентов и подготовка анализа
Usage: python run_analysis.py --competitors 123456 234567 345678 ...
"""

import sys
import json
import argparse
from pathlib import Path
from target_hunter_scraper import TargetHunterScraper

def main():
    parser = argparse.ArgumentParser(description="Prepare competitor analysis")
    parser.add_argument("--competitors", nargs="+", type=int, required=True,
                       help="IDs of competitor groups (5 recommended)")
    parser.add_argument("--min-size", type=int, default=100,
                       help="Min group size for audience search")
    parser.add_argument("--max-size", type=int, default=50000,
                       help="Max group size for audience search")
    parser.add_argument("--output-limit", type=int, default=10000,
                       help="Max people to show in analysis")
    parser.add_argument("--export", action="store_true",
                       help="Export settings to file")
    
    args = parser.parse_args()
    
    print("⭐ Competitor Analysis Setup\n")
    
    print(f"Competitor Group IDs: {args.competitors}")
    print(f"  Count: {len(args.competitors)}")
    print(f"  Recommended: 5 groups\n")
    
    if len(args.competitors) > 5:
        print("⚠️  Warning: Usually 5-7 competitors is optimal")
    
    print(f"Analysis Settings:")
    print(f"  Group size range: {args.min_size}-{args.max_size} members")
    print(f"  Output limit: {args.output_limit} people")
    print()
    
    # Initialize scraper
    scraper = TargetHunterScraper(use_browser=False)
    scraper.set_analysis_groups(args.competitors)
    
    # Prepare analysis
    print("🔧 Preparing analysis...\n")
    
    # Show next steps
    print("📋 Next steps:\n")
    print("1. Go to: https://vk.targethunter.ru/analysis/group")
    print("2. Input the following competitor groups:")
    for gid in args.competitors:
        print(f"   - {gid}")
    print(f"\n3. Set filters:")
    print(f"   - Group size: {args.min_size} to {args.max_size} members")
    print(f"   - Output: {args.output_limit} people")
    print(f"\n4. Run analysis")
    print(f"\n5. Review results and categorize by group type/niche")
    print(f"\n6. Export final audience IDs\n")
    
    # Export settings if requested
    if args.export:
        settings = {
            "analysis_type": "target_hunter",
            "competitor_groups": args.competitors,
            "filters": {
                "min_group_size": args.min_size,
                "max_group_size": args.max_size,
                "output_limit": args.output_limit
            },
            "created": __import__('datetime').datetime.now().isoformat()
        }
        
        output_file = "downloads/analysis_settings.json"
        Path(output_file).parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(settings, f, ensure_ascii=False, indent=2)
        
        print(f"💾 Settings saved to: {output_file}")


if __name__ == "__main__":
    main()
