
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Dashboard Penjualan",
    layout="wide"
)

st.title("Dashboard Analisis Penjualan")
st.caption("Ringkasan dan eksplorasi data penjualan.")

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

# Sidebar
st.sidebar.header("Filter dan Pencarian")

daftar_kategori = sorted(df["kategori"].unique())
daftar_wilayah = sorted(df["wilayah"].unique())

kategori = st.sidebar.multiselect(
    "Pilih Kategori",
    daftar_kategori,
    default=daftar_kategori
)

wilayah = st.sidebar.multiselect(
    "Pilih Wilayah",
    daftar_wilayah,
    default=daftar_wilayah
)

kata_kunci = st.sidebar.text_input(
    "Cari Nama Produk",
    placeholder="Contoh: buku"
)

# Filter data
hasil = df[
    (df["kategori"].isin(kategori)) &
    (df["wilayah"].isin(wilayah))
].copy()

if kata_kunci:
    hasil = hasil[
        hasil["produk"].astype(str).str.contains(
            kata_kunci,
            case=False,
            na=False,
            regex=False
        )
    ]

# KPI
st.subheader("Ringkasan Penjualan")

if hasil.empty:
    st.warning("Tidak ada data yang sesuai dengan filter.")
    st.stop()

kolom1, kolom2, kolom3, kolom4 = st.columns(4)

with kolom1:
    st.metric("Total Omzet", f"Rp{hasil['total'].sum():,.0f}")

with kolom2:
    st.metric("Jumlah Transaksi", f"{len(hasil):,}")

with kolom3:
    st.metric("Total Unit", f"{hasil['jumlah'].sum():,}")

with kolom4:
    st.metric(
        "Rata-rata Transaksi",
        f"Rp{hasil['total'].mean():,.0f}"
    )

st.divider()

# Grafik omzet per kategori
st.subheader("Omzet Berdasarkan Kategori")

omzet_kategori = (
    hasil.groupby("kategori")["total"]
    .sum()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(9, 4))
omzet_kategori.plot(kind="bar", ax=ax)

ax.set_xlabel("Kategori")
ax.set_ylabel("Omzet (Rp)")
ax.tick_params(axis="x", rotation=0)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Grafik omzet per wilayah
st.subheader("Omzet Berdasarkan Wilayah")

omzet_wilayah = (
    hasil.groupby("wilayah")["total"]
    .sum()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(9, 4))
omzet_wilayah.plot(kind="bar", ax=ax)

ax.set_xlabel("Wilayah")
ax.set_ylabel("Omzet (Rp)")
ax.tick_params(axis="x", rotation=0)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Tren bulanan
st.subheader("Tren Omzet Bulanan")

tren = (
    hasil.groupby("bulan")["total"]
    .sum()
    .sort_index()
)

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(tren.index, tren.values, marker="o")

ax.set_xlabel("Bulan")
ax.set_ylabel("Omzet (Rp)")
ax.tick_params(axis="x", rotation=45)
ax.grid(True, alpha=0.3)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Tabel data
st.divider()
st.subheader("Data Transaksi")

st.success(f"Menampilkan {len(hasil)} transaksi.")

st.dataframe(
    hasil,
    use_container_width=True,
    hide_index=True
)

# Download CSV
csv = hasil.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Data CSV",
    data=csv,
    file_name="data_penjualan_filtered.csv",
    mime="text/csv"
)
