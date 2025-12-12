#!/usr/bin/env python3
"""Quick test GPU filtra na real data"""
import logging
from scraper import AdScraper
from gpu_filter import GPUFilter

logging.basicConfig(level=logging.INFO, format='%(message)s')

print("="*70)
print("QUICK TEST: GPU FILTER NA REÁLNYCH DÁTACH")
print("="*70)

# Stiahni prvé 2 stránky
scraper = AdScraper('https://pc.bazos.cz/graficka/?hledat=&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=5000&Submit=Hledat&order=&crp=&kitx=ano')
ads = scraper.fetch_ads(max_pages=2)

print(f"\nStiahnutych: {len(ads)} grafickych kariet")

# Aplikuj GPU filter
gpu_filter = GPUFilter(min_vram_gb=8)
filtered = gpu_filter.filter_ads(ads)

print(f"\n{'='*70}")
print(f"VYSLEDOK: {len(filtered)}/{len(ads)} GPU ma 8GB+ VRAM")
print(f"{'='*70}\n")

# Zobraz prvych 15
for i, ad in enumerate(filtered[:15], 1):
    print(f"{i}. {ad['title'][:55]}")
    print(f"   Cena: {ad['price']}")
    # Ukaz ci sa nasla VRAM
    search_text = f"{ad['title']} {ad.get('description', '')}"
    vram = gpu_filter.extract_vram_gb(search_text)
    if vram > 0:
        print(f"   VRAM: {vram} GB")
    print()
