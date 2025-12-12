#!/bin/bash

# Inštalačný skript pre Armbian/Linux server

echo "============================================================"
echo "  BAZOS.CZ MONITOR - INŠTALÁCIA PRE ARMBIAN"
echo "============================================================"
echo ""

# Získanie cesty k projektu
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo "📁 Pracovný adresár: $SCRIPT_DIR"
echo ""

# Kontrola Pythonu
echo "🔍 Kontrola Python inštalácie..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 nie je nainštalovaný!"
    echo "   Spustite: sudo apt update && sudo apt install python3 python3-pip python3-venv -y"
    exit 1
fi

PYTHON_VERSION=$(python3 --version)
echo "✅ Nájdené: $PYTHON_VERSION"
echo ""

# Vytvorenie virtuálneho prostredia
echo "🔧 Vytváram virtuálne prostredie..."
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo "✅ Virtuálne prostredie vytvorené"
else
    echo "ℹ️  Virtuálne prostredie už existuje"
fi
echo ""

# Aktivácia a inštalácia závislostí
echo "📦 Inštalujem závislosti..."
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
echo "✅ Závislosti nainštalované"
echo ""

# Test scrapera
echo "🧪 Testujem scraper..."
python test_scraper.py | head -20
if [ $? -eq 0 ]; then
    echo "✅ Scraper funguje"
else
    echo "⚠️  Scraper má problémy, skontrolujte konfiguráciu"
fi
echo ""

# Vytvorenie systemd service
echo "🔧 Vytváram systemd service..."

SERVICE_FILE="/etc/systemd/system/bazos-monitor.service"

sudo tee "$SERVICE_FILE" > /dev/null <<EOF
[Unit]
Description=Bazos.cz Monitor Grafickych Kariet
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$SCRIPT_DIR
Environment="PATH=$SCRIPT_DIR/.venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
ExecStart=$SCRIPT_DIR/.venv/bin/python $SCRIPT_DIR/main.py
Restart=always
RestartSec=10
StandardOutput=append:$SCRIPT_DIR/ad_monitor.log
StandardError=append:$SCRIPT_DIR/ad_monitor.log

[Install]
WantedBy=multi-user.target
EOF

echo "✅ Service súbor vytvorený: $SERVICE_FILE"
echo ""

# Reload systemd
echo "🔄 Reloadujem systemd..."
sudo systemctl daemon-reload
echo "✅ Systemd reloadnutý"
echo ""

echo "============================================================"
echo "  INŠTALÁCIA DOKONČENÁ!"
echo "============================================================"
echo ""
echo "📋 Dostupné príkazy:"
echo ""
echo "  Spustenie služby:"
echo "    sudo systemctl start bazos-monitor"
echo ""
echo "  Zastavenie služby:"
echo "    sudo systemctl stop bazos-monitor"
echo ""
echo "  Automatické spustenie pri štarte systému:"
echo "    sudo systemctl enable bazos-monitor"
echo ""
echo "  Sledovanie logov v reálnom čase:"
echo "    sudo journalctl -u bazos-monitor -f"
echo ""
echo "  Status služby:"
echo "    sudo systemctl status bazos-monitor"
echo ""
echo "  Zobrazenie log súboru:"
echo "    tail -f ad_monitor.log"
echo ""
echo "============================================================"
