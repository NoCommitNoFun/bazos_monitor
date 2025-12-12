#!/usr/bin/env python3
"""
Test skript pre kontrolu GPU filtra
Testuje či filter správne detekuje GPU s 8GB+ VRAM
"""
import logging
from gpu_filter import GPUFilter

# Nastavenie logovania
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Testovacie vzorky
TEST_CASES = [
    # Pozitívne prípady - mali by prejsť filtrom (8GB+)
    ("RTX 3060 Ti 8GB GDDR6", True),
    ("Gainward GeForce RTX 2060 Super Ghost 8GB GDDR6", True),
    ("RTX 3070 Eagle OC 8GB", True),
    ("AMD Radeon RX 6700 XT 12GB", True),
    ("GTX 1080 Ti 11GB GDDR5X", True),
    ("RTX 3080 10GB Gaming", True),
    ("RX 6600 XT 8 GB", True),
    ("Nvidia RTX 4070 12GB", True),
    ("Radeon VII 16GB HBM2", True),
    ("RTX 2080 Super 8GB", True),
    ("GTX 1070 8GB", True),
    ("Sapphire RX 5700 XT 8GB", True),
    ("Titan Xp 12GB", True),
    ("RTX 3090 24GB", True),
    
    # Negatívne prípady - nemali by prejsť filtrom (menej ako 8GB)
    ("GTX 1060 6GB Gaming", False),
    ("RX 580 4GB GDDR5", False),
    ("GTX 1650 4GB", False),
    ("RX 570 4GB", False),
    ("GTX 960 2GB", False),
    ("GT 1030 2GB", False),
    ("RX 560 2GB", False),
    ("GTX 750 Ti 2GB", False),
    ("Quadro K2000 2GB", False),
    ("GT 730 1GB", False),
    
    # Bez uvedenej VRAM ale známe modely 8GB+
    ("RTX 3070 Eagle OC", True),
    ("GTX 1080 Founders Edition", True),
    ("RX 6600 XT Gaming", True),
    ("RTX 2070 Super", True),
    
    # Bez uvedenej VRAM a neznáme/staršie modely
    ("GTX 970", False),  # 4GB, ale nie je v known_8gb_plus_gpus
    ("R9 290X", False),  # 4GB
]

def main():
    """Testuje GPU filter"""
    print("="*70)
    print("TEST GPU FILTRA (8GB+ VRAM)")
    print("="*70)
    
    gpu_filter = GPUFilter(min_vram_gb=8)
    
    passed = 0
    failed = 0
    
    for text, expected in TEST_CASES:
        result = gpu_filter.has_sufficient_vram(text)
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
        
        # Ukážeme detekovanú VRAM
        vram = gpu_filter.extract_vram_gb(text)
        if vram > 0:
            print(f"  Detekovaná VRAM: {vram} GB")
    
    print("\n" + "="*70)
    print(f"VÝSLEDKY: {passed} úspešných, {failed} neúspešných z {len(TEST_CASES)} testov")
    print("="*70)
    
    if failed == 0:
        print("✓ Všetky testy prešli!")
    else:
        print(f"✗ {failed} testov zlyhalo!")

if __name__ == "__main__":
    main()
