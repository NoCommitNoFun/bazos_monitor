"""
Zobrazenie obsahu databázy
"""
import sqlite3
from datetime import datetime

def show_database():
    """Zobrazí všetky inzeráty v databáze"""
    try:
        conn = sqlite3.connect('ads.db')
        cursor = conn.cursor()
        
        # Zistíme celkový počet inzerátov
        cursor.execute("SELECT COUNT(*) FROM ads")
        total = cursor.fetchone()[0]
        
        print("\n" + "="*80)
        print(f"DATABAZA INZERATOV - CELKOM {total} INZERATOV")
        print("="*80)
        
        if total == 0:
            print("\nDatabaza je prazdna.")
            return
        
        # Získame štatistiky podľa kategórií
        cursor.execute("""
            SELECT category, COUNT(*) as count 
            FROM ads 
            GROUP BY category 
            ORDER BY count DESC
        """)
        
        print("\nSTATISTIKY PODLA KATEGORII:")
        print("-" * 80)
        for category, count in cursor.fetchall():
            print(f"  {category}: {count} inzeratov")
        
        # Zobrazíme všetky inzeráty zoskupené podľa kategórie
        cursor.execute("""
            SELECT category, title, price, location, first_seen, url 
            FROM ads 
            ORDER BY category, first_seen DESC
        """)
        
        current_category = None
        index = 1
        
        for category, title, price, location, first_seen, url in cursor.fetchall():
            if category != current_category:
                current_category = category
                print(f"\n{'='*80}")
                print(f"{current_category.upper()}")
                print("="*80)
                index = 1
            
            # Formátujeme dátum
            try:
                dt = datetime.fromisoformat(first_seen)
                date_str = dt.strftime("%d.%m.%Y %H:%M")
            except:
                date_str = first_seen
            
            print(f"\n{index}. {title[:70]}")
            if len(title) > 70:
                print(f"   ...{title[70:]}")
            print(f"   Cena: {price}")
            print(f"   Lokalita: {location}")
            print(f"   Pridane: {date_str}")
            print(f"   URL: {url}")
            index += 1
        
        print("\n" + "="*80)
        
        conn.close()
        
    except sqlite3.Error as e:
        print(f"\nChyba pri citani databazy: {e}")
    except FileNotFoundError:
        print("\nDatabaza ads.db neexistuje. Spusti najprv main.py alebo test.")

if __name__ == "__main__":
    show_database()
