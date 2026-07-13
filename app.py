import streamlit as st # membuat tampilan web
import tensorflow as tf # menjalankan model ai
from PIL import Image
import numpy as np
import time

# ==================================
# KONFIGURASI HALAMAN
# ==================================
st.set_page_config(
    page_title="AI Klasifikasi Kualitas Buah",
    page_icon="🍌",
    layout="wide"
)

# ==================================
# LOAD MODEL
# ==================================
@st.cache_resource
def load_model():
    return tf.keras.models.load_model("fruit_quality_model.keras")
model = load_model()
st
# ==================================
# NAMA KELAS
# ==================================
class_names = [
    "Overripe",
    "Ripe",
    "Unripe"
]

# ==================================
# CUSTOM CSS
# ==================================
st.markdown("""
<style>

/* Background */
.stApp{
    background:#F8FAFC;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:linear-gradient(
        180deg,
        #FFFDF7,
        #F7F3E9
    );
    border-right:3px solid #22C55E;
}

/* Header */
.main-header{
    background:linear-gradient(135deg,#16A34A,#22C55E);
    border-radius:22px;
    padding:35px;
    color:white;
    text-align:center;
    box-shadow:0 10px 25px rgba(0,0,0,.12);
}

/* Card */
.card{
    background:white;
    padding:18px;
    border-radius:18px;
    box-shadow:0 4px 15px rgba(0,0,0,.08);
}

/* Upload */
[data-testid="stFileUploader"]{
    border-radius:15px;
    border:2px solid #DCFCE7;
    background:white;
    padding:15px;
}

/* Camera */
[data-testid="stCameraInput"]{
    border-radius:15px;
    border:2px solid #DCFCE7;
    background:white;
    padding:15px;
}

/* Metric */
[data-testid="metric-container"]{
    border-radius:15px;
    border:1px solid #E5E7EB;
    background:white;
    box-shadow:0 4px 12px rgba(0,0,0,.08);
}

/* Button */
.stButton>button{
    width:100%;
    background:#16A34A;
    color:white;
    border:none;
    border-radius:12px;
    height:48px;
    font-size:17px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#15803D;
    color:white;
}

.stProgress > div > div > div > div{
    background:#16A34A;
}

img{
    border-radius:18px;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# SIDEBAR
# ==================================
st.sidebar.title("🤖 Informasi Sistem")

st.sidebar.markdown("""
### 🍌 AI Klasifikasi Kualitas Buah

Aplikasi ini menggunakan **Convolutional Neural Network (CNN)** untuk mengidentifikasi tingkat kematangan buah berdasarkan gambar yang diunggah pengguna.

---

### 📂 Dataset

Fruit Ripeness Dataset

---

### 🍎 Kelas Data

🟡 **Unripe**  
Belum matang

🟢 **Ripe**  
Matang

🔴 **Overripe**  
Terlalu matang

---

### ⚙️ Teknologi

- Python
- TensorFlow
- Streamlit
- CNN
- NumPy
- Pillow

---

### 🧠 Jenis AI

**Supervised Learning**

Model dilatih menggunakan dataset yang telah diberi label.
""")

# ==================================
# HEADER
# ==================================
st.markdown("""
<div class="main-header">

<h1>🍌 AI Klasifikasi Kualitas Buah</h1>

<p style="font-size:20px;">
Implementasi Artificial Intelligence untuk Klasifikasi Kualitas Buah Berdasarkan Tingkat Kematangan
</p>

<p>
Upload gambar buah atau gunakan kamera, kemudian tekan tombol
<b>Analisis Buah</b> untuk mengetahui hasil prediksi AI.
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==================================
# INPUT GAMBAR
# ==================================
tab1, tab2 = st.tabs([
    "📁 Upload Gambar",
    "📷 Kamera"
])

uploaded_file = None

with tab1:
    uploaded_file = st.file_uploader(
        "Pilih gambar buah",
        type=["jpg","jpeg","png"]
    )

with tab2:

    camera_image = st.camera_input(
        "Ambil foto buah"
    )

    if camera_image is not None:
        uploaded_file = camera_image

# ==================================
# PREDIKSI AI
# ==================================
if uploaded_file is not None:

    image = Image.open(uploaded_file)

    original_image = image.copy()

    col1, col2 = st.columns(2)

    with col1:

        st.image(
            original_image,
            caption="📷 Gambar Buah",
            width="stretch"
        )

    with col2:

        st.info("Silakan tekan tombol di bawah untuk memulai analisis AI.")

        analisis = st.button(
            "🔍 Analisis Buah",
            use_container_width=True
        )

    # ==================================
    # JALANKAN AI
    # ==================================
    if analisis:

        with st.spinner("🤖 AI sedang menganalisis gambar..."):

            time.sleep(1.5)   # supaya loading terlihat

            image = image.resize((224,224))

            img_array = np.array(image)

            if len(img_array.shape) == 2:
                img_array = np.stack((img_array,)*3, axis=-1)

            if len(img_array.shape) == 3 and img_array.shape[-1] == 4:
                img_array = img_array[:, :, :3]

            img_array = np.expand_dims(img_array, axis=0)

            prediction = model.predict(
                img_array,
                verbose=0
            )

        predicted_class = np.argmax(
            prediction
        )

        confidence = float(
            np.max(prediction)*100
        )

        hasil = class_names[
            predicted_class
        ]

        # ==============================
        # KUALITAS
        # ==============================
        if hasil=="Ripe":

            kondisi="🟢 Matang"
            kualitas="Baik"
            warna="#16A34A"

        elif hasil=="Unripe":

            kondisi="🟡 Belum Matang"
            kualitas="Kurang Baik"
            warna="#FACC15"

        else:

            kondisi="🔴 Terlalu Matang"
            kualitas="Menurun"
            warna="#DC2626"

        st.markdown("<br>",unsafe_allow_html=True)

        st.markdown("""
        <div style="
        background:white;
        padding:18px;
        border-radius:18px;
        border-left:6px solid #22C55E;
        box-shadow:0px 5px 15px rgba(0,0,0,0.08);
        margin-bottom:20px;">
        <h2 style="margin:0;">📊 Hasil Analisis AI</h2>
        <p style="margin-top:8px;color:#64748B;">
        Berikut merupakan hasil prediksi Artificial Intelligence berdasarkan gambar yang diunggah.</p>
        </div> """, unsafe_allow_html=True)

        col1,col2=st.columns(2)

        with col1:

            st.image(
                original_image,
                caption="📷 Gambar Buah",
                width="stretch"
            )

        with col2:

            st.markdown(f"""
<div style="
background:linear-gradient(135deg,{warna},#15803D);
padding:18px;
border-radius:18px;
color:white;
margin-bottom:15px;
box-shadow:0 6px 15px rgba(0,0,0,.15);
">
<h4>🍇 Tingkat Kematangan</h4>
<h2>{hasil}</h2>
</div>
""",unsafe_allow_html=True)

            st.markdown(f"""
<div style="
background:white;
padding:18px;
border-radius:18px;
margin-bottom:15px;
box-shadow:0 4px 10px rgba(0,0,0,.08);
">
<h4>⭐ Kualitas Buah</h4>
<h2>{kualitas}</h2>
</div>
""",unsafe_allow_html=True)

            st.markdown(f"""
<div style="
background:#F8FAFC;
padding:18px;
border-left:6px solid {warna};
border-radius:15px;
margin-bottom:15px;
">
<h4>📌 Kondisi</h4>
<h2>{kondisi}</h2>
</div>
""",unsafe_allow_html=True)

            st.metric(
                "🎯 Tingkat Kepercayaan AI",
                f"{confidence:.2f}%"
            )

            st.progress(
                int(confidence)
            )

        # ==================================
        # KESIMPULAN
        # ==================================

        st.markdown("---")

        st.markdown("""
        <div style="
        background:white;
        padding:20px;
        border-radius:18px;
        box-shadow:0px 5px 15px rgba(0,0,0,.08);
        ">
        <h2>📝 Kesimpulan</h2>
        """, unsafe_allow_html=True)

        if hasil == "Ripe":

            st.success(
                f"""
Buah berhasil diklasifikasikan sebagai **Ripe (Matang)** dengan tingkat kepercayaan **{confidence:.2f}%**.

Buah berada pada kondisi terbaik sehingga kualitasnya **Baik** dan siap dikonsumsi.
"""
            )

        elif hasil == "Unripe":

            st.warning(
                f"""
Buah berhasil diklasifikasikan sebagai **Unripe (Belum Matang)** dengan tingkat kepercayaan **{confidence:.2f}%**.

Buah masih belum siap dikonsumsi sehingga kualitasnya **Kurang Baik**.
"""
            )

        else:

            st.error(
                f"""
Buah berhasil diklasifikasikan sebagai **Overripe (Terlalu Matang)** dengan tingkat kepercayaan **{confidence:.2f}%**.

Buah sudah melewati tingkat kematangan optimal sehingga kualitasnya **Menurun**.
"""
            )

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")

        st.caption(
            "© 2026 Mini Project AI | Klasifikasi Kualitas Buah Menggunakan Convolutional Neural Network (CNN)"
        )

# ==================================
# CUSTOM CSS
# ==================================

st.markdown("""
<style>

/* Background */
.stApp{
    background:#F8FAFC;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#FFFDF7,#F5F5DC);
}

/* Upload */
[data-testid="stFileUploader"]{
    background:white;
    border-radius:15px;
    padding:15px;
    border:2px dashed #22C55E;
}

/* Camera */
[data-testid="stCameraInput"]{
    background:white;
    border-radius:15px;
    padding:15px;
    border:2px dashed #22C55E;
}

/* Metric */
[data-testid="metric-container"]{
    background:white;
    border-radius:15px;
    border:1px solid #E5E7EB;
    padding:15px;
    box-shadow:0px 5px 12px rgba(0,0,0,.08);
}

/* Progress */
.stProgress > div > div > div > div{
    background:#22C55E;
}

/* Button */
.stButton>button{
    background:linear-gradient(135deg,#16A34A,#22C55E);
    color:white;
    border:none;
    border-radius:12px;
    font-weight:bold;
    width:100%;
    height:48px;
    font-size:16px;
}

.stButton>button:hover{
    background:linear-gradient(135deg,#15803D,#16A34A);
}

/* Image */
img{
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)