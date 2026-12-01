
import streamlit as st
import pandas as pd

# Konfigurasi halaman
st.set_page_config(
    page_title="Kasir Kantin Kampus",
    layout="centered"
)

# Inisialisasi penyimpanan transaksi
if "transaksi" not in st.session_state:
    st.session_state.transaksi = []

# Data menu dan harga
menu_kantin = {
    "Nasi Goreng": 15000,
    "Mie Goreng": 12000,
    "Ayam Geprek": 18000,
    "Nasi Ayam": 17000,
    "Mie Ayam": 13000,
    "Es Teh": 5000,
    "Jus Jeruk": 8000
}

# Sidebar
with st.sidebar:
    st.header("Panel Kasir")

    nama_kasir = st.text_input(
        "Nama Kasir",
        placeholder="Masukkan nama kasir"
    )

    shift = st.selectbox(
        "Shift Kerja",
        ["Pagi", "Siang"]
    )

    st.divider()

    if st.button("Reset Seluruh Transaksi"):
        st.session_state.transaksi = []
        st.rerun()

# Judul aplikasi
st.title("Kasir Kantin Kampus")
st.caption("Aplikasi Pemesanan Makanan dan Minuman")

st.write("Silakan isi formulir untuk menambahkan pesanan.")

# Formulir pemesanan
st.subheader("Formulir Pemesanan")

with st.form(key="form_pesanan", clear_on_submit=True):

    nama_pemesan = st.text_input(
        "Nama Pemesan",
        placeholder="Masukkan nama pemesan"
    )

    pilihan_menu = st.selectbox(
        "Pilih Menu",
        list(menu_kantin.keys()
    ))

    jumlah_porsi = st.number_input(
        "Jumlah Porsi",
        min_value=1,
        max_value=100,
        value=1
    )

    take_away = st.checkbox(
        "Bungkus / Take-Away (+Rp 2.000)"
    )

    submitted = st.form_submit_button(
        "Tambah Pesanan",
        type="primary"
    )

# Proses pesanan
if submitted:
    if nama_pemesan.strip() == "":
        st.error("Nama pemesan tidak boleh kosong!")

    elif nama_kasir.strip() == "":
        st.warning("Silakan isi nama kasir terlebih dahulu!")

    else:
        harga = menu_kantin[pilihan_menu]

        biaya_bungkus = 2000 if take_away else 0

        total = (harga * jumlah_porsi) + biaya_bungkus

        data_pesanan = {
            "Nama Pemesan": nama_pemesan.strip(),
            "Menu": pilihan_menu,
            "Jumlah": jumlah_porsi,
            "Harga": harga,
            "Take-Away": "Ya" if take_away else "Tidak",
            "Total": total,
            "Kasir": nama_kasir.strip(),
            "Shift": shift
        }

        st.session_state.transaksi.append(data_pesanan)

        st.success(
            f"Pesanan {nama_pemesan} berhasil ditambahkan!"
        )

# Rekap transaksi berdasarkan shift
st.divider()
st.subheader(f"Rekap Pesanan Shift {shift}")

transaksi_shift = [
    data for data in st.session_state.transaksi
    if data["Shift"] == shift
]

if transaksi_shift:
    df_transaksi = pd.DataFrame(transaksi_shift)

    st.dataframe(
        df_transaksi,
        use_container_width=True
    )

    total_pendapatan = sum(
        data["Total"] for data in transaksi_shift
    )

    st.success(
        f"Total Pendapatan Shift {shift}: Rp {total_pendapatan:,}"
    )

else:
    st.info("Belum ada pesanan pada shift ini.")

# Informasi jumlah transaksi
st.caption(
    f"Total seluruh transaksi: {len(st.session_state.transaksi)} pesanan"
)
