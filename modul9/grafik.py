
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Visualisasi Penjualan",
    layout="wide"
)

st.title("Visualisasi Data Penjualan")
st.caption("Grafik omzet berdasarkan kategori, wilayah, produk, dan waktu.")

@st.cache_data
def muat_data():
    df = pd.read_csv(
        "data/penjualan.csv",
        parse_dates=["tanggal"]
    )
    df["total"] = df["jumlah"] * df["harga_satuan"]
    df["bulan"] = df["tanggal"].dt.to_period("M").astype(str)
    return df


df = muat_data()

# Grafik batang
st.subheader("Grafik Omzet")

pilihan_grafik = st.selectbox(
    "Tampilkan omzet berdasarkan:",
    ["Kategori", "Wilayah", "Produk"]
)

kolom = {
    "Kategori": "kategori",
    "Wilayah": "wilayah",
    "Produk": "produk"
}

rekap = (
    df.groupby(kolom[pilihan_grafik])["total"]
    .sum()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(10, 5))

rekap.plot(
    kind="bar",
    ax=ax
)

ax.set_title(f"Omzet Berdasarkan {pilihan_grafik}")
ax.set_xlabel(pilihan_grafik)
ax.set_ylabel("Total Omzet (Rp)")
ax.tick_params(axis="x", rotation=45)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Grafik garis
st.divider()
st.subheader("Grafik Tren Penjualan Bulanan")

mode_grafik = st.radio(
    "Tampilkan tren berdasarkan:",
    ["Total Penjualan", "Kategori"],
    horizontal=True
)

if mode_grafik == "Total Penjualan":
    tren = (
        df.groupby("bulan")["total"]
        .sum()
        .sort_index()
    )

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(tren.index, tren.values, marker="o")
    ax.set_title("Tren Omzet Penjualan Bulanan")
    ax.set_xlabel("Bulan")
    ax.set_ylabel("Total Omzet (Rp)")
    ax.tick_params(axis="x", rotation=45)

else:
    tren = (
        df.groupby(["bulan", "kategori"])["total"]
        .sum()
        .unstack(fill_value=0)
        .sort_index()
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    for kategori in tren.columns:
        ax.plot(
            tren.index,
            tren[kategori],
            marker="o",
            label=kategori
        )

    ax.set_title("Tren Omzet Bulanan Berdasarkan Kategori")
    ax.set_xlabel("Bulan")
    ax.set_ylabel("Total Omzet (Rp)")
    ax.legend(title="Kategori")
    ax.tick_params(axis="x", rotation=45)

ax.grid(True, alpha=0.3)
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)
