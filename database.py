"""
Modul pre prácu s databázou inzerátov
"""
import sqlite3
from typing import List, Dict, Set
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AdDatabase:
    """Trieda pre správu databázy inzerátov"""
    
    def __init__(self, db_path: str = "ads.db"):
        """
        Inicializácia databázy
        
        Args:
            db_path: Cesta k SQLite databázovému súboru
        """
        self.db_path = db_path
        self.connection = None
        self._connect()
        self._create_tables()
    
    def _connect(self):
        """Vytvorí pripojenie k databáze"""
        try:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row  # Umožní prístup k stĺpcom podľa mena
            logger.info(f"Pripojené k databáze: {self.db_path}")
        except sqlite3.Error as e:
            logger.error(f"Chyba pri pripojení k databáze: {e}")
            raise
    
    def _create_tables(self):
        """Vytvorí tabuľky v databáze ak neexistujú"""
        try:
            cursor = self.connection.cursor()
            
            # Tabuľka pre inzeráty
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS ads (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    price TEXT,
                    url TEXT,
                    description TEXT,
                    location TEXT,
                    category TEXT,
                    first_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    scraped_at TEXT
                )
            """)
            
            # Tabuľka pre históriu notifikácií
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS notifications (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ad_id TEXT,
                    notified_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (ad_id) REFERENCES ads (id)
                )
            """)
            
            self.connection.commit()
            logger.info("Tabuľky databázy sú pripravené")
            
        except sqlite3.Error as e:
            logger.error(f"Chyba pri vytváraní tabuliek: {e}")
            raise
    
    def get_existing_ad_ids(self) -> Set[str]:
        """
        Vráti množinu ID všetkých existujúcich inzerátov
        
        Returns:
            Set[str]: Množina ID inzerátov
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT id FROM ads")
            return {row[0] for row in cursor.fetchall()}
        except sqlite3.Error as e:
            logger.error(f"Chyba pri čítaní ID inzerátov: {e}")
            return set()
    
    def get_new_ads(self, current_ads: List[Dict]) -> List[Dict]:
        """
        Identifikuje nové inzeráty
        
        Args:
            current_ads: Zoznam aktuálne nájdených inzerátov
            
        Returns:
            List[Dict]: Zoznam nových inzerátov
        """
        existing_ids = self.get_existing_ad_ids()
        new_ads = [ad for ad in current_ads if ad['id'] not in existing_ids]
        return new_ads
    
    def save_ads(self, ads: List[Dict]):
        """
        Uloží inzeráty do databázy
        
        Args:
            ads: Zoznam inzerátov na uloženie
        """
        try:
            cursor = self.connection.cursor()
            
            for ad in ads:
                cursor.execute("""
                    INSERT OR REPLACE INTO ads 
                    (id, title, price, url, description, location, category, scraped_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    ad['id'],
                    ad['title'],
                    ad['price'],
                    ad['url'],
                    ad.get('description', ''),
                    ad.get('location', ''),
                    ad.get('category', ''),
                    ad.get('scraped_at', datetime.now().isoformat())
                ))
            
            self.connection.commit()
            logger.info(f"Uložených {len(ads)} inzerátov do databázy")
            
        except sqlite3.Error as e:
            logger.error(f"Chyba pri ukladaní inzerátov: {e}")
            self.connection.rollback()
    
    def mark_notified(self, ad_id: str):
        """
        Označí inzerát ako notifikovaný
        
        Args:
            ad_id: ID inzerátu
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute("""
                INSERT INTO notifications (ad_id)
                VALUES (?)
            """, (ad_id,))
            self.connection.commit()
        except sqlite3.Error as e:
            logger.error(f"Chyba pri označení notifikácie: {e}")
    
    def get_ad_count(self) -> int:
        """
        Vráti celkový počet inzerátov v databáze
        
        Returns:
            int: Počet inzerátov
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM ads")
            return cursor.fetchone()[0]
        except sqlite3.Error as e:
            logger.error(f"Chyba pri počítaní inzerátov: {e}")
            return 0
    
    def get_ad_price(self, url):
        """
        Získa cenu inzerátu z databázy
        
        Args:
            url: URL inzerátu
            
        Returns:
            str: Cena alebo None
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT price FROM ads WHERE url = ?", (url,))
            result = cursor.fetchone()
            return result[0] if result else None
        except sqlite3.Error as e:
            logger.error(f"Chyba pri čítaní ceny: {e}")
            return None
    
    def update_ad_price(self, url, new_price):
        """
        Aktualizuje cenu inzerátu
        
        Args:
            url: URL inzerátu
            new_price: Nová cena
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute(
                "UPDATE ads SET price = ?, last_seen = CURRENT_TIMESTAMP WHERE url = ?",
                (new_price, url)
            )
            self.connection.commit()
        except sqlite3.Error as e:
            logger.error(f"Chyba pri aktualizácii ceny: {e}")
    
    def close(self):
        """Zatvorí pripojenie k databáze"""
        if self.connection:
            self.connection.close()
            logger.info("Databázové pripojenie zatvorené")
