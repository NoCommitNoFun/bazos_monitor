"""
Modul pre filtrovanie inzerátov podľa CPU špecifikácií
Filtruje len PC a základné dosky s 6+ jadrovými procesormi
"""
import re
import logging

logger = logging.getLogger(__name__)


class CPUFilter:
    """Trieda pre filtrovanie inzerátov podľa CPU parametrov"""
    
    # AMD Ryzen procesory s 6+ jadrami (od Ryzen 1600)
    AMD_6_CORE_PATTERNS = [
        # Ryzen 1xxx séria
        r'ryzen\s*5\s*1600',
        r'r5\s*1600',
        # Ryzen 2xxx séria
        r'ryzen\s*5\s*2600',
        r'r5\s*2600',
        # Ryzen 3xxx séria
        r'ryzen\s*5\s*3600',
        r'ryzen\s*5\s*3500',
        r'r5\s*3600',
        r'r5\s*3500',
        # Ryzen 5xxx séria
        r'ryzen\s*5\s*5600',
        r'ryzen\s*5\s*5500',
        r'r5\s*5600',
        r'r5\s*5500',
        # Ryzen 7xxx séria (všetky Ryzen 7 majú 8+ jadier)
        r'ryzen\s*7',
        r'r7\s*\d{4}',
        # Ryzen 9xxx séria (všetky Ryzen 9 majú 12+ jadier)
        r'ryzen\s*9',
        r'r9\s*\d{4}',
    ]
    
    # Intel procesory s 6+ jadrami (od i5-8400)
    INTEL_6_CORE_PATTERNS = [
        # i5 8. generácia (Coffee Lake) a vyššie
        r'i5[- ]8\d{3}',
        r'i5[- ]9\d{3}',
        r'i5[- ]1\d{4}',  # 10., 11., 12., 13., 14. generácia
        # i7 8. generácia a vyššie (všetky majú 6+ jadier)
        r'i7[- ]8\d{3}',
        r'i7[- ]9\d{3}',
        r'i7[- ]1\d{4}',
        # i9 (všetky majú 8+ jadier)
        r'i9[- ]\d{4,5}',
    ]
    
    def __init__(self):
        """Inicializácia CPU filtra"""
        # Kompilujeme regex vzory pre rýchlejšie vyhľadávanie
        self.amd_patterns = [re.compile(pattern, re.IGNORECASE) for pattern in self.AMD_6_CORE_PATTERNS]
        self.intel_patterns = [re.compile(pattern, re.IGNORECASE) for pattern in self.INTEL_6_CORE_PATTERNS]
    
    def has_6_core_cpu(self, text: str) -> bool:
        """
        Skontroluje či text obsahuje zmienku o 6+ jadrovom procesore
        
        Args:
            text: Text na kontrolu (title + description)
            
        Returns:
            bool: True ak obsahuje 6+ jadrový procesor
        """
        if not text:
            return False
        
        # Kontrola AMD procesorov
        for pattern in self.amd_patterns:
            if pattern.search(text):
                logger.debug(f"Nájdený AMD procesor: {pattern.pattern}")
                return True
        
        # Kontrola Intel procesorov
        for pattern in self.intel_patterns:
            if pattern.search(text):
                logger.debug(f"Nájdený Intel procesor: {pattern.pattern}")
                return True
        
        return False
    
    def filter_ads(self, ads: list) -> list:
        """
        Filtruje inzeráty - necháva len tie s 6+ jadrovými procesormi
        
        Args:
            ads: Zoznam inzerátov
            
        Returns:
            list: Filtrovaný zoznam inzerátov
        """
        filtered_ads = []
        
        for ad in ads:
            # Spojíme title a description pre vyhľadávanie
            search_text = f"{ad.get('title', '')} {ad.get('description', '')}"
            
            if self.has_6_core_cpu(search_text):
                filtered_ads.append(ad)
                logger.info(f"✓ Prešiel filtrom: {ad.get('title', 'N/A')[:50]}")
            else:
                logger.debug(f"✗ Neprešiel filtrom: {ad.get('title', 'N/A')[:50]}")
        
        logger.info(f"Filtrované: {len(filtered_ads)}/{len(ads)} inzerátov prešlo CPU filtrom")
        return filtered_ads
