#!/bin/bash

# Spúšťací skript pre Armbian/Linux
# Spustí monitoring v aktuálnom termináli

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo "============================================================"
echo "  BAZOS.CZ - MONITOR GRAFICKÝCH KARIET"
echo "============================================================"
echo ""
echo "Spúšťam monitoring..."
echo "Pre zastavenie použite Ctrl+C"
echo ""

# Aktivácia virtuálneho prostredia a spustenie
source .venv/bin/activate
python main.py
