"""
Debug skript pre analýzu HTML štruktúry Bazos.cz
"""
import requests
from bs4 import BeautifulSoup
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "https://pc.bazos.cz/graficka/?hledat=&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=5000&Submit=Hledat&order=&crp=&kitx=ano"

print("Sťahujem stránku...")
response = requests.get(url, verify=False, timeout=10)
print(f"Status: {response.status_code}")

soup = BeautifulSoup(response.content, 'html.parser')

print("\n" + "="*60)
print("ANALÝZA ŠTRUKTÚRY PRVÉHO INZERÁTU:")
print("="*60)

# Nájdeme prvý kontainer s inzerátom
containers = soup.find_all('div', class_='inzeraty')
print(f"Počet kontainerov: {len(containers)}")

if containers:
    first = containers[0]
    print("\nPrvý kontainer HTML:")
    print(first.prettify()[:1000])
    
    print("\n" + "-"*60)
    print("HĽADANIE ELEMENTOV V PRVOM KONTAINERI:")
    print("-"*60)
    
    # Hľadáme nadpis
    nadpis = first.find('div', class_='inzeratynadpis')
    print(f"\nDiv.inzeratynadpis: {nadpis is not None}")
    if nadpis:
        print(f"  Obsah: {nadpis.get_text(strip=True)[:100]}")
        link = nadpis.find('a')
        print(f"  Link: {link.get('href') if link else 'Nie je'}")
    
    # Hľadáme cenu
    cena = first.find('div', class_='inzeratycena')
    print(f"\nDiv.inzeratycena: {cena is not None}")
    if cena:
        print(f"  Obsah: {cena.get_text(strip=True)}")
    
    # Hľadáme lokalitu
    lok = first.find('div', class_='inzeratylok')
    print(f"\nDiv.inzeratylok: {lok is not None}")
    if lok:
        print(f"  Obsah: {lok.get_text(strip=True)}")
    
    # Hľadáme popis
    popis = first.find('div', class_='popis')
    print(f"\nDiv.popis: {popis is not None}")
    if popis:
        print(f"  Obsah: {popis.get_text(strip=True)[:100]}...")
    
    # Všetky divy v kontaineri
    print("\n" + "-"*60)
    print("VŠETKY DIVY V KONTAINERI:")
    all_divs = first.find_all('div')
    for div in all_divs[:10]:
        print(f"  Div class: {div.get('class')}")
