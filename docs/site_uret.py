import json
from pathlib import Path
import pandas as pd

KOK = Path(__file__).resolve().parent
CSV_YOLU = KOK / "pokemon.csv"
CIKT_YOLU = KOK / "index.html"

df = pd.read_csv(CSV_YOLU)
isim_kol = "name" if "name" in df.columns else df.columns[0]
toplam_kol = "total" if "total" in df.columns else None
tur_kol = "type_1" if "type_1" in df.columns else ("type1" if "type1" in df.columns else None)

toplam_kayit = len(df)
ort_guc = round(df[toplam_kol].mean(), 1) if toplam_kol else 0
en_guclu_satir = df.loc[df[toplam_kol].idxmax()] if toplam_kol else None
en_guclu_ad = str(en_guclu_satir[isim_kol]) if en_guclu_satir is not None else "-"
en_guclu_puan = int(en_guclu_satir[toplam_kol]) if en_guclu_satir is not None else 0
tur_sayisi = df[tur_kol].nunique() if tur_kol else 0

grafikler = [
    ("01_nesil.png", "Nesillere Göre Pokémon Sayısı"),
    ("02_toplam_dagilim.png", "Toplam Puan Dağılımı"),
    ("03_hp_attack.png", "HP ve Attack İlişkisi"),
    ("04_turler.png", "En Çok Görülen 10 Tür"),
    ("05_guc_sinifi.png", "Güç Sınıflarına Göre Dağılım"),
    ("06_nesil_ortalama.png", "Nesillere Göre Ortalama Toplam Puan"),
    ("07_tur_ortalama_guc.png", "En Yüksek Ortalama Güce Sahip 10 Tür"),
    ("08_defense_speed.png", "Defense ve Speed İlişkisi"),
    ("09_efsanevi_oran.png", "Efsanevi vs Normal Pokémon"),
    ("10_istatistik_kutu.png", "Temel Statların Dağılımı"),
]

kartlar_html = "\n".join(
    f'<article class="kart"><h2>{baslik}</h2><img src="grafikler/{dosya}" alt="{baslik}" loading="lazy"></article>'
    for dosya, baslik in grafikler
)

html = f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pokémon Veri Analizi</title>
<style>
:root {{
  --bg: #FCFBFD;
  --kart: #FFFFFF;
  --metin: #2B2D42;
  --cerceve: #D8DCE8;
  --lavanta: #B8B5FF;
  --nane: #9CE5CB;
  --seftali: #FFC6A8;
  --pembe: #FFB3C6;
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  font-family: system-ui, -apple-system, sans-serif;
  background: var(--bg);
  color: var(--metin);
}}
header {{
  max-width: 1160px;
  margin: 0 auto;
  padding: 32px 20px 16px;
}}
h1 {{ margin: 0 0 8px; font-size: 2rem; }}
.metrikler {{
  max-width: 1160px;
  margin: 0 auto 24px;
  padding: 0 20px;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 14px;
}}
.metrik {{
  background: var(--kart);
  border: 1px solid var(--cerceve);
  border-top: 6px solid var(--lavanta);
  border-radius: 14px;
  padding: 16px;
}}
.metrik:nth-child(2) {{ border-top-color: var(--nane); }}
.metrik:nth-child(3) {{ border-top-color: var(--seftali); }}
.metrik:nth-child(4) {{ border-top-color: var(--pembe); }}
.metrik span {{ font-size: 0.85rem; opacity: 0.8; }}
.metrik strong {{ display: block; font-size: 1.5rem; margin-top: 6px; }}
.izgara {{
  max-width: 1160px;
  margin: 0 auto 48px;
  padding: 0 20px;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
  gap: 18px;
}}
.kart {{
  background: var(--kart);
  border: 1px solid var(--cerceve);
  border-radius: 16px;
  padding: 14px;
}}
.kart h2 {{ margin: 0 0 10px; font-size: 1rem; }}
.kart img {{ width: 100%; height: auto; border-radius: 10px; display: block; }}
</style>
</head>
<body>
<header>
  <h1>Pokémon Veri Analizi Raporu</h1>
  <p>Temizlenmiş CSV ve Matplotlib grafiklerinden üretilen statik rapor.</p>
</header>
<section class="metrikler">
  <div class="metrik"><span>Toplam Kayıt</span><strong>{toplam_kayit}</strong></div>
  <div class="metrik"><span>Ortalama Toplam Puan</span><strong>{ort_guc}</strong></div>
  <div class="metrik"><span>En Güçlü Pokémon</span><strong>{en_guclu_ad} ({en_guclu_puan})</strong></div>
  <div class="metrik"><span>Ana Tür Sayısı</span><strong>{tur_sayisi}</strong></div>
</section>
<main class="izgara">
{kartlar_html}
</main>
</body>
</html>
"""

CIKT_YOLU.write_text(html, encoding="utf-8")
print("Olusturuldu:", CIKT_YOLU)
