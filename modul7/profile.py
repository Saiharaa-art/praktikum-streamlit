
import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Profil Mahasiswa",
    layout="centered"
)

# Judul aplikasi
st.title("Profil Mahasiswa")
st.write("Silakan isi data diri Anda.")

# Input data mahasiswa
nama = st.text_input("Nama Lengkap")
nim = st.text_input("NIM")

prodi = st.selectbox(
    "Program Studi",
    ["Informatika", "Sistem Informasi", "Sains Data"]
)

# Menampilkan informasi mahasiswa
st.subheader("Informasi Mahasiswa")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Nama", nama if nama else "-")

with col2:
    st.metric("NIM", nim if nim else "-")

with col3:
    st.metric("Program Studi", prodi)

if nama:
    st.success(f"Selamat datang, {nama}!")
