from scraper import Scraper
from processor import DataProcessor
from analyzer import DataAnalyzer
from db_handler import DatabaseHandler


def main():
    print("=" * 60)
    print("PRODUCT INSIGHTS PROJECT - FULL PIPELINE")
    print("=" * 60)

    # 1. Web Scraping
    print("\n[1/4] Starting Web Scraping...")
    scraper = Scraper()
    scraper.scrape()          

    # 2. Data Cleaning & Processing
    print("\n[2/4] Starting Data Processing...")
    processor = DataProcessor()
    processor.process_data()

    # 3. Analysis + Visualization
    print("\n[3/4] Starting Analysis & Visualization...")
    analyzer = DataAnalyzer()
    analyzer.run_full_analysis()

    # 4. Database Integration
    print("\n[4/4] Starting Database Integration...")
    db = DatabaseHandler()
    db.run()

    print("\n" + "=" * 60)
    print("FULL PROJECT COMPLETED SUCCESSFULLY!")
    print("=" * 60)


if __name__ == "__main__":
    main()