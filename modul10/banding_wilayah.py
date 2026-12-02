
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Perbandingan Wilayah",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Perbandingan Omzet Antarwilayah")
st.caption("Membandingkan pendapatan penjualan dari dua wilayah.")

# Membaca data penjualan
@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    df["bulan"] = df["tanggal"].dt.to_period("M").astype(str)
    return df

df = muat_data()

# Mengambil daftar wilayah
daftar_wilayah = sorted(df["wilayah"].unique().tolist())

if len(daftar_wilayah) < 2:
    st.warning("Data harus memiliki minimal dua wilayah.")
    st.stop()

# Pilihan wilayah
st.subheader("Pilih Wilayah yang Akan Dibandingkan")

kolom1, kolom2 = st.columns(2)

with kolom1:
    wilayah1 = st.selectbox(
        "Wilayah Pertama",
        daftar_wilayah,
        index=0
    )

with kolom2:
    pilihan_kedua = [
        wilayah for wilayah in daftar_wilayah
        if wilayah != wilayah1
    ]

    wilayah2 = st.selectbox(
        "Wilayah Kedua",
        pilihan_kedua,
        index=0
    )

# Menghitung omzet setiap wilayah
omzet1 = df.loc[df["wilayah"] == wilayah1, "total"].sum()
omzet2 = df.loc[df["wilayah"] == wilayah2, "total"].sum()
selisih = abs(omzet1 - omzet2)

# Menampilkan KPI
st.subheader("Ringkasan Perbandingan Omzet")

kpi1, kpi2, kpi3 = st.columns(3)

kpi1.metric(
    f"Omzet {wilayah1}",
    f"Rp{omzet1:,.0f}"
)

kpi2.metric(
    f"Omzet {wilayah2}",
    f"Rp{omzet2:,.0f}"
)

kpi3.metric(
    "Selisih Omzet",
    f"Rp{selisih:,.0f}"
)

if omzet1 > omzet2:
    st.success(f"Omzet {wilayah1} lebih tinggi.")
elif omzet2 > omzet1:
    st.success(f"Omzet {wilayah2} lebih tinggi.")
else:
    st.info("Kedua wilayah memiliki omzet yang sama.")

# Menghitung omzet bulanan
data_pilihan = df[df["wilayah"].isin([wilayah1, wilayah2])]

omzet_bulanan = data_pilihan.pivot_table(
    index="bulan",
    columns="wilayah",
    values="total",
    aggfunc="sum",
    fill_value=0
)

# Grafik garis perbandingan omzet bulanan
st.subheader("Grafik Perbandingan Omzet Bulanan")

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(
    omzet_bulanan.index,
    omzet_bulanan[wilayah1],
    marker="o",
    label=wilayah1
)

ax.plot(
    omzet_bulanan.index,
    omzet_bulanan[wilayah2],
    marker="o",
    label=wilayah2
)

ax.set_xlabel("Bulan")
ax.set_ylabel("Omzet (Rp)")
ax.set_title("Perbandingan Omzet Bulanan Antarwilayah")
ax.legend()
ax.tick_params(axis="x", rotation=45)

plt.tight_layout()
st.pyplot(fig)
