#!/usr/bin/env python3
"""Skript na kontrolu stránkovania na Bazos.cz"""

import requests
from bs4 import BeautifulSoup
from urllib3 import disable_warnings
from urllib3.exceptions import InsecureRequestWarning

disable_warnings(InsecureRequestWarning)

url = "https://pc.bazos.cz/graficka/?hledat=&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=5000&Submit=Hledat&order=&crp=&kitx=ano"

print("Sťahujem prvú stránku...")
response = requests.get(url, verify=False)
soup = BeautifulSoup(response.text, 'lxml')

# Hľadám stránkovanie
strankovanie = soup.find('div', class_='strankovani')

if strankovanie:
    print("\n=== NÁJDENÉ STRÁNKOVANIE ===")
    print(strankovanie.prettify())
    print("\n=== ODKAZY V STRÁNKOVANÍ ===")
    for a in strankovanie.find_all('a'):
        print(f"{a.text.strip()}: {a.get('href')}")
else:
    print("\nStránkovanie nenájdené, hľadám alternatívy...")
    
    # Skúsime nájsť všetky linky ktoré môžu byť stránkovanie
    all_links = soup.find_all('a', href=True)
    pagination_links = [a for a in all_links if '20' in a.get('href', '') or 'offset' in a.get('href', '') or a.text.strip().isdigit()]
    
    if pagination_links:
        print("\nNájdené potenciálne stránkovacie odkazy:")
        for link in pagination_links[:10]:  # Prvých 10
            print(f"{link.text.strip()}: {link.get('href')}")
    else:
        print("Žiadne stránkovacie odkazy nenájdené")

# Spočítame koľko je inzerátov
inzeraty = soup.find_all('div', class_='inzeraty')
print(f"\n=== POČET INZERÁTOV NA STRÁNKE: {len(inzeraty)} ===")
