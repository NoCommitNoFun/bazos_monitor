"""
Hlavný skript pre monitorovanie nových inzerátov
"""
import time
import logging
from scraper import AdScraper
from database import AdDatabase
from notifier import Notifier
from config import Config
from cpu_filter import CPUFilter
from gpu_filter import GPUFilter
from price_tracker import PriceTracker

# Nastavenie logovania
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('ad_monitor.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def main():
    """Hlavná funkcia pre monitorovanie inzerátov"""
    logger.info("Spúšťam monitoring inzerátov...")
    
    # Inicializácia komponentov
    config = Config()
    database = AdDatabase(config.DB_PATH)
    notifier = Notifier(config)
    cpu_filter = CPUFilter()
    gpu_filter = GPUFilter(min_vram_gb=8)
    
    try:
        while True:
            logger.info("Kontrolujem nové inzeráty vo všetkých kategóriách...")
            
            all_new_ads = []
            all_price_drops = []
            price_tracker = PriceTracker(database)
            
            # Prejdeme všetky kategórie
            for category in config.CATEGORIES:
                logger.info(f"\n{'='*60}")
                logger.info(f"Kategória: {category['name']}")
                logger.info(f"{'='*60}")
                
                # Vytvoríme scraper pre túto kategóriu
                scraper = AdScraper(category['url'])
                
                # Stiahnutie inzerátov (vrátane všetkých stránok)
                current_ads = scraper.fetch_ads(max_pages=config.MAX_PAGES)
                logger.info(f"Stiahnutých {len(current_ads)} inzerátov z {category['name']}")
                
                # Aplikujeme filter ak je definovaný
                if category['filter'] == 'cpu_6core':
                    logger.info("Aplikujem CPU filter (6+ jadier)...")
                    current_ads = cpu_filter.filter_ads(current_ads)
                    logger.info(f"Po filtrovaní ostalo {len(current_ads)} inzerátov")
                elif category['filter'] == 'gpu_8gb':
                    logger.info("Aplikujem GPU filter (8GB+ VRAM)...")
                    current_ads = gpu_filter.filter_ads(current_ads)
                    logger.info(f"Po filtrovaní ostalo {len(current_ads)} inzerátov")
                
                # Pridáme kategóriu do každého inzerátu
                for ad in current_ads:
                    ad['category'] = category['name']
                
                # Kontrola nových inzerátov
                new_ads = database.get_new_ads(current_ads)
                
                if new_ads:
                    logger.info(f"Nájdených {len(new_ads)} nových inzerátov v {category['name']}!")
                    all_new_ads.extend(new_ads)
                else:
                    logger.info(f"Žiadne nové inzeráty v {category['name']}")
                
                # Kontrola zmien cien
                price_drops = price_tracker.check_price_changes(current_ads)
                if price_drops:
                    all_price_drops.extend(price_drops)
                    # Aktualizuj ceny v databáze
                    for ad in price_drops:
                        database.update_ad_price(ad['url'], ad['price'])

            # Notifikácia pre zlacnenia
            if all_price_drops:
                logger.info(f"📉 Nájdených {len(all_price_drops)} zlacnení!")
                notifier.notify_price_drops(all_price_drops)
            
            # Poslanie notifikácie ak sú nejaké nové inzeráty
            if all_new_ads:
                logger.info(f"\n{'='*60}")
                logger.info(f"CELKOM NÁJDENÝCH {len(all_new_ads)} NOVÝCH INZERÁTOV")
                logger.info(f"{'='*60}")
                
                # Poslanie notifikácie
                notifier.notify_new_ads(all_new_ads)
                
                # Uloženie nových inzerátov
                database.save_ads(all_new_ads)
            else:
                logger.info("\nŽiadne nové inzeráty v žiadnej kategórii")
            
            # Čakanie pred ďalšou kontrolou
            logger.info(f"\nČakám {config.CHECK_INTERVAL} sekúnd pred ďalšou kontrolou...")
            time.sleep(config.CHECK_INTERVAL)
            
    except KeyboardInterrupt:
        logger.info("Zastavujem monitoring...")
    except Exception as e:
        logger.error(f"Chyba: {e}", exc_info=True)
    finally:
        database.close()
        logger.info("Monitoring ukončený")


if __name__ == "__main__":
    main()
