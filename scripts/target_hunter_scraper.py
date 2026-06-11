"""
Target Hunter Audience Scraper
Автоматизирует поиск, фильтрацию и анализ VK аудиторий через Target Hunter

Workflow:
1. Search groups by keywords
2. Apply minus-words filter
3. Extract competitor groups
4. Analyze target audiences in groups
5. Export cleaned audience IDs
"""

import time
import json
import csv
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Set
from dataclasses import dataclass, asdict
import logging

# For browser automation (install: pip install selenium)
try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.chrome.options import Options
    HAS_SELENIUM = True
except ImportError:
    HAS_SELENIUM = False

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class TargetGroup:
    """VK Group/Community data from Target Hunter"""
    group_id: int
    group_name: str
    group_url: str
    member_count: int
    last_post_date: str
    match_percentage: float = None  # For analysis results
    source: str = "search"  # search, analysis, filter
    
    def to_dict(self):
        return asdict(self)


class TargetHunterScraper:
    """Main scraper class for Target Hunter automation"""
    
    BASE_URL = "https://vk.targethunter.ru"
    SEARCH_URL = f"{BASE_URL}/search/groups/query"
    FILTER_URL = f"{BASE_URL}/tools/group_filter"
    ANALYSIS_URL = f"{BASE_URL}/analysis/group"
    
    def __init__(self, use_browser: bool = True, headless: bool = False):
        """
        Initialize scraper
        
        Args:
            use_browser: Use Selenium for browser automation (recommended)
            headless: Run browser in headless mode
        """
        self.use_browser = use_browser and HAS_SELENIUM
        self.driver = None
        self.headless = headless
        self.wait_timeout = 10
        
        # Data storage
        self.search_results: List[TargetGroup] = []
        self.filtered_results: List[TargetGroup] = []
        self.competitor_groups: List[TargetGroup] = []
        self.target_audiences: Dict[str, List] = {}
        
        # Configuration
        self.config = self._load_config()
        
        if self.use_browser:
            self._init_browser()
    
    def _load_config(self) -> Dict:
        """Load configuration from file or use defaults"""
        config_path = Path("target_hunter_config.json")
        if config_path.exists():
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # Default config
        return {
            "minus_words": [
                "купить", "продам", "продаж", "скачать", "бесплатно",
                "реклама", "спам", "бот", "администратор", "модератор",
                "заработок", "деньги", "ссылка", "сайт", "магазин"
            ],
            "min_group_size": 100,
            "max_group_size": 50000,
            "min_last_post_days": 7,
            "analysis_output_count": 10000,
            "pause_between_requests": 1.0
        }
    
    def _init_browser(self):
        """Initialize Selenium WebDriver"""
        if not HAS_SELENIUM:
            logger.warning("Selenium not installed. Install with: pip install selenium")
            self.use_browser = False
            return
        
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument("--headless")
        
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("user-agent=Mozilla/5.0")
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            logger.info("✓ Browser initialized")
        except Exception as e:
            logger.error(f"✗ Failed to initialize browser: {e}")
            self.use_browser = False
    
    def search_groups(self, keywords: List[str], output_file: str = None) -> List[TargetGroup]:
        """
        Search for VK groups by keywords
        
        Args:
            keywords: List of search keywords
            output_file: Optional file to save results
        
        Returns:
            List of found groups
        """
        logger.info(f"🔍 Searching for {len(keywords)} keyword(s)...")
        
        all_results = []
        
        for keyword in keywords:
            logger.info(f"  Keyword: '{keyword}'")
            
            if self.use_browser:
                results = self._search_via_browser(keyword)
            else:
                results = self._search_via_api(keyword)
            
            all_results.extend(results)
            time.sleep(self.config["pause_between_requests"])
        
        # Remove duplicates
        unique_results = self._deduplicate_groups(all_results)
        self.search_results = unique_results
        
        logger.info(f"✓ Found {len(unique_results)} unique groups")
        
        if output_file:
            self._save_results(unique_results, output_file)
        
        return unique_results
    
    def _search_via_browser(self, keyword: str) -> List[TargetGroup]:
        """Search using Selenium browser"""
        if not self.driver:
            return []
        
        try:
            # Navigate to search
            search_url = f"{self.SEARCH_URL}?q={keyword}"
            self.driver.get(search_url)
            
            # Wait for results to load
            wait = WebDriverWait(self.driver, self.wait_timeout)
            wait.until(EC.presence_of_all_elements_located(
                (By.CLASS_NAME, "group-item")  # Adjust selector as needed
            ))
            
            # Extract groups
            results = []
            group_elements = self.driver.find_elements(By.CLASS_NAME, "group-item")
            
            for element in group_elements:
                try:
                    group_data = self._extract_group_data(element)
                    if group_data:
                        results.append(group_data)
                except Exception as e:
                    logger.warning(f"Error extracting group data: {e}")
            
            return results
        
        except Exception as e:
            logger.error(f"Search error for '{keyword}': {e}")
            return []
    
    def _search_via_api(self, keyword: str) -> List[TargetGroup]:
        """Fallback: Search using API (if available)"""
        logger.warning("API search not yet implemented. Use browser mode.")
        return []
    
    def _extract_group_data(self, element) -> TargetGroup:
        """
        Extract group info from HTML element
        
        Structure:
        <div style="display: inline-block;...">
            <span class="filter-minus-key" data-key="keyword">Name</span>
            <a href="..." target="_blank">18365482</a>  <!-- ID -->
        </div>
        """
        try:
            # Extract name from filter-minus-key spans
            name_spans = element.find_elements(By.CLASS_NAME, "filter-minus-key")
            group_name = " ".join([span.text for span in name_spans])
            
            # Extract ID from link
            try:
                link = element.find_element(By.CSS_SELECTOR, "a[target='_blank']")
                group_id = int(link.text)
            except:
                group_id = None
            
            if not group_id or not group_name:
                return None
            
            group_url = f"https://vk.ru/club{group_id}"
            
            return TargetGroup(
                group_id=group_id,
                group_name=group_name,
                group_url=group_url,
                member_count=0,  # Will be filled from CSV or other source
                last_post_date="unknown",
                source="search"
            )
        except Exception as e:
            logger.warning(f"Could not extract group data: {e}")
            return None
    
    def _deduplicate_groups(self, groups: List[TargetGroup]) -> List[TargetGroup]:
        """Remove duplicate groups by ID"""
        seen_ids: Set[int] = set()
        unique_groups = []
        
        for group in groups:
            if group.group_id not in seen_ids:
                unique_groups.append(group)
                seen_ids.add(group.group_id)
        
        return unique_groups
    
    def filter_groups_by_minus_words(self, 
                                     groups: List[TargetGroup] = None,
                                     minus_words: List[str] = None) -> List[TargetGroup]:
        """
        Filter groups by minus-words
        
        Args:
            groups: Groups to filter (uses search_results if None)
            minus_words: Words to exclude (uses config if None)
        
        Returns:
            Filtered groups
        """
        if groups is None:
            groups = self.search_results
        if minus_words is None:
            minus_words = self.config["minus_words"]
        
        logger.info(f"🚫 Filtering {len(groups)} groups with {len(minus_words)} minus-words...")
        
        filtered = []
        for group in groups:
            # Check if any minus-word appears in group name or description
            should_exclude = any(
                word.lower() in group.group_name.lower()
                for word in minus_words
            )
            
            if not should_exclude:
                filtered.append(group)
        
        removed_count = len(groups) - len(filtered)
        logger.info(f"✓ Kept {len(filtered)} groups (removed {removed_count})")
        
        self.filtered_results = filtered
        return filtered
    
    def filter_by_size(self,
                      groups: List[TargetGroup] = None,
                      min_size: int = None,
                      max_size: int = None) -> List[TargetGroup]:
        """Filter groups by member count"""
        if groups is None:
            groups = self.filtered_results or self.search_results
        if min_size is None:
            min_size = self.config["min_group_size"]
        if max_size is None:
            max_size = self.config["max_group_size"]
        
        logger.info(f"📊 Filtering by size: {min_size}-{max_size} members...")
        
        filtered = [
            g for g in groups
            if min_size <= g.member_count <= max_size
        ]
        
        logger.info(f"✓ {len(filtered)} groups match size criteria")
        return filtered
    
    def select_competitor_groups(self, 
                                groups: List[TargetGroup] = None,
                                count: int = 5) -> List[TargetGroup]:
        """
        Select active competitor groups for analysis
        User selects manually, but this prepares candidates
        """
        if groups is None:
            groups = self.filtered_results or self.search_results
        
        logger.info(f"⭐ Selecting top {count} competitor candidates...")
        
        # Sort by member count (more active = larger groups typically)
        sorted_groups = sorted(groups, key=lambda g: g.member_count, reverse=True)
        candidates = sorted_groups[:count]
        
        logger.info("Top candidates:")
        for i, group in enumerate(candidates, 1):
            logger.info(f"  {i}. {group.group_name} ({group.member_count} members)")
        
        self.competitor_groups = candidates
        return candidates
    
    def set_analysis_groups(self, group_ids: List[int]):
        """
        Set which groups to use for audience analysis
        User manually selects 5 competitor groups
        """
        self.competitor_groups = [
            g for g in self.search_results + self.filtered_results
            if g.group_id in group_ids
        ]
        logger.info(f"✓ Set {len(self.competitor_groups)} groups for analysis")
    
    def analyze_target_audience(self, 
                               competitor_group_ids: List[int],
                               min_group_size: int = 100,
                               max_group_size: int = 50000,
                               output_count: int = 10000) -> Dict:
        """
        Analyze target audience based on competitor groups
        This would typically be done via browser automation
        """
        logger.info(f"🎯 Analyzing audience from {len(competitor_group_ids)} competitor groups...")
        logger.info(f"   Settings: {min_group_size}-{max_group_size} members, output: {output_count}")
        
        if self.use_browser and self.driver:
            results = self._analyze_via_browser(
                competitor_group_ids,
                min_group_size,
                max_group_size,
                output_count
            )
        else:
            logger.warning("Browser analysis not available. Manual step required.")
            results = {}
        
        self.target_audiences = results
        return results
    
    def _analyze_via_browser(self, group_ids: List[int], 
                            min_size: int, max_size: int, 
                            output_count: int) -> Dict:
        """
        Execute analysis via browser
        
        Steps:
        1. Navigate to /analysis/group
        2. Inject group IDs into textarea (one per line)
        3. Set filters: group size, output limit
        4. Extract results
        """
        try:
            self.driver.get(self.ANALYSIS_URL)
            wait = WebDriverWait(self.driver, self.wait_timeout)
            
            logger.info(f"Injecting {len(group_ids)} competitor groups...")
            
            # Wait for textarea to be present
            textarea = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "textarea[name='vk_users_array_id-task']")
                )
            )
            
            # Clear and inject group IDs (one per line with vk.ru/club prefix)
            competitor_ids_text = "\n".join([
                f"https://vk.ru/club{gid}" for gid in group_ids
            ])
            
            textarea.clear()
            textarea.send_keys(competitor_ids_text)
            logger.info(f"✓ Injected {len(group_ids)} groups to textarea")
            
            # TODO: Set filters (size, output limit) and trigger analysis
            # This requires finding the right buttons/inputs
            
            logger.info("📋 Next: Configure filters and run analysis manually in browser")
            return {"status": "configured", "groups": len(group_ids)}
        
        except Exception as e:
            logger.error(f"Analysis error: {e}")
            return {}
    
    def export_results(self, 
                      output_format: str = "json",
                      output_file: str = None) -> str:
        """
        Export final results
        
        Args:
            output_format: 'json', 'csv', or 'txt'
            output_file: Output file path
        
        Returns:
            File path or data as string
        """
        if output_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"target_hunter_audiences_{timestamp}"
            if output_format == "json":
                output_file = f"downloads/{filename}.json"
            elif output_format == "csv":
                output_file = f"downloads/{filename}.csv"
            else:
                output_file = f"downloads/{filename}.txt"
        
        # Ensure downloads directory exists
        Path(output_file).parent.mkdir(parents=True, exist_ok=True)
        
        # Use filtered/analyzed results or search results
        data = self.filtered_results or self.search_results
        
        if output_format == "json":
            return self._export_json(data, output_file)
        elif output_format == "csv":
            return self._export_csv(data, output_file)
        else:
            return self._export_txt(data, output_file)
    
    def _export_json(self, groups: List[TargetGroup], filepath: str) -> str:
        """Export as JSON"""
        data = {
            "export_date": datetime.now().isoformat(),
            "total_count": len(groups),
            "audiences": [g.to_dict() for g in groups]
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"✓ Exported to {filepath}")
        return filepath
    
    def _export_csv(self, groups: List[TargetGroup], filepath: str) -> str:
        """Export as CSV"""
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['group_id', 'group_name', 'member_count', 'source'])
            writer.writeheader()
            for group in groups:
                writer.writerow({
                    'group_id': group.group_id,
                    'group_name': group.group_name,
                    'member_count': group.member_count,
                    'source': group.source
                })
        
        logger.info(f"✓ Exported to {filepath}")
        return filepath
    
    def _export_txt(self, groups: List[TargetGroup], filepath: str) -> str:
        """Export as plain text (IDs only)"""
        with open(filepath, 'w', encoding='utf-8') as f:
            for group in groups:
                f.write(f"{group.group_id}\n")
        
        logger.info(f"✓ Exported {len(groups)} IDs to {filepath}")
        return filepath
    
    def _save_results(self, groups: List[TargetGroup], filepath: str):
        """Save results to file"""
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(
                [g.to_dict() for g in groups],
                f,
                ensure_ascii=False,
                indent=2
            )
        
        logger.info(f"✓ Saved {len(groups)} groups to {filepath}")
    
    def import_csv(self, csv_filepath: str) -> List[TargetGroup]:
        """
        Import groups from Target Hunter CSV export
        
        CSV Format (from Target Hunter):
        ID | Ссылка | Название | Участников | Тип (Паблик/группа) | Тип (Открытое/закрытое)
        """
        logger.info(f"📥 Importing from CSV: {csv_filepath}")
        
        try:
            groups = []
            with open(csv_filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter='\t')
                
                for row in reader:
                    try:
                        group_id = int(row.get('ID', 0))
                        group_name = row.get('Название', 'Unknown')
                        members_str = row.get('Участников', '0')
                        member_count = int(''.join(filter(str.isdigit, members_str)))
                        link = row.get('Ссылка', '')
                        
                        if group_id > 0:
                            groups.append(TargetGroup(
                                group_id=group_id,
                                group_name=group_name,
                                group_url=link,
                                member_count=member_count,
                                last_post_date="unknown",
                                source="csv_import"
                            ))
                    except Exception as e:
                        logger.warning(f"Error parsing row: {e}")
            
            logger.info(f"✓ Imported {len(groups)} groups from CSV")
            self.search_results = groups
            return groups
        
        except Exception as e:
            logger.error(f"Failed to import CSV: {e}")
            return []
    
    def close(self):
        """Close browser"""
        if self.driver:
            self.driver.quit()
            logger.info("✓ Browser closed")


def main():
    """Example usage"""
    
    # Initialize scraper with browser automation
    scraper = TargetHunterScraper(use_browser=False)  # Set to True if Selenium installed
    
    # ===== WORKFLOW OPTION 1: Via Browser Automation =====
    # keywords = ["компьютеры", "PC Gaming", "Компьютерный магазин"]
    # search_results = scraper.search_groups(keywords, "searches/search_results.json")
    
    # ===== WORKFLOW OPTION 2: Via CSV Import (Recommended) =====
    # 1. Download CSV from Target Hunter search results
    csv_path = "downloads/target_hunter_export.csv"  # Replace with your CSV file
    
    if Path(csv_path).exists():
        # Import from CSV
        groups = scraper.import_csv(csv_path)
        
        # Filter by minus-words
        filtered = scraper.filter_groups_by_minus_words()
        
        # Filter by size
        size_filtered = scraper.filter_by_size(filtered, min_size=100, max_size=50000)
        
        # Select competitors
        competitors = scraper.select_competitor_groups(size_filtered, count=5)
        
        # Export results
        scraper.export_results("txt", "downloads/competitor_group_ids.txt")
        scraper.export_results("json", "downloads/filtered_groups.json")
        
        print("\n✅ Workflow completed!")
        print(f"  - Found: {len(groups)} groups")
        print(f"  - After filters: {len(size_filtered)} groups")
        print(f"  - Top competitors: {len(competitors)} groups")
    else:
        print(f"❌ CSV file not found: {csv_path}")
        print("   1. Go to: https://vk.targethunter.ru/search/groups/query")
        print("   2. Search and click 'CSV' to download results")
        print("   3. Place the file in: downloads/target_hunter_export.csv")
        print("   4. Run this script again")
    
    scraper.close()


if __name__ == "__main__":
    main()
