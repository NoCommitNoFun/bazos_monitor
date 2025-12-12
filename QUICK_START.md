# 🎯 RÝCHLY ŠTART - Monitoring Bazos.cz

## ✅ Projekt je pripravený!

Váš monitoring grafických kariet na Bazos.cz je plne funkčný a pripravený na použitie.

### 🔧 Čo monitoruje:

- **Stránka**: Bazos.cz - Grafické karty
- **Lokalita**: Brno a okolie (25 km)
- **Cena**: Do 5000 Kč
- **Interval**: Každých 5 minút

### 🚀 Spustenie:

#### 💻 Windows:

**Spôsob 1 - Jednoduchý:**

```
Dvoj-klik na: start_monitor.bat
```

**Spôsob 2 - Cez terminál:**

```powershell
python main.py
```

**Spôsob 3 - Test (jedna kontrola):**

```powershell
python test_full_system.py
```

#### 🐧 Armbian/Linux Server:

**Inštalácia a spustenie:**

```bash
# 1. Nahrajte projekt na server (SCP/Git)
# 2. Spustite inštaláciu
chmod +x install_armbian.sh
./install_armbian.sh

# 3. Spustite službu
sudo systemctl start bazos-monitor

# 4. Sledujte logy
sudo journalctl -u bazos-monitor -f
```

**📖 Podrobný návod pre Armbian**: Pozrite [DEPLOY_ARMBIAN.md](DEPLOY_ARMBIAN.md)

**🔧 Správa služby:**

```bash
./manage.sh start    # Spustenie
./manage.sh stop     # Zastavenie
./manage.sh status   # Status
./manage.sh logs     # Zobrazenie logov
./manage.sh count    # Počet inzerátov
./manage.sh backup   # Záloha databázy
```

### 📋 Prvé spustenie:

Pri prvom spustení program:

1. ✅ Načíta všetky aktuálne inzeráty (približne 20)
2. ✅ Uloží ich do databázy `ads.db`
3. ✅ Zobrazí ich ako "nové" inzeráty (iba pri prvom spustení)
4. ⏳ Začne pravidelne kontrolovať nové inzeráty každých 5 minút

### 🔔 Notifikácie:

Keď sa objaví nový inzerát, zobrazí sa:

```
🔔 NÁJDENÉ NOVÉ INZERÁTY NA BAZOS.CZ!
============================================================

1. Názov grafickej karty
   💰 Cena: 2 500 Kč
   📍 Lokalita: Brno
   🔗 URL: https://pc.bazos.cz/inzerat/...
   📋 Popis: ...
```

### ⚙️ Prispôsobenie:

**Zmena intervalu kontroly:**
Upravte v `config.py`:

```python
CHECK_INTERVAL = 180  # 3 minúty = 180 sekúnd
```

**Zmena filtra na Bazos.cz:**

1. Choďte na https://pc.bazos.cz/graficka/
2. Nastavte svoje filtre (lokalita, cena, atď.)
3. Skopírujte URL z prehliadača
4. Vložte do `config.py`:

```python
TARGET_URL = "vaša_nová_url"
```

**Email notifikácie:**
Upravte v `config.py`:

```python
NOTIFICATION_METHOD = "email"
EMAIL_FROM = "vas.email@gmail.com"
EMAIL_PASSWORD = "app_password"  # Pre Gmail použite App Password!
EMAIL_TO = "prijemca@gmail.com"
```

### 📊 Užitočné súbory:

- `ads.db` - Databáza s inzerátmi
- `ad_monitor.log` - Log súbor
- `config.py` - Nastavenia
- `README.md` - Podrobná dokumentácia

### 🛑 Zastavenie:

Stlačte `Ctrl+C` v okne kde beží program.

### 💡 Tipy:

1. **Nechajte bežať na pozadí** - Program môže bežať celý deň
2. **Skontrolujte log** - Súbor `ad_monitor.log` obsahuje históriu
3. **Databáza rastie** - `ads.db` obsahuje všetky videné inzeráty
4. **Reset databázy** - Vymažte `ads.db` pre začatie odznova

---

**Vytvořené**: 9.12.2025
**Status**: ✅ Plně funkční
**Test**: ✅ 20 inzerátů úspěšně načteno
