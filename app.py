import streamlit as st
import math

# Konfigurasi Halaman
st.set_page_config(page_title="Simulasi Kalkulator GTI", layout="centered")

st.title("🌍 Simulasi Kalkulator Global Terrorism Index (GTI)")
st.markdown("""
Aplikasi ini menyimulasikan perhitungan skor GTI berdasarkan metodologi 
*Institute for Economics & Peace (IEP)*. Ubah nilai di bawah ini untuk melihat 
bagaimana jumlah korban dan insiden memengaruhi skor akhir suatu negara.
""")

st.header("1. Data Tahun Berjalan (Tahun T)")
st.markdown("Masukkan data insiden dan korban pada tahun ini:")

col1, col2 = st.columns(2)
with col1:
    incidents = st.number_input("Jumlah Insiden (Bobot 1)", min_value=0, value=111, step=1)
    fatalities = st.number_input("Korban Jiwa (Bobot 3)", min_value=0, value=1532, step=1)
with col2:
    injuries = st.number_input("Korban Luka (Bobot 0.5)", min_value=0, value=206, step=1)
    prop_damage = st.number_input("Kerusakan Properti/Sandera (Bobot 2)", min_value=0, value=50, step=1)

# Rumus 1: Raw Score
raw_score_t = (incidents * 1) + (fatalities * 3) + (injuries * 0.5) + (prop_damage * 2)
st.info(f"📊 Skor Mentah (Raw Score) Tahun Berjalan: **{raw_score_t}**")

st.divider()

st.header("2. Rekam Jejak Historis (4 Tahun Sebelumnya)")
st.markdown("Skor GTI dihitung menggunakan rata-rata tertimbang 5 tahun. Masukkan estimasi *Raw Score* tahun-tahun sebelumnya:")

col3, col4, col5, col6 = st.columns(4)
with col3:
    score_t1 = st.number_input("Tahun T-1", min_value=0, value=4000, step=100)
with col4:
    score_t2 = st.number_input("Tahun T-2", min_value=0, value=3500, step=100)
with col5:
    score_t3 = st.number_input("Tahun T-3", min_value=0, value=2000, step=100)
with col6:
    score_t4 = st.number_input("Tahun T-4", min_value=0, value=1000, step=100)

# Rumus 2: 5-Year Weighted Average
# Pembagian bobot: T(16), T-1(8), T-2(4), T-3(2), T-4(1) -> Total = 31
weighted_score = ((raw_score_t * 16) + (score_t1 * 8) + (score_t2 * 4) + (score_t3 * 2) + (score_t4 * 1)) / 31
st.warning(f"⚖️ Skor Rata-Rata Tertimbang 5 Tahun: **{weighted_score:.2f}**")

st.divider()

st.header("3. Hasil Transformasi Logaritmik (Skor 0 - 10)")
st.markdown("""
Nilai rata-rata tertimbang dipetakan menggunakan logaritma basis 10 untuk menghasilkan skor **0 hingga 10**. 
*(Catatan: IEP menggunakan pembobotan logaritmik kompleks yang membandingkan dengan nilai tertinggi global. Dalam simulasi ini kita menggunakan fungsi proksi logaritmik yang disederhanakan).*
""")

# Rumus 3: Transformasi Logaritmik (Proksi Simplifikasi)
if weighted_score <= 0:
    gti_score = 0.0
else:
    # Fungsi proksi agar nilai puluhan ribu bisa masuk ke skala 0-10
    gti_score = math.log10(weighted_score + 1) * 2.27 

# Batasi nilai maksimal di angka 10.0
gti_score = min(10.0, gti_score)

# Menentukan Kategori
if gti_score >= 8:
    kategori, warna = "Sangat Tinggi (Very High)", "🔴"
elif gti_score >= 6:
    kategori, warna = "Tinggi (High)", "🟠"
elif gti_score >= 4:
    kategori, warna = "Sedang (Medium)", "🟡"
elif gti_score >= 2:
    kategori, warna = "Rendah (Low)", "🟢"
elif gti_score > 0:
    kategori, warna = "Sangat Rendah (Very Low)", "🔵"
else:
    kategori, warna = "Tidak Ada Dampak (No Impact)", "⚪"

# Menampilkan Hasil Akhir
st.success(f"🏆 Skor Akhir GTI (Simulasi): **{gti_score:.3f} / 10.000**")
st.subheader(f"Kategori Dampak: {warna} {kategori}")
