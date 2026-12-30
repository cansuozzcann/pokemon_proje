import json
from pathlib import Path
import pandas as pd

KOK = Path(__file__).resolve().parent
CSV_YOLU = KOK / "pokemon.csv"
HTML_YOLU = KOK / "index.html"

df = pd.read_csv(CSV_YOLU)
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

tur_kol = "type_1" if "type_1" in df.columns else ("type1" if "type1" in df.columns else None)
isim_kol = "name" if "name" in df.columns else df.columns[0]
stat_kollar = [c for c in ["hp", "attack", "defense", "sp._atk", "sp_atk", "sp._def", "sp_def", "speed", "total"] if c in df.columns]

kayitlar = []
for _, r in df.iterrows():
    kayitlar.append({
        "name": str(r[isim_kol]),
        "type": str(r[tur_kol]) if tur_kol else "Bilinmiyor",
        "stats": {k: (0 if pd.isna(r[k]) else float(r[k])) for k in stat_kollar},
    })

veri_json = json.dumps({"stats": stat_kollar, "rows": kayitlar}, ensure_ascii=False)

panel_html = f"""
<section id="tur-filtre" style="max-width:1160px;margin:0 auto 28px;padding:0 20px;">
  <div style="background:#fff;border:1px solid #D8DCE8;border-top:6px solid #9CE5CB;border-radius:16px;padding:18px;">
    <div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;margin-bottom:14px;">
      <div>
        <h2 style="margin:0;font-size:1.15rem;">Tür Bazlı Stat ve Attack İnceleme</h2>
        <p style="margin:4px 0 0;font-size:0.9rem;opacity:0.8;">Water, Ground gibi bir tür seç; ortalama statlar ve en yüksek Attack değerleri güncellensin.</p>
      </div>
      <select id="tur-sec" style="padding:10px 14px;border-radius:10px;border:1px solid #CBD5E1;background:#FCFBFD;font-size:0.95rem;">
        <option value="__ALL__">Tüm Türler</option>
      </select>
    </div>
    <div id="tur-ozet" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:16px;"></div>
    <canvas id="tur-grafik" height="110"></canvas>
    <div id="tur-liste" style="margin-top:14px;font-size:0.9rem;"></div>
  </div>
</section>
<script>
(() => {{
  const DATA = {veri_json};
  const sel = document.getElementById("tur-sec");
  const ozet = document.getElementById("tur-ozet");
  const liste = document.getElementById("tur-liste");
  const canvas = document.getElementById("tur-grafik");
  const ctx = canvas.getContext("2d");

  const turler = [...new Set(DATA.rows.map(r => r.type))].sort();
  for (const t of turler) {{
    const opt = document.createElement("option");
    opt.value = t;
    opt.textContent = t;
    sel.appendChild(opt);
  }}

  const renkler = ["#A8D8EA","#9CE5CB","#FFC6A8","#FFB3C6","#B8B5FF","#FFE599","#C7CEEA","#A8D8EA","#9CE5CB"];

  function ciz() {{
    const secilen = sel.value;
    const rows = secilen === "__ALL__" ? DATA.rows : DATA.rows.filter(r => r.type === secilen);
    const cols = DATA.stats.filter(k => k !== "total");

    const ort = cols.map(k => rows.reduce((a, b) => a + (b.stats[k] || 0), 0) / Math.max(rows.length, 1));
    const atkOrt = rows.reduce((a, b) => a + (b.stats.attack || 0), 0) / Math.max(rows.length, 1);
    const atkMax = rows.reduce((m, b) => Math.max(m, b.stats.attack || 0), 0);

    ozet.innerHTML = [
      ["Seçili Tür", secilen === "__ALL__" ? "Tümü" : secilen],
      ["Pokémon Sayısı", rows.length],
      ["Ort. Attack", atkOrt.toFixed(1)],
      ["En Yüksek Attack", atkMax.toFixed(0)],
    ].map(([k, v]) => `<div style="background:#FCFBFD;border:1px solid #E2E8F0;border-radius:12px;padding:10px 12px;"><span style="font-size:0.78rem;opacity:0.75;">${{k}}</span><strong style="display:block;font-size:1.15rem;margin-top:3px;">${{v}}</strong></div>`).join("");

    const dpr = window.devicePixelRatio || 1;
    const w = canvas.clientWidth || 900;
    const h = 240;
    canvas.width = w * dpr;
    canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);

    const maxVal = Math.max(...ort, 100);
    const padL = 44, padB = 34, padT = 22, padR = 16;
    const gap = (w - padL - padR) / cols.length;

    cols.forEach((col, i) => {{
      const val = ort[i];
      const barH = ((h - padT - padB) * val) / maxVal;
      const x = padL + i * gap + gap * 0.16;
      const bw = gap * 0.68;
      const y = h - padB - barH;

      ctx.fillStyle = renkler[i % renkler.length];
      ctx.fillRect(x, y, bw, barH);
      ctx.strokeStyle = "#5C677D";
      ctx.lineWidth = 1;
      ctx.strokeRect(x, y, bw, barH);

      ctx.fillStyle = "#2B2D42";
      ctx.font = "11px system-ui";
      ctx.textAlign = "center";
      ctx.fillText(val.toFixed(0), x + bw / 2, y - 5);
      ctx.fillText(col.replace("_", " "), x + bw / 2, h - 12);
    }});

    const top8 = [...rows].sort((a, b) => (b.stats.attack || 0) - (a.stats.attack || 0)).slice(0, 8);
    liste.innerHTML = "<strong>En yüksek Attack:</strong> " + top8.map(r => `${{r.name}} (${{r.stats.attack || 0}})`).join(" · ");
  }}

  sel.addEventListener("change", ciz);
  ciz();
}})();
</script>
"""

html = HTML_YOLU.read_text(encoding="utf-8")
if 'id="tur-filtre"' not in html:
    if "<main" in html:
        html = html.replace("<main", panel_html + "\n<main", 1)
    else:
        html = html.replace("</body>", panel_html + "\n</body>", 1)
    HTML_YOLU.write_text(html, encoding="utf-8")
    print("Eklendi:", HTML_YOLU)
else:
    print("Zaten ekli.")
