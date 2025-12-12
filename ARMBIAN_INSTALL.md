# 🚀 INŠTALÁCIA NA ARMBIAN/LINUX SERVER

Návod na nasadenie monitoru grafických kariet na Armbian server.

## 📋 Predpoklady

- Armbian/Debian/Ubuntu server
- Prístup cez SSH
- Python 3.7 alebo novší
- Internetové pripojenie

## 🔧 Inštalácia

### 1. Pripojenie na server

```bash
ssh uzivatel@ip-server
```

### 2. Nahranie projektu na server

**Možnosť A - Git (odporúčané):**

```bash
cd ~
git clone <url-repozitara> bazos_monitor
cd bazos_monitor
```

**Možnosť B - SCP/SFTP:**

```bash
# Z vášho lokálneho PC
scp -r bazos_handler uzivatel@ip-server:~/bazos_monitor
```

**Možnosť C - Ručné kopírovanie:**
Použite WinSCP, FileZilla alebo podobný nástroj na nahranie celého priečinka.

### 3. Inštalácia na serveri

```bash
cd ~/bazos_monitor
chmod +x install_armbian.sh
./install_armbian.sh
```

Inštalačný skript automaticky:

- ✅ Skontroluje Python inštaláciu
- ✅ Vytvorí virtuálne prostredie
- ✅ Nainštaluje závislosti
- ✅ Otestuje scraper
- ✅ Vytvorí systemd service

## 🎮 Správa služby

### Spustenie monitoringu

```bash
sudo systemctl start bazos-monitor
```

### Zastavenie monitoringu

```bash
sudo systemctl stop bazos-monitor
```

### Reštart

```bash
sudo systemctl restart bazos-monitor
```

### Status (stav služby)

```bash
sudo systemctl status bazos-monitor
```

### Automatické spustenie pri štarte systému

```bash
sudo systemctl enable bazos-monitor
```

### Vypnutie automatického spustenia

```bash
sudo systemctl disable bazos-monitor
```

## 📊 Sledovanie logov

### V reálnom čase (systemd logy)

```bash
sudo journalctl -u bazos-monitor -f
```

### Súbor s logmi

```bash
tail -f ~/bazos_monitor/ad_monitor.log
```

### Posledných 50 riadkov

```bash
tail -50 ~/bazos_monitor/ad_monitor.log
```

### Hľadanie nových inzerátov v logoch

```bash
grep "Nájdených.*nových inzerátov" ~/bazos_monitor/ad_monitor.log
```

## 🔄 Aktualizácia konfigurácie

### 1. Editujte config.py

```bash
cd ~/bazos_monitor
nano config.py
```

### 2. Reštartujte službu

```bash
sudo systemctl restart bazos-monitor
```

## 🧪 Testovanie bez služby

### Test scrapera (jedna kontrola)

```bash
cd ~/bazos_monitor
source .venv/bin/activate
python test_scraper.py
```

### Test celého systému

```bash
cd ~/bazos_monitor
source .venv/bin/activate
python test_full_system.py
```

### Manuálne spustenie (bez systemd)

```bash
cd ~/bazos_monitor
./start_monitor.sh
# Alebo
source .venv/bin/activate
python main.py
```

## 💾 Databáza a údaje

### Umiestnenie databázy

```
~/bazos_monitor/ads.db
```

### Zobrazenie štatistík

```bash
cd ~/bazos_monitor
source .venv/bin/activate
python -c "from database import AdDatabase; db = AdDatabase(); print(f'Celkom inzerátov: {db.get_ad_count()}'); db.close()"
```

### Reset databázy (zmazanie všetkých údajov)

```bash
cd ~/bazos_monitor
rm ads.db
sudo systemctl restart bazos-monitor
```

### Záloha databázy

```bash
cp ~/bazos_monitor/ads.db ~/bazos_monitor/ads_backup_$(date +%Y%m%d).db
```

## 📧 Email notifikácie

### 1. Upravte config.py

```bash
nano ~/bazos_monitor/config.py
```

```python
NOTIFICATION_METHOD = "email"
EMAIL_SMTP_SERVER = "smtp.gmail.com"
EMAIL_SMTP_PORT = 587
EMAIL_FROM = "vas.email@gmail.com"
EMAIL_PASSWORD = "app_password"  # Pre Gmail vytvořte App Password!
EMAIL_TO = "prijemca@gmail.com"
```

### 2. Pre Gmail vytvorte App Password

1. Choďte na: https://myaccount.google.com/security
2. Dvojfaktorová autentifikácia → App passwords
3. Vytvorte nové heslo pre aplikáciu
4. Použite toto heslo v `EMAIL_PASSWORD`

### 3. Reštartujte službu

```bash
sudo systemctl restart bazos-monitor
```

## 🔧 Riešenie problémov

### Služba sa nespúšťa

```bash
# Skontrolujte logy
sudo journalctl -u bazos-monitor -n 50

# Skontrolujte status
sudo systemctl status bazos-monitor

# Skúste spustiť manuálne
cd ~/bazos_monitor
source .venv/bin/activate
python main.py
```

### SSL certifikát chyby

```bash
# Inštalujte certifikáty
sudo apt update
sudo apt install ca-certificates -y
```

### Nedostatok pamäte (na malých zariadeniach)

Upravte `config.py`:

```python
CHECK_INTERVAL = 600  # Zvýšte interval na 10 minút
```

### Python chyby

```bash
# Preinštalujte závislosti
cd ~/bazos_monitor
source .venv/bin/activate
pip install --upgrade -r requirements.txt
```

## 🔐 Zabezpečenie

### Odporúčania:

1. **SSH prístup** - Používajte SSH kľúče namiesto hesiel
2. **Firewall** - Nastavte UFW firewall
3. **Aktualizácie** - Pravidelne aktualizujte systém:
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

## 📊 Monitorovanie výkonu

### Využitie CPU a RAM

```bash
# Aktuálne použitie
top -p $(pgrep -f "python.*main.py")

# Alebo htop
htop -p $(pgrep -f "python.*main.py")
```

### Veľkosť databázy

```bash
du -h ~/bazos_monitor/ads.db
```

### Počet riadkov v logu

```bash
wc -l ~/bazos_monitor/ad_monitor.log
```

## 🔄 Automatická záloha

### Vytvorte cron job pre dennú zálohu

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

Vytvorte priečinok pre zálohy:

```bash
mkdir -p ~/bazos_monitor/backup
```

## 📱 Vzdialený prístup k logom (voliteľné)

### Pomocou web servera (pre zobrazenie logov v prehliadači)

```bash
# Inštalácia nginx
sudo apt install nginx -y

# Vytvorenie symbolického linku
sudo ln -s ~/bazos_monitor/ad_monitor.log /var/www/html/bazos_log.txt

# Prístup cez: http://ip-server/bazos_log.txt
```

## 💡 Užitočné tipy

1. **Nízka spotreba energie** - Služba beží na pozadí s minimálnou záťažou
2. **Automatický reštart** - Pri páde sa služba automaticky reštartuje
3. **Logrotácia** - Logy môžu rásť, nastavte logrotate:

```bash
sudo nano /etc/logrotate.d/bazos-monitor
```

```
/home/uzivatel/bazos_monitor/ad_monitor.log {
    daily
    rotate 7
    compress
    missingok
    notifempty
}
```

---

**Vytvorené**: 9.12.2025  
**Platforma**: Armbian/Debian/Ubuntu  
**Status**: ✅ Pripravené na nasadenie
