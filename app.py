import streamlit as st
import pandas as pd

# Mengatur tata letak halaman agar lebar dan rapi
st.set_page_config(page_title="Aplikasi Raport Keislaman", layout="wide")

st.title("Aplikasi Raport Praktek Keislaman")
st.subheader("MI Insan Kamil - Kelas I D")
st.markdown("---")

# Mengunggah File
uploaded_file = st.file_uploader("Unggah File Excel Raport Anda (1D nilai keislaman.xlsx)", type=['xlsx'])

if uploaded_file is not None:
    try:
        # Membaca data siswa dari sheet 'database'
        # header=1 digunakan karena baris ke-0 berisi judul 'PUSAT DATA SISWA'
        db_df = pd.read_excel(uploaded_file, sheet_name='database', header=1)
        
        # Membersihkan data (hanya mengambil baris yang memiliki Nama)
        db_df = db_df.dropna(subset=['NAMA'])
        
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
            # Excel menggunakan nama sheet berdasarkan nomor urut (1, 2, 3...) atau 'abk 1'
            sheet_name = str(int(selected_no)) 
            
            # Membaca sheet raport siswa yang dipilih tanpa mengubah bentuk aslinya
            raport_df = pd.read_excel(uploaded_file, sheet_name=sheet_name, header=None)
            
            st.success(f"Menampilkan Raport: **{siswa_dict[selected_no]}**")
            
            # Menampilkan data dalam bentuk tabel interaktif yang rapi
            st.dataframe(raport_df, use_container_width=True, hide_index=True)
            
            st.info("💡 File Excel asli Anda sama sekali tidak terubah dan bentuk raport tetap aman di dalam file sumber.")
            
    except Exception as e:
        st.error(f"Terjadi kesalahan saat membaca file. Pastikan format file sesuai. (Error: {e})")