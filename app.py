import streamlit as st
from datetime import datetime, timedelta

# --- Konfigurasi Halaman ---
st.set_page_config(page_title="Villa Kampung Indah", page_icon="🏡")

# --- Class & Data ---
class Vila:
    def __init__(self, id_vila, nama, kapasitas, harga):
        self.id_vila = id_vila
        self.nama = nama
        self.kapasitas = kapasitas
        self.harga = harga

# Simpan data agar tidak hilang saat diklik
if 'daftar_vila' not in st.session_state:
    st.session_state.daftar_vila = [
        Vila("V1", "Villa Sawah Hijau", 4, 750000),
        Vila("V2", "Villa Pantai Indah", 6, 1200000),
        Vila("V3", "Villa Pegunungan Asri", 5, 900000),
        Vila("V4", "Villa Kolam Renang Pribadi", 8, 2000000)
    ]
if 'reservasi' not in st.session_state:
    st.session_state.reservasi = []

# --- Tampilan Website ---
st.title("🏡 Villa Kampung Indah")
st.write("Selamat datang! Silakan pesan villa untuk liburanmu.")

# Menu Tab
tab1, tab2, tab3 = st.tabs(["🏠 Daftar Villa", "📝 Pesan Sekarang", "📅 Data Reservasi"])

with tab1:
    st.header("Pilihan Villa Kami")
    for v in st.session_state.daftar_vila:
        with st.expander(f"{v.nama} (Rp {v.harga:,.0f})"):
            st.write(f"Kode: {v.id_vila}")
            st.write(f"Kapasitas: {v.kapasitas} Orang")
            st.write(f"Harga per malam: Rp {v.harga:,.0f}")

with tab2:
    st.header("Form Pemesanan")
    col1, col2 = st.columns(2)
    with col1:
        nama_pemesan = st.text_input("Nama Anda")
        pilih_vila = st.selectbox("Pilih Villa", [v.nama for v in st.session_state.daftar_vila])
    with col2:
        check_in = st.date_input("Check-In", min_value=datetime.now())
        check_out = st.date_input("Check-Out", min_value=check_in + timedelta(days=1))
    
    if st.button("Proses Booking", type="primary"):
        # Hitung durasi dan harga
        durasi = (check_out - check_in).days
        obj_vila = next((v for v in st.session_state.daftar_vila if v.nama == pilih_vila), None)
        total = durasi * obj_vila.harga
        
        # Simpan data
        reservasi_baru = {
            "nama": nama_pemesan,
            "vila": pilih_vila,
            "masuk": check_in.strftime('%d-%m-%Y'),
            "keluar": check_out.strftime('%d-%m-%Y'),
            "total": total
        }
        st.session_state.reservasi.append(reservasi_baru)
        st.success(f"Sukses! Booking atas nama {nama_pemesan} berhasil disimpan.")
        st.balloons()

with tab3:
    st.header("Daftar Tamu")
    if len(st.session_state.reservasi) > 0:
        st.table(st.session_state.reservasi)
    else:
        st.info("Belum ada reservasi saat ini.")