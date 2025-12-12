"""
Test pre kategóriu RAM
"""
from config import Config
from scraper import AdScraper

def test_ram_category():
    """Testuje sťahovanie RAM inzerátov"""
    print("\n" + "="*60)
    print("TEST RAM KATEGÓRIE")
    print("="*60)
    
    # Nájdeme RAM kategóriu
    ram_cat = [c for c in Config.CATEGORIES if c['name'] == 'RAM'][0]
    print(f"\nKategória: {ram_cat['name']}")
    print(f"URL: {ram_cat['url']}")
    print(f"Filter: {ram_cat['filter']}")
    
    scraper = AdScraper(ram_cat['url'])
    
    # Stiahneme prvé 2 stránky
    print("\nSťahujem prvé 2 stránky...")
    ads = scraper.fetch_ads(max_pages=2)
    
    print(f"\n{'='*60}")
    print(f"NÁJDENÝCH {len(ads)} RAM INZERÁTOV")
    print("="*60)
    
    # Zobrazíme prvých 15 inzerátov
    for i, ad in enumerate(ads[:15], 1):
        print(f"\n{i}. {ad['title']}")
        print(f"   Cena: {ad['price']}")
        print(f"   Lokalita: {ad['location']}")
    
    if len(ads) > 15:
        print(f"\n... a ďalších {len(ads) - 15} inzerátov")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    test_ram_category()
