"""
Modul pre scraping inzerátov z webovej stránky
"""
import requests
from bs4 import BeautifulSoup
from typing import List, Dict
import logging
from datetime import datetime
import urllib3

# Vypneme varovania o SSL certifikátoch
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

logger = logging.getLogger(__name__)


class AdScraper:
    """Trieda pre sťahovanie a parsovanie inzerátov"""
    
    def __init__(self, target_url: str):
        """
        Inicializácia scrapera
        
        Args:
            target_url: URL adresa stránky s inzerátmi
        """
        self.target_url = target_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def fetch_ads(self, max_pages: int = None) -> List[Dict]:
        """
        Stiahne a spracuje inzeráty z cieľovej stránky vrátane všetkých stránok (pagination)
        
        Args:
            max_pages: Maximálny počet stránok na stiahnutie (None = všetky)
        
        Returns:
            List[Dict]: Zoznam inzerátov ako slovníky
        """
        all_ads = []
        current_url = self.target_url
        page_num = 1
        
        try:
            while current_url:
                logger.info(f"Sťahujem stránku {page_num}: {current_url}")
                
                # Vypneme SSL verifikáciu pre prípad problémov s certifikátmi (napr. firemné proxy)
                response = self.session.get(current_url, timeout=10, verify=False)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.content, 'html.parser')
                ads = self._parse_ads(soup)
                all_ads.extend(ads)
                
                logger.info(f"Nájdených {len(ads)} inzerátov na stránke {page_num}")
                
                # Kontrola či pokračovať na ďalšiu stránku
                if max_pages and page_num >= max_pages:
                    logger.info(f"Dosiahnutý limit stránok ({max_pages})")
                    break
                
                if not ads:  # Ak niet inzerátov, pravdepodobne koniec
                    logger.info("Žiadne inzeráty na stránke, ukončujem")
                    break
                
                # Hľadáme ďalšiu stránku
                next_url = self._get_next_page(soup, current_url)
                if not next_url:
                    logger.info("Niet ďalšej stránky, ukončujem")
                    break
                
                current_url = next_url
                page_num += 1
            
            logger.info(f"Celkom nájdených {len(all_ads)} inzerátov z {page_num} stránok")
            return all_ads
            
        except requests.RequestException as e:
            logger.error(f"Chyba pri sťahovaní stránky: {e}")
            return all_ads  # Vrátime aspoň to čo sme už stiahli
    
    def _parse_ads(self, soup: BeautifulSoup) -> List[Dict]:
        """
        Parsuje HTML a extrahuje údaje o inzerátoch z Bazos.cz
        
        Args:
            soup: BeautifulSoup objekt s HTML obsahom
            
        Returns:
            List[Dict]: Zoznam sparsovaných inzerátov
        """
        ads = []
        
        # Bazos.cz používa div elementy s class='inzeraty' pre každý inzerát
        ad_containers = soup.find_all('div', class_='inzeraty')
        
        if not ad_containers:
            logger.warning("Neboli nájdené žiadne inzeráty (div.inzeraty)")
            return ads
        
        logger.info(f"Nájdených {len(ad_containers)} kontainerov s inzerátmi")
        
        for container in ad_containers:
            try:
                ad = {
                    'id': self._extract_id(container),
                    'title': self._extract_title(container),
                    'price': self._extract_price(container),
                    'url': self._extract_url(container),
                    'description': self._extract_description(container),
                    'location': self._extract_location(container),
                    'scraped_at': datetime.now().isoformat()
                }
                
                # Pridaj len inzeráty s validným ID a titulkom
                if ad['id'] and ad['title']:
                    ads.append(ad)
                else:
                    logger.debug(f"Preskakujem inzerát bez ID alebo názvu")
                    
            except Exception as e:
                logger.warning(f"Chyba pri parsovaní inzerátu: {e}", exc_info=True)
                continue
        
        return ads
    
    def _extract_id(self, container) -> str:
        """Extrahuje ID inzerátu z URL na Bazos.cz"""
        try:
            # Hľadáme h2.nadpis a v ňom link
            nadpis_h2 = container.find('h2', class_='nadpis')
            if nadpis_h2:
                link = nadpis_h2.find('a')
                if link and link.get('href'):
                    # URL má formát: /inzerat/211717318/nazov.php
                    url = link['href']
                    # Extrahujeme číslo z URL
                    import re
                    match = re.search(r'/inzerat/(\d+)/', url)
                    if match:
                        return match.group(1)
        except Exception as e:
            logger.debug(f"Chyba pri extrakcii ID: {e}")
        return ""
    
    def _extract_title(self, container) -> str:
        """Extrahuje názov inzerátu z Bazos.cz"""
        try:
            nadpis_h2 = container.find('h2', class_='nadpis')
            if nadpis_h2:
                link = nadpis_h2.find('a')
                if link:
                    title = link.get_text(strip=True)
                    # Odstránime prípadné biele znaky
                    return ' '.join(title.split())
        except Exception as e:
            logger.debug(f"Chyba pri extrakcii názvu: {e}")
        return "Bez názvu"
    
    def _extract_price(self, container) -> str:
        """Extrahuje cenu inzerátu z Bazos.cz"""
        try:
            # Cena je v div.inzeratycena
            cena_div = container.find('div', class_='inzeratycena')
            if cena_div:
                price_text = cena_div.get_text(strip=True)
                if price_text:
                    return price_text
        except Exception as e:
            logger.debug(f"Chyba pri extrakcii ceny: {e}")
        return "Neuvedená"
    
    def _extract_url(self, container) -> str:
        """Extrahuje URL inzerátu z Bazos.cz"""
        try:
            nadpis_h2 = container.find('h2', class_='nadpis')
            if nadpis_h2:
                link = nadpis_h2.find('a')
                if link and link.get('href'):
                    url = link['href']
                    # Ak je relatívna URL, pridaj doménu
                    if url.startswith('/'):
                        from urllib.parse import urljoin
                        url = urljoin(self.target_url, url)
                    return url
        except Exception as e:
            logger.debug(f"Chyba pri extrakcii URL: {e}")
        return ""
    
    def _extract_description(self, container) -> str:
        """Extrahuje popis inzerátu z Bazos.cz"""
        try:
            # Popis je v div.popis
            popis_div = container.find('div', class_='popis')
            if popis_div:
                desc = popis_div.get_text(strip=True)
                # Očistíme text od prípadných navyše whitespace
                return ' '.join(desc.split())
        except Exception as e:
            logger.debug(f"Chyba pri extrakcii popisu: {e}")
        return ""
    
    def _extract_location(self, container) -> str:
        """Extrahuje lokalitu inzerátu z Bazos.cz"""
        try:
            # Lokalita je v div.inzeratylok
            lok_div = container.find('div', class_='inzeratylok')
            if lok_div:
                location = lok_div.get_text(strip=True)
                return location
        except Exception as e:
            logger.debug(f"Chyba pri extrakcii lokality: {e}")
        return ""
    
    def _get_next_page(self, soup: BeautifulSoup, current_url: str) -> str:
        """
        Nájde URL ďalšej stránky zo stránkovania
        
        Args:
            soup: BeautifulSoup objekt aktuálnej stránky
            current_url: URL aktuálnej stránky
            
        Returns:
            str: URL ďalšej stránky alebo None ak niet
        """
        try:
            # Bazos.cz má stránkovanie v div.strankovani
            strankovanie = soup.find('div', class_='strankovani')
            if not strankovanie:
                return None
            
            # Hľadáme link s textom "Další" (ďalšia stránka)
            dalsi_link = None
            for link in strankovanie.find_all('a'):
                if link.get_text(strip=True) == 'Další':
                    dalsi_link = link
                    break
            
            if dalsi_link and dalsi_link.get('href'):
                next_url = dalsi_link['href']
                # Ak je relatívna URL, konvertuj na absolútnu
                if next_url.startswith('/'):
                    from urllib.parse import urljoin
                    next_url = urljoin('https://pc.bazos.cz', next_url)
                return next_url
                
        except Exception as e:
            logger.debug(f"Chyba pri hľadaní ďalšej stránky: {e}")
        
        return None
