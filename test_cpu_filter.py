#!/usr/bin/env python3
"""
Test skript pre kontrolu CPU filtra
Testuje či filter správne detekuje 6+ jadrové procesory
"""
import logging
from cpu_filter import CPUFilter

# Nastavenie logovania
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Testovacie vzorky
TEST_CASES = [
    # Pozitívne prípady - mali by prejsť filtrom (6+ jadier)
    ("PC s Ryzen 5 1600 6-jadrový procesor", True),
    ("Gaming PC R5 1600 GTX 1060", True),
    ("PC Ryzen 5 2600 16GB RAM", True),
    ("Herný PC R5 3600 RX 580", True),
    ("Ryzen 7 3700X 8 jadier", True),
    ("PC s procesorom i5-8400", True),
    ("Intel i5 8400 Coffee Lake", True),
    ("Gaming PC i5-9400F", True),
    ("Stolný PC i7-8700", True),
    ("PC Intel i7 9700K", True),
    ("i5-10400 6 cores", True),
    ("Intel Core i9-9900K", True),
    ("Ryzen 9 5900X 12-core", True),
    
    # Negatívne prípady - nemali by prejsť filtrom (menej ako 6 jadier)
    ("PC s Ryzen 3 1200 4-jadrový", False),
    ("Intel i5-7400 Kaby Lake", False),
    ("PC i3-8100 quad core", False),
    ("Ryzen 3 2200G 4 jadra", False),
    ("Intel i5-6600K", False),
    ("PC s procesorom i7-7700", False),
    ("AMD A10-7860K", False),
    ("Intel Pentium G4560", False),
    ("Celeron G3900", False),
    
    # Základné dosky s procesormi
    ("Základná doska ASUS + Ryzen 5 1600", True),
    ("MB Gigabyte + i5-8400 Coffee Lake", True),
    ("Doska s Ryzen 7 2700X osadená", True),
    ("Základka s i5-7500 procesor", False),
]

def main():
    """Testuje CPU filter"""
    print("="*70)
    print("TEST CPU FILTRA (6+ JADROVÉ PROCESORY)")
    print("="*70)
    
    cpu_filter = CPUFilter()
    
    passed = 0
    failed = 0
    
    for text, expected in TEST_CASES:
        result = cpu_filter.has_6_core_cpu(text)
        status = "✓ PASS" if result == expected else "✗ FAIL"
        
        if result == expected:
            passed += 1
        else:
            failed += 1
        
        expected_str = "Prejde" if expected else "Neprejde"
        result_str = "Prešiel" if result else "Neprešiel"
        
        print(f"\n{status}")
        print(f"  Text: {text}")
        print(f"  Očakávané: {expected_str} | Výsledok: {result_str}")
    
    print("\n" + "="*70)
    print(f"VÝSLEDKY: {passed} úspešných, {failed} neúspešných z {len(TEST_CASES)} testov")
    print("="*70)
    
    if failed == 0:
        print("✓ Všetky testy prešli!")
    else:
        print(f"✗ {failed} testov zlyhalo!")

if __name__ == "__main__":
    main()
