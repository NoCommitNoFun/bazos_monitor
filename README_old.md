# 🔍 Monitor Grafických Kariet - Bazos.cz

Automatický monitoring nových inzerátov grafických kariet na Bazos.cz s notifikáciami.

## 📋 Popis

Tento Python projekt automaticky monitoruje grafické karty na Bazos.cz v okolí Brna (25 km) do ceny 5000 Kč. Program pravidelne kontroluje nové inzeráty a okamžite vás upozorní keď sa objaví nová ponuka.

## ✨ Funkcie

- 🔄 **Automatické monitorovanie** - Pravidelná kontrola nových inzerátov
- 💾 **Databázové ukladanie** - SQLite databáza pre sledovanie už videných inzerátov
- 🔔 **Notifikácie** - Viaceré metódy notifikácií (konzola, email, súbor)
- ⚙️ **Konfigurovateľné** - Jednoduché nastavenie v `config.py`
- 📊 **Logging** - Podrobné zaznamenávanie činnosti do súboru

## 🚀 Inštalácia

### 💻 Windows

1. **Klonujte alebo stiahnite tento projekt**

2. **Vytvorte virtuálne prostredie** (odporúčané):

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
```

3. **Nainštalujte závislosti**:

```bash
pip install -r requirements.txt
```

### 🐧 Armbian/Linux Server

Pre nasadenie na Armbian server použite automatický inštalačný skript:

```bash
chmod +x install_armbian.sh
./install_armbian.sh
```

**Podrobný návod**: Pozrite [ARMBIAN_INSTALL.md](ARMBIAN_INSTALL.md) pre kompletné inštrukcie vrátane:

- Systemd service konfigurácie
- Automatického spúšťania pri štarte
- Správy služby a logov
- Email notifikácií
- Riešenia problémov

## ⚙️ Konfigurácia

Upravte súbor `config.py` podľa vašich potrieb:

### Základné nastavenia

```python
# URL stránky s inzerátmi (POVINNÉ - upravte!)
TARGET_URL = "https://www.example.com/inzeraty"

# Interval kontroly v sekundách (predvolené: 5 minút)
CHECK_INTERVAL = 300

# Metóda notifikácie: "console", "email", alebo "file"
NOTIFICATION_METHOD = "console"
```

### Email notifikácie (voliteľné)

Ak chcete používať email notifikácie, nastavte:

```python
NOTIFICATION_METHOD = "email"
EMAIL_SMTP_SERVER = "smtp.gmail.com"
EMAIL_SMTP_PORT = 587
EMAIL_FROM = "vas.email@gmail.com"
EMAIL_PASSWORD = "vase_heslo"  # Pre Gmail použite App Password!
EMAIL_TO = "prijemca@gmail.com"
```

**Poznámka pre Gmail**: Musíte vytvoriť [App Password](https://support.google.com/accounts/answer/185833) namiesto použitia bežného hesla.

### Prispôsobenie scrapera

V súbore `scraper.py` upravte CSS selektory v metódach `_extract_*` podľa štruktúry vašej cieľovej stránky:

```python
def _extract_title(self, container) -> str:
    # Upravte selector pre názov inzerátu
    title_elem = container.find('h2', class_='ad-title')
    return title_elem.get_text(strip=True) if title_elem else "Bez názvu"
```

## 🎯 Použitie

### 💻 Windows

**Jednoduchý spôsob:**

```bash
# Dvojklik na súbor
start_monitor.bat
```

**Cez terminál:**

```bash
python main.py
```

### 🐧 Armbian/Linux

**Ako systemd služba (odporúčané):**

```bash
sudo systemctl start bazos-monitor   # Spustenie
sudo systemctl stop bazos-monitor    # Zastavenie
sudo systemctl status bazos-monitor  # Status
```

**Manuálne spustenie:**

```bash
./start_monitor.sh
# Alebo
python main.py
```

**Sledovanie logov:**

```bash
sudo journalctl -u bazos-monitor -f
# Alebo
tail -f ad_monitor.log
```

### Zastavenie programu

Stlačte `Ctrl+C` pre ukončenie monitoringu (pri manuálnom spustení).

## 📁 Štruktúra projektu

```
bazos_handler/
├── main.py          # Hlavný spúšťací skript
├── scraper.py       # Modul pre sťahovanie a parsovanie inzerátov
├── database.py      # Modul pre prácu s databázou
├── notifier.py      # Modul pre notifikácie
├── config.py        # Konfiguračný súbor
├── requirements.txt # Python závislosti
├── ads.db          # SQLite databáza (vytvorí sa automaticky)
└── ad_monitor.log  # Log súbor (vytvorí sa automaticky)
```

## 🔧 Prispôsobenie

### Pridanie vlastných filtrov

V `scraper.py` môžete pridať filtrovanie inzerátov:

```python
def _parse_ads(self, soup: BeautifulSoup) -> List[Dict]:
    ads = []
    for container in ad_containers:
        ad = {...}

        # Príklad: Filtruj podľa ceny
        if ad['price'] and int(ad['price']) > 1000:
            ads.append(ad)

    return ads
```

### Pridanie ďalších polí

Rozšírte dátovú štruktúru v `database.py` a `scraper.py` o ďalšie polia (napr. lokalita, dátum).

## 📝 Logvanie

Všetky aktivity sa zaznamenávajú do súboru `ad_monitor.log`. Kontrolujte tento súbor pre diagnostiku problémov.

## ⚠️ Dôležité upozornenia

1. **Web scraping etika**: Dodržiavajte podmienky používania cieľovej stránky
2. **Rate limiting**: Nepreťažujte server príliš častými requestmi
3. **Právne aspekty**: Uistite sa, že scraping je povolený na cieľovej stránke
4. **CSS selektory**: Pri zmene dizajnu stránky bude potrebné aktualizovať selektory

## 🐛 Riešenie problémov

### Program nenachádza inzeráty

- Skontrolujte CSS selektory v `scraper.py`
- Použite vývojárske nástroje prehliadača (F12) na analýzu HTML štruktúry

### Email notifikácie nefungujú

- Pre Gmail: Vytvorte App Password
- Skontrolujte SMTP nastavenia
- Pozrite si logy v `ad_monitor.log`

### Databázové chyby

- Vymažte `ads.db` a reštartujte program
- Skontrolujte oprávnenia v adresári

## 📦 Závislosti

- `requests` - HTTP requesty
- `beautifulsoup4` - HTML parsovanie
- `lxml` - XML/HTML parser

## 📄 Licencia

Tento projekt je určený na vzdelávacie a osobné účely.

## 🤝 Podpora

Pri problémoch skontrolujte:

1. Log súbor `ad_monitor.log`
2. Konfiguráciu v `config.py`
3. CSS selektory v `scraper.py`

---

**Vytvorené**: December 2025  
**Python verzia**: 3.13+
