
import streamlit as st

# 1. Konfigurasi halaman
st.set_page_config(
    page_title="Kalkulator Sederhana",
    layout="centered"
)

# 2. Judul aplikasi
st.title("Kalkulator Sederhana")
st.write("Masukkan dua angka dan pilih operasi matematika.")

# 3. Input angka
angka1 = st.number_input("Angka Pertama", value=0.0)
angka2 = st.number_input("Angka Kedua", value=0.0)

# 4. Pilihan operasi
operasi = st.selectbox(
    "Pilih Operasi",
    ["+", "-", "x", ":", "power"]
)

# 5. Tombol hitung
if st.button("Hitung"):
    if operasi == "+":
        hasil = angka1 + angka2
    elif operasi == "-":
        hasil = angka1 - angka2
    elif operasi == "x":
        hasil = angka1 * angka2
    elif operasi == ":":
        if angka2 != 0:
            hasil = angka1 / angka2
        else:
            st.error("Tidak dapat membagi dengan nol!")
            hasil = None
    elif operasi == "power":
        hasil = angka1 ** angka2
    else:
        hasil = None

    if hasil is not None:
        st.success(f"Hasil perhitungan: {hasil}")
