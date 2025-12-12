# 🔍 Monitor Grafických Kariet - Bazos.cz

**24/7 Automatický monitoring grafických kariet bežiaci na Armbian serveri**

Tento Python projekt beží na Armbian/Linux serveri a automaticky monitoruje grafické karty na Bazos.cz v okolí Brna (25 km) do ceny 5000 Kč. Program kontroluje nové inzeráty **každých 5 minút** a okamžite vás upozorní keď sa objaví nová ponuka.

**Ideálne pre:** Orange Pi, Raspberry Pi, alebo akýkoľvek Armbian/Linux server

---

## ✨ Funkcie

- 🔄 **24/7 Monitoring** - Beží nepretržite na pozadí ako systemd služba
- ⚡ **Rýchle upozornenia** - Kontrola každých 5 minút
- 💾 **Databázové ukladanie** - SQLite databáza sleduje už videné inzeráty
- 🔔 **Notifikácie** - Konzola, email alebo súbor
- ⚙️ **Ľahká konfigurácia** - Jednoduché nastavenie v `config.py`
- 📊 **Logging** - Podrobné zaznamenávanie všetkej činnosti
- 🔋 **Nízka spotreba** - Minimálne nároky na CPU (~0.5%) a RAM (~50-80 MB)
- 🔄 **Auto-restart** - Automatický reštart pri páde alebo reštarte servera

---

## 🚀 RÝCHLA INŠTALÁCIA

### Krok 1: Nahrajte projekt na Armbian server

#### Možnosť A: Git (najjednoduchšie)

```bash
ssh user@armbian-ip
git clone https://github.com/your-repo/bazos_handler.git ~/bazos_monitor
cd ~/bazos_monitor
```

#### Možnosť B: SCP z vášho PC

```bash
# Z Windows PowerShell alebo Linux terminalu
scp -r ./bazos_handler user@armbian-ip:~/bazos_monitor

# Potom sa pripojte na server
ssh user@armbian-ip
cd ~/bazos_monitor
```

#### Možnosť C: WinSCP/FileZilla

1. Otvorte WinSCP alebo FileZilla
2. Pripojte sa na váš Armbian server (SFTP)
3. Nahrajte celý priečinok `bazos_handler` do `~/bazos_monitor`
4. Pripojte sa cez SSH: `ssh user@armbian-ip`
5. Prejdite do priečinka: `cd ~/bazos_monitor`

### Krok 2: Spustite automatickú inštaláciu

```bash
chmod +x install_armbian.sh
./install_armbian.sh
```

**Skript automaticky:**

- ✅ Skontroluje Python inštaláciu
- ✅ Vytvorí virtuálne prostredie
- ✅ Nainštaluje závislosti (requests, beautifulsoup4, lxml)
- ✅ Vytvorí systemd službu pre automatický beh
- ✅ Otestuje scraper na Bazos.cz

### Krok 3: Spustite monitoring

```bash
# Spustenie služby
sudo systemctl start bazos-monitor

# Povoliť automatické spúšťanie pri štarte servera
sudo systemctl enable bazos-monitor

# Sledovanie logov v reálnom čase
sudo journalctl -u bazos-monitor -f
```

**🎉 HOTOVO!** Váš monitor teraz beží 24/7 na pozadí.

---

## 🎮 SPRÁVA SLUŽBY

### Základné príkazy systemctl

```bash
# Spustenie monitoringu
sudo systemctl start bazos-monitor

# Zastavenie monitoringu
sudo systemctl stop bazos-monitor

# Reštart monitoringu
sudo systemctl restart bazos-monitor

# Status (skontrolovať či beží)
sudo systemctl status bazos-monitor

# Povoliť auto-start pri boote
sudo systemctl enable bazos-monitor

# Vypnúť auto-start
sudo systemctl disable bazos-monitor
```

### 🔧 Helper skript `manage.sh`

Pre jednoduchšiu správu použite helper skript:

```bash
cd ~/bazos_monitor
chmod +x manage.sh

./manage.sh start      # Spustenie služby
./manage.sh stop       # Zastavenie služby
./manage.sh restart    # Reštart služby
./manage.sh status     # Status služby
./manage.sh logs       # Zobrazenie logov v reálnom čase
./manage.sh count      # Počet inzerátov v databáze
./manage.sh backup     # Vytvorenie zálohy databázy
./manage.sh edit       # Editácia config.py
./manage.sh test       # Test scrapera
./manage.sh update     # Aktualizácia závislostí
```

### 📊 Sledovanie logov

```bash
# Logy v reálnom čase (systemd journal)
sudo journalctl -u bazos-monitor -f

# Posledných 50 riadkov logov
sudo journalctl -u bazos-monitor -n 50

# Log súbor (starší spôsob)
tail -f ~/bazos_monitor/ad_monitor.log

# Posledných 100 riadkov log súboru
tail -100 ~/bazos_monitor/ad_monitor.log

# Hľadanie nových inzerátov v logoch
grep "Nájdených.*nových" ~/bazos_monitor/ad_monitor.log
```

---

## ⚙️ KONFIGURÁCIA

### Úprava nastavení

```bash
# Pomocou helper skriptu
./manage.sh edit

# Alebo priamo
nano ~/bazos_monitor/config.py
```

### Základné nastavenia

```python
# URL s filtrami (aktuálne: Brno + 25km, do 5000 Kč)
TARGET_URL = "https://pc.bazos.cz/graficka/?hledat=&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=5000&Submit=Hledat&order=&crp=&kitx=ano"

# Interval kontroly v sekundách
CHECK_INTERVAL = 300  # 5 minút (odporúčané)
# CHECK_INTERVAL = 180  # 3 minúty (častejšie)
# CHECK_INTERVAL = 600  # 10 minút (menej častejšie)

# Metóda notifikácie
NOTIFICATION_METHOD = "console"  # Alebo "email" alebo "file"
```

**Po zmene vždy reštartujte službu:**

```bash
sudo systemctl restart bazos-monitor
```

### 📧 Email Notifikácie

Pre posielanie emailov pri nových inzerátoch:

```bash
nano ~/bazos_monitor/config.py
```

```python
NOTIFICATION_METHOD = "email"
EMAIL_SMTP_SERVER = "smtp.gmail.com"
EMAIL_SMTP_PORT = 587
EMAIL_FROM = "vas.email@gmail.com"
EMAIL_PASSWORD = "app_password"  # NIE bežné heslo!
EMAIL_TO = "prijemca@gmail.com"
```

**Pre Gmail - vytvorenie App Password:**

1. Choďte na https://myaccount.google.com/security
2. Zapnite dvojfaktorovú autentifikáciu (ak nie je zapnutá)
3. App passwords → Vyberte "Mail" a "Other" (vlastné meno)
4. Vygenerujte heslo
5. Použite toto 16-znakové heslo v `EMAIL_PASSWORD`

```bash
# Reštartujte službu
sudo systemctl restart bazos-monitor
```

### 🔄 Zmena filtra na Bazos.cz

**Chcete monitorovať niečo iné?**

1. Choďte na https://pc.bazos.cz/graficka/ (alebo inú kategóriu)
2. Nastavte si filtre (lokalita, cena, kategória, hľadaný text)
3. Skopírujte URL z prehliadača
4. Editujte config.py:
   ```bash
   nano ~/bazos_monitor/config.py
   ```
5. Nahraďte `TARGET_URL` novým URL
6. Reštartujte službu:
   ```bash
   sudo systemctl restart bazos-monitor
   ```

---

## 📊 DATABÁZA A ŠTATISTIKY

### Zobrazenie počtu inzerátov

```bash
cd ~/bazos_monitor
./manage.sh count
```

Alebo manuálne:

```bash
cd ~/bazos_monitor
source .venv/bin/activate
python -c "from database import AdDatabase; db = AdDatabase(); print(f'Celkom inzerátov: {db.get_ad_count()}'); db.close()"
```

### Zálohovanie databázy

```bash
# Pomocou helper skriptu
./manage.sh backup

# Alebo manuálne
mkdir -p ~/bazos_monitor/backup
cp ~/bazos_monitor/ads.db ~/bazos_monitor/backup/ads_$(date +%Y%m%d_%H%M%S).db
```

### Reset databázy (začať odznova)

```bash
rm ~/bazos_monitor/ads.db
sudo systemctl restart bazos-monitor
```

### Automatická denná záloha (cron)

```bash
crontab -e
```

Pridajte:

```cron
# Denná záloha databázy o 3:00
0 3 * * * cp ~/bazos_monitor/ads.db ~/bazos_monitor/backup/ads_$(date +\%Y\%m\%d).db

# Vymazanie záloh starších ako 30 dní
0 4 * * * find ~/bazos_monitor/backup/ -name "ads_*.db" -mtime +30 -delete
```

Vytvorte priečinok:

```bash
mkdir -p ~/bazos_monitor/backup
```

---

## 🧪 TESTOVANIE

### Test scrapera (bez spustenia služby)

```bash
cd ~/bazos_monitor
source .venv/bin/activate
python test_scraper.py
```

### Test celého systému (jedna kontrola)

```bash
cd ~/bazos_monitor
source .venv/bin/activate
python test_full_system.py
```

### Manuálne spustenie (nie ako služba)

```bash
cd ~/bazos_monitor
./start_monitor.sh
# Ctrl+C na zastavenie
```

---

## 🔍 MONITOROVANIE VÝKONU

### CPU a RAM usage

```bash
# Reálny čas
top -p $(pgrep -f "python.*main.py")

# Alebo s htop (krajší výstup)
htop -p $(pgrep -f "python.*main.py")
```

**Typická spotreba:**

- CPU: ~0.5% (pri kontrole 2-3%)
- RAM: ~50-80 MB
- Disk: ~10-20 MB (databáza)

### Veľkosť databázy a logov

```bash
# Veľkosť databázy
du -h ~/bazos_monitor/ads.db

# Veľkosť logov
du -h ~/bazos_monitor/ad_monitor.log

# Celkový priečinok
du -sh ~/bazos_monitor
```

### Počet riadkov v logu

```bash
wc -l ~/bazos_monitor/ad_monitor.log
```

---

## 🛠️ RIEŠENIE PROBLÉMOV

### Služba sa nespúšťa

```bash
# 1. Skontrolujte logy
sudo journalctl -u bazos-monitor -n 50 --no-pager

# 2. Status služby
sudo systemctl status bazos-monitor

# 3. Skúste spustiť manuálne
cd ~/bazos_monitor
source .venv/bin/activate
python main.py
```

### Python nie je nainštalovaný

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv -y
```

### SSL certifikát chyby

```bash
sudo apt update
sudo apt install ca-certificates -y
sudo update-ca-certificates
```

### Služba zlyháva po reštarte servera

```bash
# Skontrolujte či je enabled auto-start
sudo systemctl is-enabled bazos-monitor

# Povoľte auto-start
sudo systemctl enable bazos-monitor

# Reštartujte server a overte
sudo reboot
# Po reštarte:
sudo systemctl status bazos-monitor
```

### Program nenachádza inzeráty

```bash
# Test scrapera
cd ~/bazos_monitor
source .venv/bin/activate
python test_scraper.py

# Skontrolujte URL v config.py
nano config.py
```

### Chyby v databáze

```bash
# Vytvoriť zálohu a reset
cp ~/bazos_monitor/ads.db ~/bazos_monitor/ads_backup.db
rm ~/bazos_monitor/ads.db
sudo systemctl restart bazos-monitor
```

---

## 📁 ŠTRUKTÚRA PROJEKTU

```
bazos_monitor/
├── main.py                  # Hlavný monitoring skript
├── scraper.py              # Scraping inzerátov z Bazos.cz
├── database.py             # SQLite databáza
├── notifier.py             # Notifikácie (console/email/file)
├── config.py               # Konfigurácia
├── requirements.txt        # Python závislosti
│
├── install_armbian.sh      # Automatická inštalácia
├── start_monitor.sh        # Manuálny štart
├── manage.sh               # Helper pre správu služby
│
├── test_scraper.py         # Test scrapera
├── test_full_system.py     # Test celého systému
│
├── ads.db                  # SQLite databáza (vytvorí sa automaticky)
├── ad_monitor.log          # Log súbor (vytvorí sa automaticky)
│
├── README.md               # Tento súbor
├── DEPLOY_ARMBIAN.md       # Deployment návod
├── ARMBIAN_INSTALL.md      # Detailná dokumentácia
└── QUICK_START.md          # Rýchly prehľad príkazov
```

---

## 💡 UŽITOČNÉ TIPY

### 1. Vzdialený prístup k logom cez web

```bash
# Inštalácia nginx
sudo apt install nginx -y

# Vytvorenie linku na logy
sudo ln -s ~/bazos_monitor/ad_monitor.log /var/www/html/bazos_log.txt

# Nastavenie práv
sudo chmod 644 ~/bazos_monitor/ad_monitor.log

# Prístup v prehliadači: http://armbian-ip/bazos_log.txt
```

### 2. Notifikácie na mobil

- Použite email notifikácie s emailom ktorý máte na mobile
- Alebo použite Telegram bot (vyžaduje rozšírenie projektu)

### 3. Monitorovanie viacerých filtrov

Môžete spustiť viac inštancií s rôznymi filtrami:

```bash
# Vytvorte kópiu projektu
cp -r ~/bazos_monitor ~/bazos_monitor_rtx4090
cd ~/bazos_monitor_rtx4090

# Upravte config.py s iným filtrom
nano config.py

# Upravte systemd service (zmeňte názov a cesty)
sudo nano /etc/systemd/system/bazos-monitor-rtx.service

# Spustite druhú inštanciu
sudo systemctl daemon-reload
sudo systemctl start bazos-monitor-rtx
sudo systemctl enable bazos-monitor-rtx
```

### 4. Šetrenie energie

Monitor je už veľmi šetrný, ale ak chcete ešte viac:

```python
# V config.py zvýšte interval
CHECK_INTERVAL = 600  # 10 minút namiesto 5
```

---

## 📖 ĎALŠIE DOKUMENTY

- **[DEPLOY_ARMBIAN.md](DEPLOY_ARMBIAN.md)** - Krok za krokom deployment (Git, SCP, WinSCP)
- **[ARMBIAN_INSTALL.md](ARMBIAN_INSTALL.md)** - Podrobná dokumentácia (systemd, logy, zálohy, bezpečnosť)
- **[QUICK_START.md](QUICK_START.md)** - Rýchly prehľad všetkých príkazov

---

## 🔐 BEZPEČNOSŤ

### Základné odporúčania:

1. **SSH kľúče** - Používajte SSH kľúče namiesto hesiel
2. **Firewall** - Nastavte UFW firewall:
   ```bash
   sudo apt install ufw
   sudo ufw allow ssh
   sudo ufw enable
   ```
3. **Aktualizácie** - Pravidelne aktualizujte systém:
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```
4. **Práva súborov** - Služba beží pod vaším používateľom (nie root)

---

## 🤝 PODPORA

**Pri problémoch:**

1. **Skontrolujte logy:**

   ```bash
   sudo journalctl -u bazos-monitor -n 50
   tail -50 ~/bazos_monitor/ad_monitor.log
   ```

2. **Status služby:**

   ```bash
   sudo systemctl status bazos-monitor
   ```

3. **Manuálny test:**

   ```bash
   cd ~/bazos_monitor
   source .venv/bin/activate
   python main.py
   ```

4. **Test scrapera:**
   ```bash
   cd ~/bazos_monitor
   source .venv/bin/activate
   python test_scraper.py
   ```

---

## 📝 CHANGELOG

**v1.0.0** (9.12.2025)

- ✅ Funkčný scraping Bazos.cz
- ✅ SQLite databáza
- ✅ Systemd služba
- ✅ Email notifikácie
- ✅ Kompletná dokumentácia
- ✅ Testované na Orange Pi Zero 2W

---

**Vytvorené**: 9.12.2025  
**Python verzia**: 3.7+  
**Platforma**: Armbian/Debian/Ubuntu  
**Autor**: Váš Projekt  
**Status**: ✅ Plne funkčné a testované  
**Licencia**: Osobné použitie
