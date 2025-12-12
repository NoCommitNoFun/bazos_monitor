"""
Modul pre filtrovanie grafických kariet podľa VRAM
Filtruje len GPU s 8GB a viac VRAM
"""
import re
import logging

logger = logging.getLogger(__name__)


class GPUFilter:
    """Trieda pre filtrovanie grafických kariet podľa VRAM"""
    
    # Vzory pre detekciu VRAM kapacity
    VRAM_PATTERNS = [
        # Formáty: "8GB", "8 GB", "16GB GDDR6", atď.
        r'(\d+)\s*GB(?:\s+(?:GDDR\d+|VRAM|paměť|pamät|memory))?',
        # Alternatívne formáty
        r'(\d+)GB',
    ]
    
    def __init__(self, min_vram_gb: int = 8):
        """
        Inicializácia GPU filtra
        
        Args:
            min_vram_gb: Minimálna požadovaná VRAM v GB (default: 8)
        """
        self.min_vram_gb = min_vram_gb
        # Kompilujeme regex vzory
        self.vram_patterns = [re.compile(pattern, re.IGNORECASE) for pattern in self.VRAM_PATTERNS]
        
        # Zoznam známych GPU s 8GB+ VRAM (pre prípad, že VRAM nie je v texte)
        self.known_8gb_plus_gpus = [
            # NVIDIA
            r'RTX\s*3060\s*(?:Ti)?',  # RTX 3060 Ti (8GB)
            r'RTX\s*3070',            # RTX 3070 (8GB)
            r'RTX\s*3080',            # RTX 3080 (10GB/12GB)
            r'RTX\s*3090',            # RTX 3090 (24GB)
            r'RTX\s*4060\s*Ti',       # RTX 4060 Ti (8GB/16GB)
            r'RTX\s*4070',            # RTX 4070 (12GB)
            r'RTX\s*4080',            # RTX 4080 (16GB)
            r'RTX\s*4090',            # RTX 4090 (24GB)
            r'RTX\s*2060\s*Super',    # RTX 2060 Super (8GB)
            r'RTX\s*2070',            # RTX 2070 (8GB)
            r'RTX\s*2080',            # RTX 2080 (8GB/11GB)
            r'GTX\s*1070',            # GTX 1070 (8GB)
            r'GTX\s*1080',            # GTX 1080 (8GB)
            r'Titan',                 # Titan série (12GB+)
            
            # AMD - len modely ktoré majú 8GB+, explicitne vylúčime 6500/6400
            r'RX\s*6[67]\d{2}(?!\s*[0-4]00)',  # RX 6600-6999 (ale nie 6400, 6500)
            r'RX\s*76\d{2}',          # RX 7600-7699 (8GB)
            r'RX\s*77\d{2}',          # RX 7700-7799 (12GB)
            r'RX\s*78\d{2}',          # RX 7800-7899 (16GB)
            r'RX\s*79\d{2}',          # RX 7900-7999 (20GB/24GB)
            r'RX\s*5700\s*XT',        # RX 5700 XT (8GB)
            r'Vega\s*56',             # Vega 56 (8GB)
            r'Vega\s*64',             # Vega 64 (8GB)
            r'VII',                   # Radeon VII (16GB)
        ]
        
        self.known_gpu_patterns = [re.compile(pattern, re.IGNORECASE) for pattern in self.known_8gb_plus_gpus]
    
    def extract_vram_gb(self, text: str) -> int:
        """
        Extrahuje kapacitu VRAM z textu
        
        Args:
            text: Text na analýzu
            
        Returns:
            int: Kapacita VRAM v GB, alebo 0 ak nenájdené
        """
        if not text:
            return 0
        
        # Hľadáme všetky výskyty GB v texte
        for pattern in self.vram_patterns:
            matches = pattern.findall(text)
            if matches:
                # Vezmeme najvyššiu hodnotu (často sú uvedené aj iné GB kapacity)
                vram_values = [int(m) if isinstance(m, str) else int(m) for m in matches]
                # Filtrujeme rozumné hodnoty pre GPU (1-48 GB)
                vram_values = [v for v in vram_values if 1 <= v <= 48]
                if vram_values:
                    max_vram = max(vram_values)
                    logger.debug(f"Nájdená VRAM: {max_vram} GB v texte: {text[:100]}")
                    return max_vram
        
        return 0
    
    def is_known_8gb_plus_gpu(self, text: str) -> bool:
        """
        Kontroluje či text obsahuje známu GPU s 8GB+ VRAM
        
        Args:
            text: Text na kontrolu
            
        Returns:
            bool: True ak obsahuje známu GPU s 8GB+
        """
        if not text:
            return False
        
        for pattern in self.known_gpu_patterns:
            if pattern.search(text):
                logger.debug(f"Nájdená známá 8GB+ GPU: {pattern.pattern}")
                return True
        
        return False
    
    def has_sufficient_vram(self, text: str) -> bool:
        """
        Skontroluje či text popisuje GPU s dostatočnou VRAM
        
        Args:
            text: Text na kontrolu (title + description)
            
        Returns:
            bool: True ak má dostatočnú VRAM
        """
        if not text:
            return False
        
        # Najprv skúsime extrahovať VRAM
        vram_gb = self.extract_vram_gb(text)
        
        # Ak je VRAM explicitne uvedená, použijeme ju
        if vram_gb > 0:
            if vram_gb >= self.min_vram_gb:
                logger.debug(f"✓ VRAM {vram_gb}GB >= {self.min_vram_gb}GB")
                return True
            else:
                logger.debug(f"✗ VRAM {vram_gb}GB < {self.min_vram_gb}GB")
                return False
        
        # Ak VRAM NIE JE uvedená, skontrolujeme známe modely
        if self.is_known_8gb_plus_gpu(text):
            logger.debug(f"✓ Známy 8GB+ model (VRAM neuvedená)")
            return True
        
        logger.debug(f"✗ VRAM neuvedená a neznámy model")
        return False
    
    def filter_ads(self, ads: list) -> list:
        """
        Filtruje inzeráty - necháva len tie s dostatočnou VRAM
        
        Args:
            ads: Zoznam inzerátov
            
        Returns:
            list: Filtrovaný zoznam inzerátov
        """
        filtered_ads = []
        
        for ad in ads:
            # Spojíme title a description pre vyhľadávanie
            search_text = f"{ad.get('title', '')} {ad.get('description', '')}"
            
            if self.has_sufficient_vram(search_text):
                filtered_ads.append(ad)
                logger.info(f"✓ Prešiel filtrom: {ad.get('title', 'N/A')[:50]}")
            else:
                logger.debug(f"✗ Neprešiel filtrom: {ad.get('title', 'N/A')[:50]}")
        
        logger.info(f"Filtrované: {len(filtered_ads)}/{len(ads)} inzerátov prešlo VRAM filtrom (>= {self.min_vram_gb}GB)")
        return filtered_ads
