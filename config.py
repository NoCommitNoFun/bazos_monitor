"""
Konfiguračný súbor pre monitoring inzerátov
"""
import os


class Config:
    """Konfigurácia aplikácie"""
    
    # === KATEGÓRIE NA MONITOROVANIE ===
    # Definícia kategórií: každá kategória má URL a voliteľný filter
    CATEGORIES = [
        {
            'name': 'Grafické karty',
            'url': 'https://pc.bazos.cz/graficka/?hledat=&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=5000&Submit=Hledat&order=&crp=&kitx=ano',
            'filter': 'gpu_8gb'  # Len GPU s 8GB+ VRAM
        },
        {
            'name': 'PC',
            'url': 'https://pc.bazos.cz/pc/?hledat=&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=5000&order=&crp=&kitx=ano',
            'filter': 'cpu_6core'  # Len PC s 6+ jadrovými CPU
        },
        {
            'name': 'Zdroje',
            'url': 'https://pc.bazos.cz/case/?hledat=&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=700&Submit=Hledat&order=&crp=&kitx=ano',
            'filter': None  # Žiadny filter, všetky zdroje
        },
        {
            'name': 'Základné dosky',
            'url': 'https://pc.bazos.cz/motherboard/?hledat=&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=5000&Submit=Hledat&order=&crp=&kitx=ano',
            'filter': 'cpu_6core'  # Len dosky s 6+ jadrovými CPU
        },
        {
            'name': 'RAM',
            'url': 'https://pc.bazos.cz/pamet/?hledat=ddr4&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=1200&Submit=Hledat&order=&crp=&kitx=ano',
            'filter': None  # Žiadny filter, všetky DDR4 RAM do 1200 Kč
        }
    ]
    
    # Spätná kompatibilita - TARGET_URL je prvá kategória
    TARGET_URL = CATEGORIES[0]['url'] if CATEGORIES else ""
    
    # === INTERVAL KONTROLY ===
    # Čas v sekundách medzi kontrolami (predvolené: 15 minút)
    CHECK_INTERVAL = 900  # 15 minút = 900 sekúnd
    
    # === DATABÁZA ===
    # Cesta k SQLite databázovému súboru
    DB_PATH = "ads.db"
    
    # === NOTIFIKÁCIE ===
    # Metóda notifikácie: "console", "email", alebo "file"
    NOTIFICATION_METHOD = "email"
    
    # === EMAIL NASTAVENIA ===
    # Vyplňte len ak používate EMAIL notifikácie
    
    # SMTP server (napr. smtp.gmail.com pre Gmail)
    SMTP_SERVER = "smtp.gmail.com"
    
    # SMTP port (obvykle 587 pre TLS)
    SMTP_PORT = 587
    
    # Odosielateľ (váš email)
    EMAIL_FROM = "koprowork@gmail.com"
    
    # Heslo pre email účet
    # DÔLEŽITÉ: Pre Gmail použite "App Password", nie vaše bežné heslo
    # https://support.google.com/accounts/answer/185833
    EMAIL_PASSWORD = "tmrr pdmb slbt padz"
    
    # Príjemca (kam poslať notifikácie)
    EMAIL_TO = "koprivnansky92@gmail.com"
    
    # === SCRAPING NASTAVENIA ===
    # Timeout pre HTTP requesty v sekundách
    REQUEST_TIMEOUT = 10
    
    # Maximálny počet stránok na stiahnutie (None = všetky stránky)
    # Príklad: MAX_PAGES = 3 stiahne len prvé 3 stránky
    MAX_PAGES = None
    
    # User-Agent pre HTTP requesty
    USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    
    @classmethod
    def validate(cls):
        """
        Validácia konfigurácie
        
        Returns:
            bool: True ak je konfigurácia validná
        """
        if not cls.TARGET_URL:
            print("⚠️ UPOZORNENIE: TARGET_URL nie je nastavená!")
            return False
        
        if cls.NOTIFICATION_METHOD == "email":
            if not all([cls.SMTP_SERVER, cls.EMAIL_FROM, cls.EMAIL_TO, cls.EMAIL_PASSWORD]):
                print("⚠️ UPOZORNENIE: Email notifikácie nie sú úplne nakonfigurované!")
                print("   Prepínam na console notifikácie.")
                cls.NOTIFICATION_METHOD = "console"
        
        return True
    
    @classmethod
    def display(cls):
        """Zobrazí aktuálnu konfiguráciu"""
        print("\n" + "="*60)
        print("KONFIGURÁCIA MONITORINGU INZERÁTOV")
        print("="*60)
        print(f"Počet kategórií: {len(cls.CATEGORIES)}")
        for i, cat in enumerate(cls.CATEGORIES, 1):
            filter_info = f" (filter: {cat['filter']})" if cat['filter'] else ""
            print(f"  {i}. {cat['name']}{filter_info}")
        print(f"Interval kontroly: {cls.CHECK_INTERVAL} sekúnd ({cls.CHECK_INTERVAL/60:.1f} minút)")
        print(f"Databáza: {cls.DB_PATH}")
        print(f"Metóda notifikácie: {cls.NOTIFICATION_METHOD}")
        if cls.NOTIFICATION_METHOD == "email":
            print(f"Email príjemca: {cls.EMAIL_TO}")
        print("="*60 + "\n")


# Validácia konfigurácie pri importe
if __name__ != "__main__":
    Config.validate()
