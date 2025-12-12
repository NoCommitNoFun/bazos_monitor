"""
Rýchly test celého systému - jedna iterácia bez slučky
"""
import logging
from scraper import AdScraper
from database import AdDatabase
from notifier import Notifier
from config import Config

# Nastavenie logovania
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def test_full_system():
    """Otestuje celý monitoring systém"""
    print("\n" + "="*60)
    print("TEST CELÉHO MONITOROVACIEHO SYSTÉMU")
    print("="*60)
    
    # Inicializácia komponentov
    config = Config()
    config.display()
    
    scraper = AdScraper(config.TARGET_URL)
    database = AdDatabase(config.DB_PATH)
    notifier = Notifier(config)
    
    try:
        logger.info("Kontrolujem nové inzeráty...")
        
        # Stiahnutie aktuálnych inzerátov
        current_ads = scraper.fetch_ads()
        logger.info(f"Nájdených {len(current_ads)} inzerátov")
        
        if not current_ads:
            print("\n⚠️ Neboli nájdené žiadne inzeráty!")
            return
        
        # Kontrola nových inzerátov
        new_ads = database.get_new_ads(current_ads)
        
        if new_ads:
            logger.info(f"Nájdených {len(new_ads)} nových inzerátov!")
            
            # Poslanie notifikácie
            notifier.notify_new_ads(new_ads)
            
            # Uloženie nových inzerátov
            database.save_ads(new_ads)
        else:
            logger.info("Žiadne nové inzeráty")
            print(f"\nℹ️ Všetkých {len(current_ads)} inzerátov je už v databáze")
        
        # Štatistiky
        total_count = database.get_ad_count()
        print(f"\n📊 Celkový počet inzerátov v databáze: {total_count}")
        
    except Exception as e:
        logger.error(f"Chyba: {e}", exc_info=True)
    finally:
        database.close()
        logger.info("Test ukončený")


if __name__ == "__main__":
    test_full_system()
