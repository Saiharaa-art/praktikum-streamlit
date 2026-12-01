
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pengolahan Data", layout="wide")
st.title("Pengolahan dan Analisis Data Penjualan")

@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df

df = muat_data()

st.subheader("Data Penjualan")
st.dataframe(df, hide_index=True)

# Filter data
st.subheader("Filter Data")

kol1, kol2 = st.columns(2)

with kol1:
    kategori = st.selectbox(
        "Pilih Kategori",
        ["Semua"] + sorted(df["kategori"].unique().tolist())
    )

with kol2:
    min_total = st.number_input(
        "Total Minimum Penjualan (Rp)",
        min_value=0,
        value=0,
        step=50000
    )

hasil = df.copy()

if kategori != "Semua":
    hasil = hasil[hasil["kategori"] == kategori]

hasil = hasil[hasil["total"] >= min_total]

st.write(f"Jumlah data setelah filter: **{len(hasil)} baris**")
st.dataframe(hasil, hide_index=True)

# Pengurutan
st.subheader("Pengurutan Data")

hasil_urut = hasil.sort_values(
    by="total",
    ascending=False
)

st.dataframe(hasil_urut, hide_index=True)

# Agregasi kategori
st.subheader("Agregasi Omzet Berdasarkan Kategori")

agregasi_kategori = (
    df.groupby("kategori")
    .agg(
        total_unit=("jumlah", "sum"),
        total_omzet=("total", "sum")
    )
    .reset_index()
    .sort_values("total_omzet", ascending=False)
)

st.dataframe(agregasi_kategori, hide_index=True)

# Agregasi wilayah
st.subheader("Agregasi Omzet Berdasarkan Wilayah")

agregasi_wilayah = (
    df.groupby("wilayah")
    .agg(
        total_unit=("jumlah", "sum"),
        total_omzet=("total", "sum")
    )
    .reset_index()
    .sort_values("total_omzet", ascending=False)
)

st.dataframe(agregasi_wilayah, hide_index=True)
