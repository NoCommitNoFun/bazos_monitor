"""
Modul pre notifikácie o nových inzerátoch
"""
import logging
from typing import List, Dict
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

logger = logging.getLogger(__name__)


class Notifier:
    """Trieda pre posielanie notifikácií o nových inzerátoch"""
    
    def __init__(self, config):
        """
        Inicializácia notifiera
        
        Args:
            config: Konfiguračný objekt s nastaveniami
        """
        self.config = config
        self.notification_method = config.NOTIFICATION_METHOD
    
    def notify_new_ads(self, ads: List[Dict]):
        """
        Pošle notifikáciu o nových inzerátoch
        
        Args:
            ads: Zoznam nových inzerátov
        """
        if not ads:
            return
        
        logger.info(f"Posielam notifikáciu pre {len(ads)} nových inzerátov")
        
        if self.notification_method == "console":
            self._notify_console(ads)
        elif self.notification_method == "email":
            self._notify_email(ads)
        elif self.notification_method == "file":
            self._notify_file(ads)
        else:
            logger.warning(f"Neznáma metóda notifikácie: {self.notification_method}")
            self._notify_console(ads)
    
    def _notify_console(self, ads: List[Dict]):
        """Vypíše notifikáciu do konzoly"""
        print("\n" + "="*60)
        print(f">> NAJDENE {len(ads)} NOVE INZERATY NA BAZOS.CZ!")
        print("="*60)
        
        # Zoskupíme inzeráty podľa kategórie
        by_category = {}
        for ad in ads:
            cat = ad.get('category', 'Neznáma kategória')
            if cat not in by_category:
                by_category[cat] = []
            by_category[cat].append(ad)
        
        # Zobrazíme po kategóriách
        counter = 1
        for category, cat_ads in by_category.items():
            print(f"\n>> {category.upper()} ({len(cat_ads)} inzeratov)")
            print("-" * 60)
            
            for ad in cat_ads:
                # Odstránime problematické znaky pre PowerShell
                title = ad['title'].encode('cp1250', errors='ignore').decode('cp1250', errors='ignore')
                price = ad['price'].encode('cp1250', errors='ignore').decode('cp1250', errors='ignore')
                location = ad.get('location', '').encode('cp1250', errors='ignore').decode('cp1250', errors='ignore')
                
                print(f"\n{counter}. {title}")
                print(f"   Cena: {price}")
                if location:
                    print(f"   Lokalita: {location}")
                print(f"   URL: {ad['url']}")
                if ad.get('description'):
                    # Odstránime problematické znaky z popisu
                    desc = ad['description'][:150].encode('cp1250', errors='ignore').decode('cp1250', errors='ignore')
                    print(f"   Popis: {desc}..." if len(ad['description']) > 150 else f"   Popis: {desc}")
                counter += 1
        
        print("\n" + "="*60 + "\n")
    
    def _notify_email(self, ads: List[Dict]):
        """
        Pošle email notifikáciu
        
        Poznámka: Vyžaduje nastavenie SMTP údajov v konfigurácii
        """
        try:
            # Kontrola nastavení
            if not all([
                self.config.SMTP_SERVER,
                self.config.SMTP_PORT,
                self.config.EMAIL_FROM,
                self.config.EMAIL_TO,
                self.config.EMAIL_PASSWORD
            ]):
                logger.error("Email notifikácie nie sú správne nakonfigurované")
                self._notify_console(ads)  # Fallback na konzolu
                return
            
            # Vytvorenie správy
            message = MIMEMultipart()
            message['From'] = self.config.EMAIL_FROM
            message['To'] = self.config.EMAIL_TO
            message['Subject'] = f"🔔 {len(ads)} nových inzerátov!"
            
            # Telo emailu
            body = self._format_email_body(ads)
            message.attach(MIMEText(body, 'html'))
            
            # Poslanie emailu
            with smtplib.SMTP(self.config.SMTP_SERVER, self.config.SMTP_PORT) as server:
                server.starttls()
                server.login(self.config.EMAIL_FROM, self.config.EMAIL_PASSWORD)
                server.send_message(message)
            
            logger.info(f"Email notifikácia odoslaná na {self.config.EMAIL_TO}")
            
        except Exception as e:
            logger.error(f"Chyba pri posielaní email notifikácie: {e}")
            self._notify_console(ads)  # Fallback na konzolu
    
    def _format_email_body(self, ads: List[Dict]) -> str:
        """
        Formátuje HTML telo emailu
        
        Args:
            ads: Zoznam inzerátov
            
        Returns:
            str: HTML obsah emailu
        """
        html = """
        <html>
        <head>
            <style>
                body { font-family: Arial, sans-serif; }
                .ad { border: 1px solid #ddd; padding: 15px; margin: 10px 0; border-radius: 5px; }
                .title { font-size: 18px; font-weight: bold; color: #333; }
                .price { color: #28a745; font-weight: bold; }
                .url { color: #007bff; }
            </style>
        </head>
        <body>
            <h2>🔔 Nájdené nové inzeráty!</h2>
        """
        
        for ad in ads:
            html += f"""
            <div class="ad">
                <div class="title">{ad['title']}</div>
                <div class="price">💰 Cena: {ad['price']}</div>
                {f"<div>📍 Lokalita: {ad.get('location', '')}</div>" if ad.get('location') else ""}
                <div><a class="url" href="{ad['url']}">Zobraziť inzerát</a></div>
                {f"<div>{ad.get('description', '')[:200]}...</div>" if ad.get('description') else ""}
            </div>
            """
        
        html += """
        </body>
        </html>
        """
        return html
    
    def _notify_file(self, ads: List[Dict]):
        """Uloží notifikáciu do súboru"""
        try:
            from datetime import datetime
            
            filename = f"new_ads_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"NOVÉ INZERÁTY - {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}\n")
                f.write("="*60 + "\n\n")
                
                for i, ad in enumerate(ads, 1):
                    f.write(f"{i}. {ad['title']}\n")
                    f.write(f"   Cena: {ad['price']}\n")
                    if ad.get('location'):
                        f.write(f"   Lokalita: {ad['location']}\n")
                    f.write(f"   URL: {ad['url']}\n")
                    if ad.get('description'):
                        f.write(f"   Popis: {ad['description']}\n")
                    f.write("\n")
            
            logger.info(f"Notifikácia uložená do súboru: {filename}")
            
        except Exception as e:
            logger.error(f"Chyba pri ukladaní notifikácie do súboru: {e}")
            self._notify_console(ads)  # Fallback na konzolu

    def notify_price_drops(self, price_drops: List[Dict]):
        """
        Pošle notifikáciu o zlacneniach
        
        Args:
            price_drops: Zoznam inzerátov ktoré zlacneli
        """
        if not price_drops:
            return
        
        logger.info(f"Posielam notifikáciu pre {len(price_drops)} zlacnení")
        
        if self.notification_method == "console":
            self._notify_console_price_drops(price_drops)
        elif self.notification_method == "email":
            self._notify_email_price_drops(price_drops)
        else:
            logger.warning(f"Neznáma metóda notifikácie: {self.notification_method}")
            self._notify_console_price_drops(price_drops)
    
    def _notify_console_price_drops(self, price_drops: List[Dict]):
        """Vypíše notifikáciu o zlacneniach do konzoly"""
        print("\n" + "="*60)
        print(f">> NAJDENYCH {len(price_drops)} ZLACNENI NA BAZOS.CZ!")
        print("="*60)
        
        # Zoskupíme zlacnenia podľa kategórie
        by_category = {}
        for ad in price_drops:
            cat = ad.get('category', 'Neznáma kategória')
            if cat not in by_category:
                by_category[cat] = []
            by_category[cat].append(ad)
        
        # Zobrazíme po kategóriách
        counter = 1
        for category, cat_ads in by_category.items():
            print(f"\n>> {category.upper()} ({len(cat_ads)} zlacneni)")
            print("-" * 60)
            
            for ad in cat_ads:
                # Odstránime problematické znaky pre PowerShell
                title = ad['title'].encode('cp1250', errors='ignore').decode('cp1250', errors='ignore')
                price = ad['price'].encode('cp1250', errors='ignore').decode('cp1250', errors='ignore')
                old_price = ad['old_price'].encode('cp1250', errors='ignore').decode('cp1250', errors='ignore')
                
                print(f"\n{counter}. {title}")
                print(f"   Stara cena: {old_price}")
                print(f"   Nova cena: {price}")
                print(f"   Zlacnenie: {ad['price_difference']} Kc ({ad['price_drop_percent']:.1f}%)")
                print(f"   URL: {ad['url']}")
                counter += 1
        
        print("\n" + "="*60 + "\n")
    
    def _notify_email_price_drops(self, price_drops: List[Dict]):
        """Pošle email notifikáciu o zlacneniach"""
        try:
            # Zoskupíme zlacnenia podľa kategórie
            by_category = {}
            for ad in price_drops:
                cat = ad.get('category', 'Neznáma kategória')
                if cat not in by_category:
                    by_category[cat] = []
                by_category[cat].append(ad)
            
            # Vytvoríme email správu
            msg = MIMEMultipart()
            msg['From'] = self.config.EMAIL_FROM
            msg['To'] = self.config.EMAIL_TO
            msg['Subject'] = f"💰 Bazos.cz - {len(price_drops)} zlacneni!"
            
            # Obsah emailu
            body = f"Našiel som {len(price_drops)} zlacnení na Bazos.cz:\n\n"
            
            counter = 1
            for category, cat_ads in by_category.items():
                body += f"{'='*60}\n"
                body += f"{category.upper()} ({len(cat_ads)} zlacneni)\n"
                body += f"{'='*60}\n\n"
                
                for ad in cat_ads:
                    body += f"{counter}. {ad['title']}\n"
                    body += f"   Stará cena: {ad['old_price']}\n"
                    body += f"   Nová cena: {ad['price']}\n"
                    body += f"   Zlacnenie: {ad['price_difference']} Kč ({ad['price_drop_percent']:.1f}%)\n"
                    if ad.get('location'):
                        body += f"   Lokalita: {ad['location']}\n"
                    body += f"   URL: {ad['url']}\n"
                    if ad.get('description'):
                        desc = ad['description'][:200]
                        if len(ad['description']) > 200:
                            desc += "..."
                        body += f"   Popis: {desc}\n"
                    body += "\n"
                    counter += 1
            
            msg.attach(MIMEText(body, 'plain', 'utf-8'))
            
            # Odoslanie emailu
            with smtplib.SMTP(self.config.SMTP_SERVER, self.config.SMTP_PORT) as server:
                server.starttls()
                server.login(self.config.EMAIL_FROM, self.config.EMAIL_PASSWORD)
                server.send_message(msg)
            
            logger.info(f"Email s {len(price_drops)} zlacneniami úspešne odoslaný")
            
        except Exception as e:
            logger.error(f"Chyba pri posielaní emailu o zlacneniach: {e}")
            self._notify_console_price_drops(price_drops)  # Fallback na konzolu
