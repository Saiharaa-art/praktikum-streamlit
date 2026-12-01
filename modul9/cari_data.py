
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pencarian Data", layout="wide")
st.title("Pencarian Data Penjualan")

@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df

df = muat_data()

st.subheader("Cari Data Transaksi")

kata_kunci = st.text_input("Masukkan kata kunci")

kolom_pencarian = st.radio(
    "Cari berdasarkan",
    ["Semua Kolom Teks", "Kolom Produk"],
    horizontal=True
)

cocok_persis = st.checkbox("Cocok persis")

hasil = df.copy()

if kata_kunci:
    if kolom_pencarian == "Kolom Produk":
        kolom = ["produk"]
    else:
        kolom = ["id_transaksi", "produk", "kategori", "wilayah"]

    mask = pd.Series(False, index=df.index)

    for nama_kolom in kolom:
        if cocok_persis:
            kondisi = (
                df[nama_kolom].astype(str).str.lower()
                == kata_kunci.lower()
            )
        else:
            kondisi = df[nama_kolom].astype(str).str.contains(
                kata_kunci,
                case=False,
                na=False,
                regex=False
            )

        mask = mask | kondisi

    hasil = df[mask]

if kata_kunci and hasil.empty:
    st.warning("Data tidak ditemukan. Coba gunakan kata kunci lain.")
else:
    st.success(f"Jumlah data ditemukan: {len(hasil)} transaksi")

st.dataframe(hasil, hide_index=True)
