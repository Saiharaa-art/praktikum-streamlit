
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="KPI Penjualan",
    layout="wide"
)

st.title("Dashboard KPI Penjualan")
st.caption("Ringkasan performa penjualan berdasarkan bulan.")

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

# Pilihan bulan
daftar_bulan = sorted(df["bulan"].unique())

bulan_dipilih = st.selectbox(
    "Pilih Bulan",
    daftar_bulan,
    index=daftar_bulan.index("2026-06")
    if "2026-06" in daftar_bulan else len(daftar_bulan) - 1
)

# Data bulan terpilih
data_bulan = df[df["bulan"] == bulan_dipilih]

# Data bulan sebelumnya
bulan_sebelumnya = (
    pd.Period(bulan_dipilih, freq="M") - 1
).strftime("%Y-%m")

data_sebelumnya = df[df["bulan"] == bulan_sebelumnya]

# Perhitungan KPI
total_omzet = data_bulan["total"].sum()
jumlah_transaksi = len(data_bulan)
total_unit = data_bulan["jumlah"].sum()
rata_rata = data_bulan["total"].mean() if not data_bulan.empty else 0

# Perubahan omzet dibanding bulan sebelumnya
delta_omzet = None

if not data_sebelumnya.empty:
    omzet_sebelumnya = data_sebelumnya["total"].sum()

    if omzet_sebelumnya != 0:
        delta_omzet = (
            (total_omzet - omzet_sebelumnya)
            / omzet_sebelumnya
        ) * 100

st.subheader(f"Kinerja Penjualan: {bulan_dipilih}")

kolom1, kolom2, kolom3, kolom4 = st.columns(4)

with kolom1:
    st.metric(
        "Total Omzet",
        f"Rp{total_omzet:,.0f}",
        delta=f"{delta_omzet:.1f}%" if delta_omzet is not None else None
    )

with kolom2:
    st.metric(
        "Jumlah Transaksi",
        f"{jumlah_transaksi:,}"
    )

with kolom3:
    st.metric(
        "Total Unit Terjual",
        f"{total_unit:,}"
    )

with kolom4:
    st.metric(
        "Rata-rata Transaksi",
        f"Rp{rata_rata:,.0f}"
    )

st.divider()

st.subheader("Data Penjualan Bulan Terpilih")
st.dataframe(data_bulan, use_container_width=True, hide_index=True)
