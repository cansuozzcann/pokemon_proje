import matplotlib.pyplot as plt

PALET = {
    "lavanta": "#B8B5FF",
    "nane": "#9CE5CB",
    "seftali": "#FFC6A8",
    "pembe": "#FFB3C6",
    "mavi": "#A8D8EA",
    "sari": "#FFE599",
    "ada": "#C7CEEA",
    "cerceve": "#5C677D",
    "metin": "#2B2D42",
}

PASTAL_SIRASI = [
    PALET["mavi"],
    PALET["nane"],
    PALET["seftali"],
    PALET["pembe"],
    PALET["lavanta"],
    PALET["sari"],
    PALET["ada"],
]


def _kol(df, *adaylar):
    for a in adaylar:
        if a in df.columns:
            return a
    return None


def _stil_ax(ax, yatay=False):
    ax.set_facecolor("#FCFBFD")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(PALET["cerceve"])
    ax.spines["bottom"].set_color(PALET["cerceve"])
    ax.tick_params(colors=PALET["metin"])
    if yatay:
        ax.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1")
    else:
        ax.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1")
    ax.set_axisbelow(True)


def sayi_tr(n):
    return f"{int(n):,}".replace(",", ".")


def grafik_nesil(df):
    kol = _kol(df, "generation")
    sayim = df.groupby(kol).size()
    renkler = [PASTAL_SIRASI[i % len(PASTAL_SIRASI)] for i in range(len(sayim))]

    fig, ax = plt.subplots(figsize=(9, 4), facecolor="white")
    bars = ax.bar(
        sayim.index.astype(str),
        sayim.values,
        color=renkler,
        edgecolor=PALET["cerceve"],
        linewidth=0.8,
    )
    for bar, y in zip(bars, sayim.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            y,
            str(y),
            ha="center",
            va="bottom",
            fontsize=8.5,
            color=PALET["metin"],
        )
    ax.set_title("1. Nesillere Göre Pokémon Sayısı", color=PALET["metin"], fontweight="bold")
    ax.set_xlabel("Nesil", color=PALET["metin"])
    ax.set_ylabel("Pokémon sayısı", color=PALET["metin"])
    _stil_ax(ax)
    fig.tight_layout()
    return fig


def grafik_toplam_dagilim(df):
    kol = _kol(df, "total")
    fig, ax = plt.subplots(figsize=(7, 4), facecolor="white")
    ax.hist(
        df[kol].dropna(),
        bins=20,
        color=PALET["lavanta"],
        edgecolor=PALET["cerceve"],
        linewidth=0.8,
    )
    ax.set_title("2. Toplam Puan Dağılımı", color=PALET["metin"], fontweight="bold")
    ax.set_xlabel("Toplam puan", color=PALET["metin"])
    ax.set_ylabel("Pokémon sayısı", color=PALET["metin"])
    _stil_ax(ax)
    fig.tight_layout()
    return fig


def grafik_saldiri_hp(df):
    x_kol, y_kol = _kol(df, "hp"), _kol(df, "attack")
    fig, ax = plt.subplots(figsize=(7, 4), facecolor="white")
    ax.scatter(
        df[x_kol],
        df[y_kol],
        s=22,
        alpha=0.75,
        color=PALET["pembe"],
        edgecolors=PALET["cerceve"],
        linewidths=0.4,
    )
    ax.set_title("3. HP ve Attack İlişkisi", color=PALET["metin"], fontweight="bold")
    ax.set_xlabel("HP", color=PALET["metin"])
    ax.set_ylabel("Attack", color=PALET["metin"])
    _stil_ax(ax)
    ax.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1")
    fig.tight_layout()
    return fig


def grafik_turler(df, n=10):
    kol = _kol(df, "type_1", "type1")
    en_cok = df[kol].value_counts().head(n).sort_values()
    renkler = [PASTAL_SIRASI[i % len(PASTAL_SIRASI)] for i in range(len(en_cok))]

    fig, ax = plt.subplots(figsize=(7, 4), facecolor="white")
    ax.barh(
        en_cok.index.astype(str),
        en_cok.values,
        color=renkler,
        edgecolor=PALET["cerceve"],
        linewidth=0.8,
    )
    ax.set_title(f"4. En Çok Görülen {n} Tür", color=PALET["metin"], fontweight="bold")
    ax.set_xlabel("Pokémon sayısı", color=PALET["metin"])
    _stil_ax(ax, yatay=True)
    fig.tight_layout()
    return fig


def grafik_guc_sinifi(df):
    siniflar = ["< 350", "350-499", "500-599", "600+"]
    sayim = df["guc_sinifi"].value_counts().reindex(siniflar, fill_value=0)
    renkler = [PALET["mavi"], PALET["nane"], PALET["lavanta"], PALET["seftali"]]

    fig, ax = plt.subplots(figsize=(7, 4), facecolor="white")
    bars = ax.bar(
        sayim.index.astype(str),
        sayim.values,
        color=renkler,
        edgecolor=PALET["cerceve"],
        linewidth=0.8,
    )
    for bar, y in zip(bars, sayim.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            y,
            str(y),
            ha="center",
            va="bottom",
            fontsize=8.5,
            color=PALET["metin"],
        )
    ax.set_title("5. Güç Sınıflarına Göre Dağılım", color=PALET["metin"], fontweight="bold")
    ax.set_xlabel("Güç sınıfı", color=PALET["metin"])
    ax.set_ylabel("Pokémon sayısı", color=PALET["metin"])
    _stil_ax(ax)
    fig.tight_layout()
    return fig


def grafik_nesil_ortalama(df):
    g_kol, t_kol = _kol(df, "generation"), _kol(df, "total")
    ort = df.groupby(g_kol)[t_kol].mean()

    fig, ax = plt.subplots(figsize=(8, 4), facecolor="white")
    ax.plot(
        ort.index.astype(str),
        ort.values,
        marker="o",
        markersize=7,
        color=PALET["lavanta"],
        markerfacecolor=PALET["pembe"],
        markeredgecolor=PALET["cerceve"],
        linewidth=2.4,
    )
    ax.set_title("6. Nesillere Göre Ortalama Toplam Puan", color=PALET["metin"], fontweight="bold")
    ax.set_xlabel("Nesil", color=PALET["metin"])
    ax.set_ylabel("Ortalama toplam", color=PALET["metin"])
    _stil_ax(ax)
    ax.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1")
    fig.tight_layout()
    return fig


def grafik_tur_ortalama_guc(df, n=10):
    t_kol, p_kol = _kol(df, "type_1", "type1"), _kol(df, "total")
    ort = df.groupby(t_kol)[p_kol].mean().nlargest(n).sort_values()
    renkler = [PASTAL_SIRASI[(i + 2) % len(PASTAL_SIRASI)] for i in range(len(ort))]

    fig, ax = plt.subplots(figsize=(7, 4), facecolor="white")
    ax.barh(
        ort.index.astype(str),
        ort.values,
        color=renkler,
        edgecolor=PALET["cerceve"],
        linewidth=0.8,
    )
    ax.set_title(f"7. En Yüksek Ortalama Güce Sahip {n} Tür", color=PALET["metin"], fontweight="bold")
    ax.set_xlabel("Ortalama toplam puan", color=PALET["metin"])
    _stil_ax(ax, yatay=True)
    fig.tight_layout()
    return fig


def grafik_savunma_hiz(df):
    x_kol, y_kol = _kol(df, "defense"), _kol(df, "speed")
    fig, ax = plt.subplots(figsize=(7, 4), facecolor="white")
    ax.scatter(
        df[x_kol],
        df[y_kol],
        s=22,
        alpha=0.8,
        color=PALET["sari"],
        edgecolors=PALET["cerceve"],
        linewidths=0.45,
    )
    ax.set_title("8. Defense ve Speed İlişkisi", color=PALET["metin"], fontweight="bold")
    ax.set_xlabel("Defense", color=PALET["metin"])
    ax.set_ylabel("Speed", color=PALET["metin"])
    _stil_ax(ax)
    ax.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1")
    fig.tight_layout()
    return fig


def grafik_efsanevi_oran(df):
    kol = _kol(df, "legendary")
    sayim = df[kol].astype(str).value_counts()
    renkler = [PALET["nane"], PALET["pembe"]][: len(sayim)]

    fig, ax = plt.subplots(figsize=(6, 4), facecolor="white")
    bars = ax.bar(
        sayim.index,
        sayim.values,
        color=renkler,
        edgecolor=PALET["cerceve"],
        linewidth=0.8,
    )
    for bar, y in zip(bars, sayim.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            y,
            str(y),
            ha="center",
            va="bottom",
            fontsize=9,
            color=PALET["metin"],
        )
    ax.set_title("9. Efsanevi vs Normal Pokémon", color=PALET["metin"], fontweight="bold")
    ax.set_xlabel("Legendary", color=PALET["metin"])
    ax.set_ylabel("Pokémon sayısı", color=PALET["metin"])
    _stil_ax(ax)
    fig.tight_layout()
    return fig


def grafik_istatistik_kutu(df):
    secilen = []
    for k in ["hp", "attack", "defense"]:
        if k in df.columns:
            secilen.append(k)
    for pair in [("sp._atk", "sp_atk"), ("sp._def", "sp_def")]:
        kol = _kol(df, *pair)
        if kol:
            secilen.append(kol)
    if "speed" in df.columns:
        secilen.append("speed")

    fig, ax = plt.subplots(figsize=(9, 4), facecolor="white")
    bp = ax.boxplot(
        [df[c].dropna() for c in secilen],
        tick_labels=secilen,
        patch_artist=True,
        medianprops={"color": PALET["metin"], "linewidth": 1.6},
        whiskerprops={"color": PALET["cerceve"]},
        capprops={"color": PALET["cerceve"]},
    )
    for i, patch in enumerate(bp["boxes"]):
        patch.set_facecolor(PASTAL_SIRASI[i % len(PASTAL_SIRASI)])
        patch.set_edgecolor(PALET["cerceve"])
        patch.set_linewidth(0.8)

    ax.set_title("10. Temel Statların Dağılımı (Boxplot)", color=PALET["metin"], fontweight="bold")
    ax.set_ylabel("Puan", color=PALET["metin"])
    _stil_ax(ax)
    fig.tight_layout()
    return fig
