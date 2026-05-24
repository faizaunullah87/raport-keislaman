import streamlit as st
import pandas as pd

# Mengatur tata letak halaman agar lebar dan rapi
st.set_page_config(page_title="Aplikasi Raport Keislaman", layout="wide")

st.title("Aplikasi Raport Praktek Keislaman")
st.subheader("MI Insan Kamil - Kelas I D")
st.markdown("---")

# Menggunakan cache agar file Excel tidak dibaca ulang dari nol setiap kali dropdown diubah
@st.cache_data
def load_database(file):
    # Membaca data siswa dari sheet 'database'
    db_df = pd.read_excel(file, sheet_name='database', header=1)

    # PERBAIKAN: Bersihkan nama kolom dari spasi tersembunyi agar tidak error
    db_df.columns = db_df.columns.astype(str).str.strip().str.upper()

    # Membersihkan data (hanya mengambil baris yang memiliki NAMA)
    db_df = db_df.dropna(subset=['NAMA'])
    return db_df

@st.cache_data
def load_raport(file, sheet_name):
    # Membaca sheet raport siswa tanpa mengubah bentuk aslinya
    return pd.read_excel(file, sheet_name=sheet_name, header=None)

# Mengunggah File
uploaded_file = st.file_uploader("Unggah File Excel Raport Anda (1D nilai keislaman.xlsx)", type=['xlsx'])

if uploaded_file is not None:
    try:
        db_df = load_database(uploaded_file)
        
        # Membuat kamus data untuk pilihan dropdown (No Absen: Nama)
        siswa_dict = dict(zip(db_df['NO'], db_df['NAMA']))
        
        st.write("### Cari Data Siswa")
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Dropdown untuk memilih siswa dengan rapi
            selected_no = st.selectbox(
                "Pilih Nama Siswa:", 
                options=list(siswa_dict.keys()), 
                format_func=lambda x: f"Absen {int(x)} - {siswa_dict[x]}"
            )
        
        with col2:
            st.write("") # Spacing
            st.write("")
            tampilkan = st.button("Tampilkan Raport")
            
        if tampilkan:
            st.markdown("---")
            
            # Pengecekan nama sheet menggunakan ExcelFile untuk melihat sheet yang tersedia
            xls = pd.ExcelFile(uploaded_file)
            available_sheets = xls.sheet_names
            
            # Menentukan nama sheet target (Mencoba format angka dulu)
            target_sheet = str(int(selected_no))
            
            # Jika target_sheet tidak ada, cek apakah ada sheet 'abk 1' dll untuk siswa tertentu
            # Anda bisa menyesuaikan logika ini jika "abk 1" memiliki nomor absen spesifik
            if target_sheet not in available_sheets:
                if 'abk 1' in available_sheets: 
                    target_sheet = 'abk 1'
                else:
                    st.error(f"Sheet untuk absen {int(selected_no)} tidak ditemukan di dalam file Excel.")
                    st.stop()
            
            raport_df = load_raport(uploaded_file, target_sheet)
            
            st.success(f"Menampilkan Raport: **{siswa_dict[selected_no]}**")
            
            # Menampilkan data dalam bentuk tabel interaktif yang rapi
            st.dataframe(raport_df, use_container_width=True, hide_index=True)
            
            st.info("💡 File Excel asli Anda sama sekali tidak terubah dan bentuk raport tetap aman di dalam file sumber.")
            
    except Exception as e:
        st.error(f"Terjadi kesalahan saat membaca file. Pastikan format file sesuai.\n\nDetail Error: `{e}`")
