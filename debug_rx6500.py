from scraper import AdScraper
from gpu_filter import GPUFilter

s = AdScraper('https://pc.bazos.cz/graficka/?hledat=&rubriky=pc&hlokalita=60200&humkreis=25&cenaod=&cenado=5000')
ads = s.fetch_ads(max_pages=1)
rx6500 = [a for a in ads if '6500' in a['title']]

if rx6500:
    ad = rx6500[0]
    print(f"Title: {ad['title']}")
    print(f"Desc: {ad['description'][:300]}")
    
    full_text = f"{ad['title']} {ad['description']}"
    f = GPUFilter()
    vram = f.extract_vram_gb(full_text)
    has_8gb = f.has_sufficient_vram(full_text)
    is_known = f.is_known_8gb_plus_gpu(full_text)
    
    print(f"\nVRAM detected: {vram} GB")
    print(f"Is known 8GB+ model: {is_known}")
    print(f"Has 8GB+: {has_8gb}")
