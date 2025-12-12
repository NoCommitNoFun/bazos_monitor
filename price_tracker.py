"""
Modul pre sledovanie zmien cien inzerátov
"""
import logging

logger = logging.getLogger(__name__)


class PriceTracker:
    """Sleduje zmeny cien inzerátov"""
    
    def __init__(self, database):
        self.database = database
    
    def check_price_changes(self, current_ads):
        """
        Kontroluje či sa zmenili ceny existujúcich inzerátov
        
        Args:
            current_ads: List aktuálnych inzerátov
            
        Returns:
            List inzerátov kde sa cena znížila
        """
        price_drops = []
        
        for ad in current_ads:
            # Získaj starú cenu z databázy
            old_price = self.database.get_ad_price(ad['url'])
            
            if old_price:
                # Porovnaj ceny (odstráň medzery a "Kč")
                old_price_clean = self._extract_price(old_price)
                new_price_clean = self._extract_price(ad['price'])
                
                if old_price_clean and new_price_clean:
                    if new_price_clean < old_price_clean:
                        # Cena klesla!
                        price_drop = {
                            **ad,
                            'old_price': old_price,
                            'price_difference': old_price_clean - new_price_clean,
                            'price_drop_percent': round((old_price_clean - new_price_clean) / old_price_clean * 100, 1)
                        }
                        price_drops.append(price_drop)
                        logger.info(f"💰 Zlacnenie: {ad['title'][:50]} - {old_price} → {ad['price']}")
        
        return price_drops
    
    def _extract_price(self, price_str):
        """
        Extrahuje číselnú hodnotu z ceny
        
        Args:
            price_str: String s cenou (napr. "5 000 Kč")
            
        Returns:
            int: Cena ako číslo alebo None
        """
        try:
            # Odstráň medzery, "Kč", ",-" atď
            price_clean = price_str.replace(' ', '').replace('Kč', '').replace(',-', '').replace('.', '')
            return int(price_clean)
        except (ValueError, AttributeError):
            return None
