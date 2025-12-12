#!/bin/bash

# Helper skript pre správu Bazos monitoru na Armbian serveri

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

function show_help() {
    echo "============================================================"
    echo "  BAZOS MONITOR - Armbian Helper"
    echo "============================================================"
    echo ""
    echo "Použitie: ./manage.sh [príkaz]"
    echo ""
    echo "Dostupné príkazy:"
    echo ""
    echo "  start       - Spustí službu"
    echo "  stop        - Zastaví službu"
    echo "  restart     - Reštartuje službu"
    echo "  status      - Zobrazí status služby"
    echo "  enable      - Aktivuje automatické spúšťanie pri štarte"
    echo "  disable     - Deaktivuje automatické spúšťanie"
    echo "  logs        - Zobrazí logy v reálnom čase"
    echo "  logfile     - Zobrazí log súbor"
    echo "  test        - Spustí test scrapera"
    echo "  count       - Zobrazí počet inzerátov v databáze"
    echo "  backup      - Vytvorí zálohu databázy"
    echo "  edit        - Upraví konfiguráciu"
    echo "  update      - Aktualizuje závislosti"
    echo ""
    echo "Príklady:"
    echo "  ./manage.sh start"
    echo "  ./manage.sh logs"
    echo "  ./manage.sh count"
    echo ""
    echo "============================================================"
}

case "$1" in
    start)
        echo "🚀 Spúšťam službu..."
        sudo systemctl start bazos-monitor
        sudo systemctl status bazos-monitor --no-pager
        ;;
    
    stop)
        echo "🛑 Zastavujem službu..."
        sudo systemctl stop bazos-monitor
        sudo systemctl status bazos-monitor --no-pager
        ;;
    
    restart)
        echo "🔄 Reštartujem službu..."
        sudo systemctl restart bazos-monitor
        sudo systemctl status bazos-monitor --no-pager
        ;;
    
    status)
        echo "📊 Status služby:"
        sudo systemctl status bazos-monitor --no-pager
        ;;
    
    enable)
        echo "✅ Aktivujem automatické spúšťanie..."
        sudo systemctl enable bazos-monitor
        echo "✅ Služba sa bude spúšťať pri štarte systému"
        ;;
    
    disable)
        echo "❌ Deaktivujem automatické spúšťanie..."
        sudo systemctl disable bazos-monitor
        echo "✅ Služba sa nebude spúšťať pri štarte systému"
        ;;
    
    logs)
        echo "📋 Zobrazujem logy (Ctrl+C pre ukončenie)..."
        echo ""
        sudo journalctl -u bazos-monitor -f
        ;;
    
    logfile)
        echo "📋 Zobrazujem log súbor (Ctrl+C pre ukončenie)..."
        echo ""
        tail -f "$SCRIPT_DIR/ad_monitor.log"
        ;;
    
    test)
        echo "🧪 Spúšťam test scrapera..."
        source "$SCRIPT_DIR/.venv/bin/activate"
        python "$SCRIPT_DIR/test_scraper.py"
        ;;
    
    count)
        echo "📊 Počítam inzeráty v databáze..."
        source "$SCRIPT_DIR/.venv/bin/activate"
        python -c "from database import AdDatabase; db = AdDatabase(); print(f'\n✅ Celkový počet inzerátov: {db.get_ad_count()}\n'); db.close()"
        ;;
    
    backup)
        BACKUP_DIR="$SCRIPT_DIR/backup"
        mkdir -p "$BACKUP_DIR"
        BACKUP_FILE="$BACKUP_DIR/ads_$(date +%Y%m%d_%H%M%S).db"
        
        if [ -f "$SCRIPT_DIR/ads.db" ]; then
            cp "$SCRIPT_DIR/ads.db" "$BACKUP_FILE"
            echo "✅ Záloha vytvorená: $BACKUP_FILE"
            
            # Zobraz velkosť
            SIZE=$(du -h "$BACKUP_FILE" | cut -f1)
            echo "📦 Veľkosť: $SIZE"
            
            # Zobraz všetky zálohy
            echo ""
            echo "📋 Existujúce zálohy:"
            ls -lh "$BACKUP_DIR"/*.db 2>/dev/null | awk '{print "   " $9 " (" $5 ")"}'
        else
            echo "⚠️  Databáza neexistuje"
        fi
        ;;
    
    edit)
        echo "✏️  Otváram editor konfigurácie..."
        echo ""
        ${EDITOR:-nano} "$SCRIPT_DIR/config.py"
        
        echo ""
        read -p "Chcete reštartovať službu? (y/n) " -n 1 -r
        echo ""
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            echo "🔄 Reštartujem službu..."
            sudo systemctl restart bazos-monitor
            echo "✅ Služba reštartovaná"
        fi
        ;;
    
    update)
        echo "📦 Aktualizujem závislosti..."
        source "$SCRIPT_DIR/.venv/bin/activate"
        pip install --upgrade pip
        pip install --upgrade -r "$SCRIPT_DIR/requirements.txt"
        echo "✅ Závislosti aktualizované"
        
        echo ""
        read -p "Chcete reštartovať službu? (y/n) " -n 1 -r
        echo ""
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            echo "🔄 Reštartujem službu..."
            sudo systemctl restart bazos-monitor
            echo "✅ Služba reštartovaná"
        fi
        ;;
    
    *)
        show_help
        ;;
esac
