import pandas as pd


def veri_oku(csv_yolu):
    return pd.read_csv(csv_yolu)


def temizle(ham):
    df = ham.copy()
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    isim_kolon = "name" if "name" in df.columns else df.columns[0]
    tur_kolon = "type_1" if "type_1" in df.columns else ("type1" if "type1" in df.columns else None)
    toplam_kolon = "total" if "total" in df.columns else None

    gerekli = [c for c in [isim_kolon, tur_kolon, toplam_kolon] if c is not None]
    df = df.dropna(subset=gerekli).copy()

    if toplam_kolon is not None:
        df["guc_sinifi"] = pd.cut(
            df[toplam_kolon],
            bins=[0, 350, 500, 600, 2000],
            labels=["< 350", "350-499", "500-599", "600+"],
            right=False,
        )
    return df.reset_index(drop=True)
