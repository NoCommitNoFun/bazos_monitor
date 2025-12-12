"""
Testovací skript pre overenie scrapera
"""
from scraper import AdScraper
from config import Config
import logging

# Nastavenie logovania
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def test_scraper():
    """Otestuje scraper na Bazos.cz"""
    print("="*60)
    print("TESTOVANIE SCRAPERA PRE BAZOS.CZ")
    print("="*60)
    
    config = Config()
    config.display()
    
    scraper = AdScraper(config.TARGET_URL)
    
    print("Sťahujem inzeráty...")
    ads = scraper.fetch_ads()
    
    print(f"\n✅ Nájdených {len(ads)} inzerátov\n")
    
    if ads:
        print("="*60)
        print("PRVÝCH 5 INZERÁTOV:")
        print("="*60)
        
        for i, ad in enumerate(ads[:5], 1):
            print(f"\n{i}. {ad['title']}")
            print(f"   ID: {ad['id']}")
            print(f"   Cena: {ad['price']}")
            print(f"   Lokalita: {ad.get('location', 'N/A')}")
            print(f"   URL: {ad['url']}")
            if ad.get('description'):
                desc = ad['description'][:100]
                print(f"   Popis: {desc}...")
    else:
        print("⚠️ Neboli nájdené žiadne inzeráty!")
        print("Skontrolujte:")
        print("1. URL v config.py")
        print("2. CSS selektory v scraper.py")
        print("3. Pripojenie k internetu")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    test_scraper()
