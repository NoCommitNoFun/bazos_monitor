# 🎯 GETTING STARTED - Armbian Server

**Rýchly 10-minútový sprievodca nasadením na Armbian server**

---

## ✅ Čo potrebujete

- Armbian server (Orange Pi, Raspberry Pi, atď.)
- SSH prístup k serveru
- Internetové pripojenie na serveri

---

## 📝 KROK ZA KROKOM

### 1. Pripravte projekt na vašom PC

```bash
# Skontrolujte že máte všetky súbory
dir  # Windows
ls   # Linux/Mac

# Mali by ste vidieť:
# main.py, scraper.py, database.py, notifier.py, config.py
# install_armbian.sh, manage.sh, requirements.txt, atď.
```

### 2. Nahrajte projekt na Armbian server

**NAJJEDNODUCHŠÍ SPÔSOB - WinSCP (Windows):**

1. Stiahnite WinSCP: https://winscp.net/
2. Otvorte WinSCP
3. Pripojte sa na server:
   - File protocol: `SFTP`
   - Host name: `IP adresa vášho Armbian servera`
   - Port: `22`
   - User name: `váš používateľ`
   - Password: `vaše heslo`
4. Na ľavej strane (váš PC): Nájdite priečinok `bazos_handler`
5. Na pravej strane (server): Prejdite do domovského priečinka
6. Ťahajte celý priečinok `bazos_handler` vpravo (na server)
7. Premenujte na serveri na `bazos_monitor`

**ALTERNATÍVA - SCP príkaz:**

```bash
# Z Windows PowerShell
scp -r C:\cesta\k\bazos_handler user@armbian-ip:~/bazos_monitor

# Z Linux/Mac
scp -r ./bazos_handler user@armbian-ip:~/bazos_monitor
```

### 3. Pripojte sa na Armbian server

```bash
ssh user@armbian-ip
# Napríklad: ssh pi@192.168.1.100
```

### 4. Prejdite do priečinka

```bash
cd ~/bazos_monitor
ls  # Skontrolujte že všetky súbory sú tam
```

### 5. Spustite automatickú inštaláciu

```bash
chmod +x install_armbian.sh
./install_armbian.sh
```

**Čo sa stane:**

- Skontroluje sa Python (ak nie je, povie vám ako nainštalovať)
- Vytvorí sa virtuálne prostredie
- Nainštalujú sa závislosti
- Vytvorí sa systemd služba
- Otestuje sa scraper

**Trvanie:** ~2-3 minúty

### 6. Spustite službu

```bash
# Spustenie
sudo systemctl start bazos-monitor

# Povoliť auto-start pri reštarte servera
sudo systemctl enable bazos-monitor
```

### 7. Overte že beží

```bash
# Status
sudo systemctl status bazos-monitor

# Mali by ste vidieť: "Active: active (running)"
```

### 8. Sledujte logy

```bash
# Logy v reálnom čase
sudo journalctl -u bazos-monitor -f

# Mali by ste vidieť:
# "Nájdených X inzerátov"
# "X nových inzerátov"
```

**Pre zastavenie sledovania logov: Ctrl+C**

---

## 🎉 HOTOVO!

Váš monitor teraz beží 24/7 na pozadí a kontroluje nové inzeráty každých 5 minút!

---

## 🔧 Základné príkazy

```bash
# Spustenie/Zastavenie/Reštart
sudo systemctl start bazos-monitor
sudo systemctl stop bazos-monitor
sudo systemctl restart bazos-monitor

# Status (skontrolovať či beží)
sudo systemctl status bazos-monitor

# Logy v reálnom čase
sudo journalctl -u bazos-monitor -f

# Alebo pomocou helper skriptu
cd ~/bazos_monitor
./manage.sh status
./manage.sh logs
./manage.sh count
```

---

## ⚙️ Základná konfigurácia

### Zmena intervalu kontroly

```bash
cd ~/bazos_monitor
nano config.py

# Nájdite riadok:
CHECK_INTERVAL = 300  # 5 minút

# Zmeňte na:
CHECK_INTERVAL = 180  # 3 minúty
# alebo
CHECK_INTERVAL = 600  # 10 minút

# Uložte: Ctrl+O, Enter, Ctrl+X
# Reštartujte:
sudo systemctl restart bazos-monitor
```

### Zmena filtra (iná kategória/cena/lokalita)

```bash
# 1. Choďte na https://pc.bazos.cz/graficka/ v prehliadači
# 2. Nastavte filtre ako chcete
# 3. Skopírujte URL z prehliadača

# 4. Editujte config
nano ~/bazos_monitor/config.py

# 5. Nájdite riadok TARGET_URL a nahraďte novou URL
# 6. Uložte a reštartujte
sudo systemctl restart bazos-monitor
```

### Nastavenie email notifikácií

```bash
nano ~/bazos_monitor/config.py

# Zmeňte:
NOTIFICATION_METHOD = "email"
EMAIL_FROM = "vas.email@gmail.com"
EMAIL_PASSWORD = "app_password"  # Pre Gmail - App Password!
EMAIL_TO = "prijemca@gmail.com"

# Pre Gmail App Password:
# 1. https://myaccount.google.com/security
# 2. App passwords
# 3. Vygenerujte heslo
# 4. Použite toto heslo

# Uložte a reštartujte
sudo systemctl restart bazos-monitor
```

---

## 🐛 Riešenie častých problémov

### Python nie je nainštalovaný

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv -y
```

### Služba sa nespúšťa

```bash
# Pozrite logy
sudo journalctl -u bazos-monitor -n 30

# Skúste spustiť manuálne
cd ~/bazos_monitor
source .venv/bin/activate
python main.py
```

### SSL chyby

```bash
sudo apt install ca-certificates -y
```

### Nenachádza inzeráty

```bash
# Test scrapera
cd ~/bazos_monitor
source .venv/bin/activate
python test_scraper.py
```

---

## 📚 Ďalšie zdroje

- **[README.md](README.md)** - Kompletná dokumentácia
- **[DEPLOY_ARMBIAN.md](DEPLOY_ARMBIAN.md)** - Deployment návod
- **[ARMBIAN_INSTALL.md](ARMBIAN_INSTALL.md)** - Pokročilé nastavenia

---

## 💡 Tipy na záver

1. **Nenechajte terminál otvorený** - Služba beží na pozadí aj keď odpojíte SSH
2. **Sledujte logy pravidelne** - Aspoň raz za deň skontrolujte či všetko funguje
3. **Záloha databázy** - Raz týždenne vytvorte zálohu: `./manage.sh backup`
4. **Aktualizácie servera** - Raz za mesiac: `sudo apt update && sudo apt upgrade`

---

**Čas celej inštalácie: ~10 minút**  
**Ďalšie kroky: Užívajte si automatický monitoring! 🎉**
