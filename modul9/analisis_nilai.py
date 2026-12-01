
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Analisis Nilai Mahasiswa",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Analisis Nilai Mahasiswa")
st.caption("Aplikasi untuk melihat hasil nilai mahasiswa berdasarkan program studi.")

# Membaca data mahasiswa
@st.cache_data
def muat_data():
    df = pd.read_csv("data/nilai.csv")
    df["nilai_akhir"] = (df["nilai_uts"] * 0.4) + (df["nilai_uas"] * 0.6)
    return df

df = muat_data()

# Filter program studi
st.sidebar.header("Filter Data")

daftar_prodi = sorted(df["prodi"].unique())

prodi_pilihan = st.sidebar.multiselect(
    "Pilih Program Studi",
    daftar_prodi,
    default=daftar_prodi
)

# Memfilter data
if prodi_pilihan:
    data = df[df["prodi"].isin(prodi_pilihan)]
else:
    data = df.iloc[0:0]

if data.empty:
    st.warning("Tidak ada data mahasiswa yang dipilih.")
    st.stop()

# Menghitung KPI
rata_rata = data["nilai_akhir"].mean()
nilai_tertinggi = data["nilai_akhir"].max()
persentase_lulus = (data["nilai_akhir"] >= 60).mean() * 100

# Menampilkan KPI
st.subheader("Ringkasan Nilai Mahasiswa")

kolom1, kolom2, kolom3 = st.columns(3)

kolom1.metric("Rata-rata Nilai Akhir", f"{rata_rata:.2f}")
kolom2.metric("Nilai Tertinggi", f"{nilai_tertinggi:.2f}")
kolom3.metric("Nilai 60 ke Atas", f"{persentase_lulus:.1f}%")

# Grafik rata-rata nilai per prodi
st.subheader("Rata-rata Nilai Akhir per Program Studi")

rata_prodi = data.groupby("prodi")["nilai_akhir"].mean()

fig1, ax1 = plt.subplots()
rata_prodi.plot(kind="bar", ax=ax1)

ax1.set_xlabel("Program Studi")
ax1.set_ylabel("Rata-rata Nilai Akhir")
ax1.set_title("Rata-rata Nilai per Program Studi")
ax1.tick_params(axis="x", rotation=0)

st.pyplot(fig1)

# Histogram nilai akhir
st.subheader("Distribusi Nilai Akhir Mahasiswa")

fig2, ax2 = plt.subplots()
ax2.hist(data["nilai_akhir"], bins=8, edgecolor="black")

ax2.set_xlabel("Nilai Akhir")
ax2.set_ylabel("Jumlah Mahasiswa")
ax2.set_title("Histogram Nilai Akhir")

st.pyplot(fig2)

# Tabel data mahasiswa
st.subheader("Data Nilai Mahasiswa")

st.dataframe(data, width="stretch", hide_index=True)
