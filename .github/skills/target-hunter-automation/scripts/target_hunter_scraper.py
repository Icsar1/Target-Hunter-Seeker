"""
Target Hunter CSV Scraper - Parse, filter, and export VK group audiences
"""

import csv
import json
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import List, Set, Dict, Any


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class TargetGroup:
    """Represents a VK group/community for targeting"""
    group_id: int
    group_name: str
    group_url: str
    member_count: int
    last_post_date: str = None
    match_percentage: float = 0.0
    source: str = "target_hunter"


class TargetHunterScraper:
    """Main scraper for Target Hunter CSV data"""
    
    def __init__(self, config_path: str = None):
        """
        Initialize scraper with optional config file
        
        Args:
            config_path: Path to target_hunter_config.json
        """
        self.groups: List[TargetGroup] = []
        self.config = self._load_config(config_path)
        self.minus_words = self.config.get('minus_words', [])
        
    def _load_config(self, config_path: str = None) -> Dict[str, Any]:
        """Load configuration from JSON file"""
        if config_path is None:
            config_path = Path(__file__).parent / 'target_hunter_config.json'
        
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
                logger.info(f"✓ Configuration loaded from {config_path}")
                return config
        except FileNotFoundError:
            logger.warning(f"Config not found, using defaults")
            return {
                'minus_words': [],
                'min_group_size': 100,
                'max_group_size': 50000,
                'analysis_output_count': 10000
            }
    
    def import_csv(self, filepath: str) -> int:
        """
        Import Target Hunter CSV export
        
        Args:
            filepath: Path to CSV file (tab-delimited)
            
        Returns:
            Number of groups imported
        """
        self.groups = []
        
        try:
            with open(filepath, 'r', encoding='utf-8-sig') as f:
                # Try tab-delimited first (Target Hunter format)
                try:
                    f.seek(0)
                    reader = csv.DictReader(f, delimiter='\t')
                    
                    for row in reader:
                        try:
                            group = TargetGroup(
                                group_id=int(row.get('ID', '').strip()),
                                group_name=row.get('Название', '').strip(),
                                group_url=row.get('Ссылка', '').strip(),
                                member_count=int(row.get('Участников', '0').replace(' ', '')),
                                last_post_date=None,
                                source='target_hunter'
                            )
                            if group.group_id > 0:  # Valid ID
                                self.groups.append(group)
                        except (ValueError, KeyError) as e:
                            logger.debug(f"Skipping invalid row: {e}")
                            continue
                    
                    if self.groups:
                        logger.info(f"✓ Imported {len(self.groups)} groups from CSV")
                        self._deduplicate_groups()
                        return len(self.groups)
                    
                except Exception:
                    # Fall back to comma-delimited
                    f.seek(0)
                    reader = csv.DictReader(f)
                    
                    for row in reader:
                        try:
                            group = TargetGroup(
                                group_id=int(row.get('ID', '').strip()),
                                group_name=row.get('Название', '').strip(),
                                group_url=row.get('Ссылка', '').strip(),
                                member_count=int(row.get('Участников', '0').replace(' ', '')),
                                source='target_hunter'
                            )
                            if group.group_id > 0:
                                self.groups.append(group)
                        except (ValueError, KeyError):
                            continue
                    
                    logger.info(f"✓ Imported {len(self.groups)} groups from CSV (comma-delimited)")
                    self._deduplicate_groups()
                    return len(self.groups)
        
        except FileNotFoundError:
            logger.error(f"✗ CSV file not found: {filepath}")
            return 0
    
    def _deduplicate_groups(self):
        """Remove duplicate groups by ID"""
        seen_ids: Set[int] = set()
        deduplicated = []
        
        for group in self.groups:
            if group.group_id not in seen_ids:
                deduplicated.append(group)
                seen_ids.add(group.group_id)
        
        if len(deduplicated) < len(self.groups):
            logger.info(f"Removed {len(self.groups) - len(deduplicated)} duplicates")
            self.groups = deduplicated
    
    def filter_groups_by_minus_words(self, groups: List[TargetGroup] = None, 
                                     minus_words: List[str] = None) -> List[TargetGroup]:
        """
        Filter out groups matching minus-words
        
        Args:
            groups: List to filter (uses self.groups if None)
            minus_words: Words to filter out (uses self.minus_words if None)
            
        Returns:
            Filtered list of groups
        """
        if groups is None:
            groups = self.groups
        if minus_words is None:
            minus_words = self.minus_words
        
        if not minus_words:
            logger.warning("No minus-words configured")
            return groups
        
        minus_words_lower = [w.lower() for w in minus_words]
        filtered = []
        
        for group in groups:
            name_lower = group.group_name.lower()
            
            # Check if any minus-word is in the name
            has_minus_word = any(word in name_lower for word in minus_words_lower)
            
            if not has_minus_word:
                filtered.append(group)
        
        logger.info(f"✓ Filtered from {len(groups)} to {len(filtered)} groups")
        self.groups = filtered
        return filtered
    
    def filter_by_size(self, min_size: int = None, max_size: int = None,
                      groups: List[TargetGroup] = None) -> List[TargetGroup]:
        """
        Filter groups by member count
        
        Args:
            min_size: Minimum members (default from config)
            max_size: Maximum members (default from config)
            groups: List to filter (uses self.groups if None)
            
        Returns:
            Filtered list
        """
        if min_size is None:
            min_size = self.config.get('min_group_size', 100)
        if max_size is None:
            max_size = self.config.get('max_group_size', 50000)
        if groups is None:
            groups = self.groups
        
        filtered = [g for g in groups if min_size <= g.member_count <= max_size]
        
        logger.info(f"✓ Filtered by size ({min_size}-{max_size}): {len(filtered)} groups")
        self.groups = filtered
        return filtered
    
    def select_competitor_groups(self, count: int = 5, 
                                groups: List[TargetGroup] = None) -> List[TargetGroup]:
        """
        Select top competitor groups by member count
        
        Args:
            count: Number of competitors to select
            groups: List to select from (uses self.groups if None)
            
        Returns:
            Top competitors
        """
        if groups is None:
            groups = self.groups
        
        # Sort by member count descending
        sorted_groups = sorted(groups, key=lambda g: g.member_count, reverse=True)
        
        # Select top count
        competitors = sorted_groups[:count]
        
        logger.info(f"✓ Selected {len(competitors)} top competitors")
        return competitors
    
    def export_results(self, format: str = 'json', filepath: str = None,
                      groups: List[TargetGroup] = None) -> str:
        """
        Export results in various formats
        
        Args:
            format: 'json', 'csv', or 'txt'
            filepath: Custom output path
            groups: Groups to export (uses self.groups if None)
            
        Returns:
            Path to exported file
        """
        if groups is None:
            groups = self.groups
        
        output_dir = Path(__file__).parent / 'downloads'
        output_dir.mkdir(exist_ok=True)
        
        if filepath is None:
            if format == 'json':
                filepath = output_dir / 'filtered_full.json'
            elif format == 'csv':
                filepath = output_dir / 'filtered_groups.csv'
            elif format == 'txt':
                filepath = output_dir / 'all_group_ids.txt'
        
        filepath = Path(filepath)
        
        if format == 'json':
            data = [
                {
                    'id': g.group_id,
                    'name': g.group_name,
                    'url': g.group_url,
                    'members': g.member_count
                }
                for g in groups
            ]
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        
        elif format == 'csv':
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=['ID', 'Name', 'URL', 'Members'])
                writer.writeheader()
                for g in groups:
                    writer.writerow({
                        'ID': g.group_id,
                        'Name': g.group_name,
                        'URL': g.group_url,
                        'Members': g.member_count
                    })
        
        elif format == 'txt':
            with open(filepath, 'w', encoding='utf-8') as f:
                for g in groups:
                    f.write(f"{g.group_id}\n")
        
        logger.info(f"✓ Exported {len(groups)} groups to {filepath}")
        return str(filepath)
    
    def get_group_ids(self, groups: List[TargetGroup] = None) -> List[int]:
        """Get just the IDs from groups"""
        if groups is None:
            groups = self.groups
        return [g.group_id for g in groups]
    
    def print_summary(self, groups: List[TargetGroup] = None):
        """Print summary of groups"""
        if groups is None:
            groups = self.groups
        
        if not groups:
            logger.info("No groups to summarize")
            return
        
        total_members = sum(g.member_count for g in groups)
        avg_members = total_members / len(groups) if groups else 0
        
        logger.info(f"\n{'='*50}")
        logger.info(f"SUMMARY: {len(groups)} groups")
        logger.info(f"Total members: {total_members:,}")
        logger.info(f"Average members: {avg_members:,.0f}")
        logger.info(f"Min members: {min(g.member_count for g in groups):,}")
        logger.info(f"Max members: {max(g.member_count for g in groups):,}")
        logger.info(f"{'='*50}\n")


def main():
    """Example usage"""
    scraper = TargetHunterScraper()
    
    # Import CSV
    csv_file = Path(__file__).parent / 'downloads' / 'search_export.csv'
    if csv_file.exists():
        scraper.import_csv(str(csv_file))
        
        # Filter
        scraper.filter_groups_by_minus_words()
        scraper.filter_by_size()
        
        # Get competitors
        competitors = scraper.select_competitor_groups(5)
        
        # Export
        scraper.export_results('txt')
        scraper.export_results('json')
        
        # Summary
        scraper.print_summary()
    else:
        logger.error(f"CSV not found at {csv_file}")


if __name__ == '__main__':
    main()
