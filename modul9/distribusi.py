
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Distribusi Penjualan",
    layout="wide"
)

st.title("Analisis Distribusi Penjualan")
st.caption("Melihat persebaran transaksi dan nilai penjualan.")

@st.cache_data
def muat_data():
    df = pd.read_csv(
        "data/penjualan.csv",
        parse_dates=["tanggal"]
    )
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data()

# Filter kategori
st.sidebar.header("Filter Data")

daftar_kategori = sorted(df["kategori"].unique())

kategori_dipilih = st.sidebar.multiselect(
    "Pilih Kategori",
    daftar_kategori,
    default=daftar_kategori
)

data_filter = df[df["kategori"].isin(kategori_dipilih)]

st.subheader("Ringkasan Data")

kolom1, kolom2, kolom3 = st.columns(3)

with kolom1:
    st.metric(
        "Jumlah Data",
        f"{len(data_filter)} dari {len(df)}"
    )

with kolom2:
    rata_rata = data_filter["total"].mean() if not data_filter.empty else 0
    st.metric("Rata-rata Transaksi", f"Rp{rata_rata:,.0f}")

with kolom3:
    median = data_filter["total"].median() if not data_filter.empty else 0
    st.metric("Median Transaksi", f"Rp{median:,.0f}")

if data_filter.empty:
    st.warning("Tidak ada data untuk kategori yang dipilih.")
    st.stop()

# Statistik deskriptif
st.subheader("Statistik Deskriptif")

statistik = data_filter["total"].describe().to_frame(
    name="Nilai Transaksi"
)

st.dataframe(statistik, use_container_width=True)

# Histogram distribusi
st.subheader("Distribusi Nilai Transaksi")

fig, ax = plt.subplots(figsize=(10, 5))

ax.hist(
    data_filter["total"],
    bins=15,
    edgecolor="black"
)

ax.set_title("Distribusi Total Penjualan")
ax.set_xlabel("Total Penjualan (Rp)")
ax.set_ylabel("Frekuensi")
ax.grid(axis="y", alpha=0.3)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Perbandingan rata-rata dan median
st.subheader("Perbandingan Rata-rata dan Median")

rata_rata = data_filter["total"].mean()
median = data_filter["total"].median()

fig, ax = plt.subplots(figsize=(7, 4))

ax.bar(
    ["Rata-rata", "Median"],
    [rata_rata, median]
)

ax.set_ylabel("Nilai (Rp)")
ax.set_title("Rata-rata vs Median")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)
