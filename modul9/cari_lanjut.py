
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Pencarian Lanjutan",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Pencarian Data Penjualan Lanjutan")
st.caption("Cari produk menggunakan beberapa kata kunci dan filter harga.")

# Membaca data
@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv")
    return df

df = muat_data()

# Memastikan kolom harga tersedia
if "harga_satuan" not in df.columns:
    st.error("Kolom harga_satuan tidak ditemukan pada data.")
    st.stop()

# Kolom pencarian
st.subheader("Pencarian Produk")

kata_kunci = st.text_input(
    "Masukkan kata kunci (pisahkan dengan koma)",
    placeholder="Contoh: buku, tas, sepatu"
)

# Filter rentang harga
harga_min = int(df["harga_satuan"].min())
harga_max = int(df["harga_satuan"].max())

if harga_min == harga_max:
    rentang_harga = (harga_min, harga_max)
    st.info(f"Harga seluruh data: Rp{harga_min:,.0f}")
else:
    rentang_harga = st.slider(
        "Pilih Rentang Harga",
        min_value=harga_min,
        max_value=harga_max,
        value=(harga_min, harga_max),
        step=1000,
        format="Rp%d"
    )

# Memproses kata kunci
data = df.copy()

if kata_kunci.strip():
    daftar_kata = [
        kata.strip()
        for kata in kata_kunci.split(",")
        if kata.strip()
    ]

    kolom_teks = data.select_dtypes(include="object").columns

    cocok = pd.Series(False, index=data.index)

    for kata in daftar_kata:
        for kolom in kolom_teks:
            cocok |= data[kolom].astype(str).str.contains(
                kata,
                case=False,
                na=False,
                regex=False
            )

    data = data[cocok]

# Memfilter harga
data = data[
    data["harga_satuan"].between(
        rentang_harga[0],
        rentang_harga[1]
    )
]

# Menampilkan jumlah hasil
st.subheader("Hasil Pencarian")
st.metric("Jumlah Data Ditemukan", f"{len(data)} baris")

if data.empty:
    st.warning("Tidak ada data yang sesuai dengan pencarian.")
else:
    st.dataframe(data, width="stretch", hide_index=True)

    # Mengunduh hasil pencarian
    file_csv = data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Unduh Hasil Pencarian (CSV)",
        data=file_csv,
        file_name="hasil_pencarian.csv",
        mime="text/csv"
    )
