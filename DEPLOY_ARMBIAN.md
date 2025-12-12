# 🚀 RÝCHLY NÁVOD - Nasadenie na Armbian Server

## 📦 Krok 1: Príprava projektu (na vašom PC)

```bash
# Skontrolujte že máte všetky súbory
dir  # Windows
ls   # Linux
```

## 📤 Krok 2: Nahranie na server

### Možnosť A: Git (najjednoduchšie)

**1. Vytvorte Git repozitár**

```bash
git init
git add .
git commit -m "Initial commit"
```

**2. Nahratie na GitHub/GitLab**

```bash
# Vytvorte repozitár na GitHub/GitLab
git remote add origin <url-repozitara>
git push -u origin main
```

**3. Na serveri:**

```bash
ssh uzivatel@ip-armbian-servera
git clone <url-repozitara> ~/bazos_monitor
cd ~/bazos_monitor
```

### Možnosť B: SCP (priame kopírovanie)

**Z Windows (PowerShell):**

```powershell
# Nahrajte celý priečinok
scp -r C:\Users\...\bazos_handler uzivatel@ip-servera:~/bazos_monitor
```

**Z Linux/Mac:**

```bash
scp -r ./bazos_handler uzivatel@ip-servera:~/bazos_monitor
```

### Možnosť C: WinSCP/FileZilla

1. Otvorte WinSCP alebo FileZilla
2. Pripojte sa na váš Armbian server
3. Nahrajte celý priečinok `bazos_handler` do `~/bazos_monitor`

## 🔧 Krok 3: Inštalácia na serveri

```bash
# Pripojte sa na server
ssh uzivatel@ip-servera

# Prejdite do priečinka
cd ~/bazos_monitor

# Spustite inštaláciu
chmod +x install_armbian.sh
./install_armbian.sh
```

Inštalácia automaticky:

- ✅ Vytvorí virtuálne prostredie
- ✅ Nainštaluje závislosti
- ✅ Otestuje scraper
- ✅ Vytvorí systemd service

## 🎮 Krok 4: Spustenie

```bash
# Spustite službu
sudo systemctl start bazos-monitor

# Skontrolujte status
sudo systemctl status bazos-monitor

# Sledujte logy
sudo journalctl -u bazos-monitor -f
```

## ✅ Krok 5: Automatické spúšťanie

```bash
# Nastavte automatické spustenie pri štarte systému
sudo systemctl enable bazos-monitor
```

## 📊 Overenie funkčnosti

```bash
# Pozrite posledné logy
tail -20 ~/bazos_monitor/ad_monitor.log

# Počet inzerátov v databáze
cd ~/bazos_monitor
source .venv/bin/activate
python -c "from database import AdDatabase; db = AdDatabase(); print(f'Inzerátov: {db.get_ad_count()}'); db.close()"
```

## 🔄 Aktualizácia konfigurácie

```bash
# Editujte config.py
nano ~/bazos_monitor/config.py

# Uložte (Ctrl+O, Enter, Ctrl+X)

# Reštartujte službu
sudo systemctl restart bazos-monitor
```

## 💡 Užitočné príkazy

```bash
# Status služby
sudo systemctl status bazos-monitor

# Reštart
sudo systemctl restart bazos-monitor

# Zastavenie
sudo systemctl stop bazos-monitor

# Logy v reálnom čase
sudo journalctl -u bazos-monitor -f

# Súbor s logmi
tail -f ~/bazos_monitor/ad_monitor.log
```

## 🆘 Riešenie problémov

### Služba sa nespúšťa

```bash
# Skontrolujte chyby
sudo journalctl -u bazos-monitor -n 50 --no-pager

# Skúste spustiť manuálne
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
```

## 📧 Nastavenie Email notifikácií

```bash
# Editujte config.py
nano ~/bazos_monitor/config.py
```

Zmeňte:

```python
NOTIFICATION_METHOD = "email"
EMAIL_FROM = "vas.email@gmail.com"
EMAIL_PASSWORD = "app_password"  # Pre Gmail vytvorte App Password!
EMAIL_TO = "prijemca@gmail.com"
```

Pre Gmail App Password:

1. https://myaccount.google.com/security
2. 2-Step Verification → App passwords
3. Vygenerujte nové heslo
4. Použite toto heslo v config.py

```bash
# Reštartujte službu
sudo systemctl restart bazos-monitor
```

---

**Trvanie celej inštalácie**: ~5 minút  
**Potrebné znalosti**: Základy Linux príkazového riadku  
**Podpora**: Pozrite [ARMBIAN_INSTALL.md](ARMBIAN_INSTALL.md) pre detaily
