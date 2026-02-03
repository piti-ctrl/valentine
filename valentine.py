import streamlit as st
import time

# 1. Konfigurasi Halaman
st.set_page_config(page_title="valentine days", page_icon="❤️", layout="centered")

# 2. CSS Custom: Fokus merapatkan semua elemen
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;600;700&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(180deg, #fff5f7, #f8eaea);
    font-family: 'Quicksand', sans-serif;
}

/* Merapatkan container utama */
.block-container {
    padding-top: 1rem !important;
    padding-bottom: 0rem !important;
    max-width: 500px;
}

/* Foto */
.stImage img {
    border-radius: 15px;
    border: 3px solid #ffffff;
    box-shadow: 0 5px 15px rgba(128,0,0,0.1);
}

/* Judul merapat ke foto */
h1 {
    color: #800000 !important;
    text-align: center;
    font-weight: 800;
    font-size: 1.8rem !important;
    margin: 5px 0 !important;
    padding: 0 !important;
}

/* Card Pesan - Jarak teks bener-bener dirapatkan */
.pesan-card {
    background: #ffffff;
    border-radius: 15px;
    padding: 15px;
    font-size: 0.95rem;
    line-height: 1.4;
    text-align: center;
    color: #4a4a4a;
    border: 2px dashed #800000;
    margin-bottom: 5px !important;
}

/* Teks Pertanyaan merapat ke card */
.ask-text {
    text-align: center;
    font-weight: bold;
    color: #800000;
    font-size: 1.05rem;
    margin: 5px 0 !important;
}

/* Tombol Styling */
.stButton > button {
    width: 100% !important;
    height: 3em !important;
    border-radius: 50px !important;
    font-weight: 700 !important;
}

/* Tombol Mau - Maroon */
div[data-testid="column"]:nth-child(2) button {
    background: #800000 !important;
    color: white !important;
}

/* Tombol Nggak - Putih Maroon */
div[data-testid="column"]:nth-child(3) button {
    background-color: white !important;
    color: #800000 !important;
    border: 2px solid #800000 !important;
}

/* Efek Hujan Hati */
@keyframes hearts {
    0% { transform: translateY(0); opacity: 1; }
    100% { transform: translateY(-100vh); opacity: 0; }
}
.heart {
    position: fixed;
    font-size: 20px;
    z-index: 9999;
    animation: hearts 3s linear forwards;
}
</style>
""", unsafe_allow_html=True)

# 3. Fungsi Hujan Love
def rain_love():
    st.markdown("""
        <script>
        const duration = 3000;
        const heartCount = 35;
        for (let i = 0; i < heartCount; i++) {
            const heart = document.createElement('div');
            heart.innerHTML = '❤️';
            heart.className = 'heart';
            heart.style.left = Math.random() * 100 + 'vw';
            heart.style.top = '100vh';
            heart.style.animationDuration = (Math.random() * 2 + 1) + 's';
            document.body.appendChild(heart);
            setTimeout(() => heart.remove(), duration);
        }
        </script>
    """, unsafe_allow_html=True)

# 4. Konten Utama
_, main_col, _ = st.columns([0.05, 0.9, 0.05])

with main_col:
    try:
        st.image("foto_kita.jpeg", use_container_width=True)
    except:
        st.image("foto_kita.jpg", use_container_width=True)

    st.title("CAMATT VALENTINEEE SAYANGG!")
    
    # Pesan Card - Jarak teks dirapatkan (tanpa banyak <br>)
    st.markdown(f"""
        <div class="pesan-card">
        hii sayaangg! selamat hari kasih sayang untuk orang yang palingg akuu SAAAYAANGGG 🤍. 
        tau ga sihhh, ternyata selama inii aku menjalani hari hari spesial akuuu lohh.. kenapa ya?? 
        apa karna sekarang ada kamu yang mengisi hari hariku?. 
        terimakasih banyak yaa karna tetep disini, disamping aku, meski jalannya ga semulus ituu :>. 
        dann terimakasih jugaa udah mau jd salah satu alasan aku untuk semangat menjalani hari hari 
        yang kadang berat, flat, dan biasa aja.. ailofyuu sayang
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="ask-text">will u be my valentine?? 🌹</div>', unsafe_allow_html=True)

    # Barisan Tombol Sejajar
    col_space1, col_btn1, col_btn2, col_space2 = st.columns([1, 2, 2, 1])
    
    with col_btn1:
        if st.button("imyaks mamwu"):
            st.balloons()
            rain_love()
            st.success("arigatengs")
            
    with col_btn2:
        if st.button("emoh ah"):
            st.toast("somry tombolnya rusak")
            time.sleep(0.5)
            st.warning("gabisa yha? pilih kimri aja makannya")

# 5. Footer (Sangat Rapat)
st.markdown("<p style='text-align:center; color:#800000; opacity:0.6; font-size: 0.7rem; margin-top: 10px;'>dari piti untuk ka dhioo </p>", unsafe_allow_html=True)