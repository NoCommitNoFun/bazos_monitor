#!/usr/bin/env python3
"""
Test skript pre viacero kategórií s CPU filtrom
"""
import logging
from scraper import AdScraper
from database import AdDatabase
from notifier import Notifier
from config import Config
from cpu_filter import CPUFilter
from gpu_filter import GPUFilter

# Nastavenie logovania
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

print("="*60)
print("TEST VIACERÝCH KATEGÓRIÍ S CPU FILTROM")
print("="*60)

# Zobrazenie konfigurácie
Config.display()

# Inicializácia
database = AdDatabase(Config.DB_PATH)
notifier = Notifier(Config())
cpu_filter = CPUFilter()
gpu_filter = GPUFilter(min_vram_gb=8)

all_new_ads = []

# Prejdeme všetky kategórie s limitom 2 stránky
for i, category in enumerate(Config.CATEGORIES):  # Všetky kategórie
    logger.info(f"\n{'='*60}")
    logger.info(f"Kategória {i+1}/{len(Config.CATEGORIES)}: {category['name']}")
    logger.info(f"{'='*60}")
    
    # Vytvoríme scraper pre túto kategóriu
    scraper = AdScraper(category['url'])
    
    # Stiahnutie inzerátov (max 2 stránky pre test)
    current_ads = scraper.fetch_ads(max_pages=2)
    logger.info(f"Stiahnutých {len(current_ads)} inzerátov z {category['name']}")
    
    # Aplikujeme filter ak je definovaný
    if category['filter'] == 'cpu_6core':
        logger.info("Aplikujem CPU filter (6+ jadier)...")
        filtered_ads = cpu_filter.filter_ads(current_ads)
        logger.info(f"Po filtrovaní ostalo {len(filtered_ads)}/{len(current_ads)} inzerátov")
        current_ads = filtered_ads
    elif category['filter'] == 'gpu_8gb':
        logger.info("Aplikujem GPU filter (8GB+ VRAM)...")
        filtered_ads = gpu_filter.filter_ads(current_ads)
        logger.info(f"Po filtrovaní ostalo {len(filtered_ads)}/{len(current_ads)} inzerátov")
        current_ads = filtered_ads
    
    # Pridáme kategóriu do každého inzerátu
    for ad in current_ads:
        ad['category'] = category['name']
    
    # Kontrola nových inzerátov
    new_ads = database.get_new_ads(current_ads)
    
    if new_ads:
        logger.info(f"✓ Nájdených {len(new_ads)} nových inzerátov v {category['name']}!")
        all_new_ads.extend(new_ads)
    else:
        logger.info(f"✗ Žiadne nové inzeráty v {category['name']}")

# Výsledky
print("\n" + "="*60)
print("VÝSLEDKY TESTU")
print("="*60)
print(f"Celkom nájdených: {len(all_new_ads)} nových inzerátov")

if all_new_ads:
    # Zoskupenie po kategóriách
    by_category = {}
    for ad in all_new_ads:
        cat = ad.get('category', 'Neznáma')
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(ad)
    
    for cat, ads in by_category.items():
        print(f"\n  >> {cat}: {len(ads)} inzeratov")
        # Ukážeme prvé 5
        for i, ad in enumerate(ads[:5], 1):
            print(f"     {i}. {ad['title'][:60]}... ({ad['price']})")
    
    # Poslanie notifikácie
    print("\n" + "="*60)
    notifier.notify_new_ads(all_new_ads)
    
    # Uloženie
    database.save_ads(all_new_ads)
    print(f">> Ulozenych {len(all_new_ads)} inzeratov do databazy")

database.close()
print("\n" + "="*60)
print("Test ukončený")
print("="*60)
