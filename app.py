import streamlit as st
import google.generativeai as genai

# ==========================================
# 1. KONFIGURASI HALAMAN UTAMA
# ==========================================
st.set_page_config(
    page_title="CopyAI - Premium UMKM Assistant", 
    page_icon="🚀", 
    layout="wide"
)

# ==========================================
# 2. INJEKSI CSS UNTUK TEMA PREMIUM GELAP & ORANYE
# ==========================================
st.markdown("""
    <style>
    /* Latar Belakang Utama (#0B132B) & Teks (#FFFFFF) */
    .stApp {
        background-color: #0B132B !important;
        color: #FFFFFF !important;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Judul Utama */
    .main-title {
        font-size: 42px;
        font-weight: 800;
        color: #FFFFFF;
        margin-bottom: 5px;
        display: flex;
        align-items: center;
        gap: 15px;
    }
    /* Mengubah kata 'CopyAI' menjadi Oranye di judul */
    .highlight-text {
        color: #FF7A00 !important;
    }
    
    .sub-title {
        font-size: 16px;
        color: #8D99AE;
        margin-bottom: 25px;
        line-height: 1.6;
    }
    
    /* Sidebar Sesuai Warna Konfigurasi (#1C2541) */
    [data-testid="stSidebar"] {
        background-color: #1C2541 !important;
        border-right: 1px solid #2A3656;
    }
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] label p {
        color: #FF7A00 !important;
    }
    
    /* Custom Style untuk Kolom Input & Dropdown */
    .stTextInput div div input, .stTextArea div div textarea, div[data-baseweb="select"] {
        background-color: #0B132B !important;
        color: #FFFFFF !important;
        border: 1px solid #FF7A00 !important;
        border-radius: 8px !important;
    }
    
    /* Warna teks di dalam selectbox agar terlihat putih */
    div[data-baseweb="select"] div {
        color: #FFFFFF !important;
    }
    
    /* Warna Label Input */
    label p {
        color: #FFFFFF !important;
        font-weight: 500 !important;
        font-size: 14px !important;
    }
    
    /* Tombol "Hasilkan Konten" dengan Style Kustom */
    div.stButton > button:first-child {
        background-color: #FF7A00 !important;
        color: #FFFFFF !important;
        font-size: 15px !important;
        font-weight: bold !important;
        padding: 8px 20px !important;
        border-radius: 8px !important;
        border: none !important;
        box-shadow: 0 4px 15px rgba(255, 122, 0, 0.4) !important;
        transition: all 0.3s ease !important;
        width: 100%;
        margin-top: 25px; /* Menyeimbangkan posisi tombol dengan kolom input */
    }
    
    div.stButton > button:first-child:hover {
        background-color: #FF9433 !important;
        box-shadow: 0 6px 20px rgba(255, 122, 0, 0.6) !important;
        transform: translateY(-2px);
    }
    
    /* Info box di bagian bawah */
    .stAlert {
        background-color: #1C2541 !important;
        border: 1px solid #FF7A00 !important;
        color: #FFFFFF !important;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 3. INTERFACE HALAMAN UTAMA
# ==========================================

# Judul Utama & Sub-judul sesuai dengan gambar referensi
st.markdown('<div class="main-title">🚀 <span class="highlight-text">CopyAI</span> Premium Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Solusi cerdas berbasis Generative AI untuk membantu digitalisasi dan pembuatan konten massal UMKM Indonesia.</div>', unsafe_allow_html=True)

# Dekorasi Garis Kosong Bersinar di tengah (Sesuai Gambar Mockup)
st.markdown('<div style="border: 2px solid #3A86FF; background-color: #FFFFFF; height: 50px; border-radius: 12px; box-shadow: 0 0 20px rgba(58,134,255,0.4); margin-bottom: 35px; border-left: 8px solid #3A86FF;"></div>', unsafe_allow_html=True)

# Konfigurasi Akses di Sidebar
st.sidebar.markdown("## 🔑 Pengaturan Akses")
api_key = st.sidebar.text_input("Masukkan Google Gemini API Key:", type="password")

if api_key:
    try:
        genai.configure(api_key=api_key)
        # UPDATE: Menggunakan model 'gemini-1.5-flash' yang merupakan model default & stabil terbaru
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # --- HEADER FORM & AREA INPUT ---
        st.markdown('### 📋 Informasi Bisnis & Spesifikasi Produk')
        
        # --- INPUT GRIDS (Layout 2 Kolom) ---
        col1, col2 = st.columns(2)
        with col1:
            nama_produk = st.text_input("Nama Produk/Bisnis:", placeholder="Contoh: keripik singkong")
            kategori_produk = st.selectbox("Kategori Produk:", ["Kuliner / Makanan & Minuman", "Fashion / Pakaian", "Kecantikan & Perawatan", "Elektronik & Gadget", "Jasa / Layanan", "Lainnya"])
        
        with col2:
            target_pasar = st.text_input("Target Pasar (Audience):", placeholder="Contoh: mahasiswa")
            keunggulan = st.text_input("Keunggulan Produk (Unique Selling Point):", placeholder="Contoh: potongan tipis dan renyah")
            
        # Tombol aksi diletakkan di bawah form secara penuh agar rapi
        btn_clicked = st.button("Hasilkan Konten")

        # Prosedur ketika tombol diklik
        if btn_clicked:
            if nama_produk and target_pasar and keunggulan:
                with st.spinner("Sistem AI sedang merancang strategi dan 21 variasi konten premium..."):
                    try:
                        prompt = f"""
                        Anda adalah seorang Ahli Strategi Pemasaran Digital profesional. Buatkan strategi pemasaran dan materi konten promosi berdasarkan data berikut:
                        - Nama Produk: {nama_produk}
                        - Kategori: {kategori_produk}
                        - Target Pasar: {target_pasar}
                        - Keunggulan: {keunggulan}
                        
                        Format output WAJIB sangat rapi menggunakan markdown tabel, list, dan cetak tebal:
                        
                        # 📅 STRATEGI CAMPAIGN MINGGUAN
                        [Rekomendasi tema campaign besar minggu ini]
                        
                        # ✍️ BUNDEL KONTEN HARIAN (TOTAL 21 KONTEN SIAP PAKAI)
                        Buatkan jadwal dari Senin sampai Minggu. Setiap hari wajib memberikan 3 konten tulisan terpisah untuk platform Instagram, TikTok, dan WhatsApp Blast dengan struktur copywriting yang kuat (Hook, Value, Call to Action, Hashtag, dan Emoji). Total wajib ada 21 variasi konten yang unik untuk memenuhi syarat tugas kuliah.
                        """
                        
                        response = model.generate_content(prompt)
                        st.success("🎉 Sukses! Strategi dan 21 Konten Berhasil Dibuat.")
                        st.markdown("---")
                        st.markdown(response.text)
                        
                    except Exception as e:
                        st.error(f"Terjadi kesalahan pada sistem API: {e}")
            else:
                st.warning("Mohon lengkapi semua formulir informasi bisnis di atas!")
                
    except Exception as init_e:
        st.error(f"Gagal menginisialisasi API Google Gemini: {init_e}")
else:
    st.info("💡 Hubungkan aplikasi dengan memasukkan Google Gemini API Key Anda pada kolom di sidebar sebelah kiri.")