# 🍌 AI Klasifikasi Kualitas Buah Menggunakan CNN

## Deskripsi Project

Project ini merupakan implementasi Artificial Intelligence untuk mengklasifikasikan kualitas buah berdasarkan tingkat kematangan menggunakan metode Convolutional Neural Network (CNN).

Sistem dapat mendeteksi tingkat kematangan buah dari gambar yang diunggah oleh pengguna dan mengelompokkannya ke dalam tiga kategori, yaitu:

* 🟡 Unripe (Belum Matang)
* 🟢 Ripe (Matang)
* 🔴 Overripe (Terlalu Matang)

Aplikasi dikembangkan menggunakan Python, TensorFlow, dan Streamlit sehingga dapat digunakan melalui antarmuka web yang sederhana dan interaktif.

---

## Tujuan Project

Membangun sistem Artificial Intelligence yang mampu membantu proses identifikasi tingkat kematangan buah secara otomatis berdasarkan citra digital menggunakan metode Convolutional Neural Network (CNN).

---

## Dataset

Dataset yang digunakan adalah **Fruit Ripeness Dataset** yang terdiri dari tiga kelas:

### Train Dataset

* Overripe
* Ripe
* Unripe

### Test Dataset

* Overripe
* Ripe
* Unripe

Dataset digunakan untuk proses pelatihan (training) dan pengujian (testing) model CNN.

---

## Metode yang Digunakan

### Artificial Intelligence (AI)

Artificial Intelligence digunakan untuk meniru kemampuan manusia dalam mengenali tingkat kematangan buah berdasarkan gambar.

### Deep Learning

Deep Learning digunakan untuk mempelajari pola visual dari dataset gambar buah.

### Convolutional Neural Network (CNN)

CNN digunakan sebagai algoritma utama untuk melakukan klasifikasi tingkat kematangan buah berdasarkan citra digital.

### Supervised Learning

Model dilatih menggunakan data yang telah memiliki label kelas sehingga termasuk ke dalam metode Supervised Learning (Classification).

---

## Teknologi yang Digunakan

* Python
* TensorFlow
* NumPy
* Pillow (PIL)
* OpenCV
* Streamlit

---

## Struktur Project

FRUITAI/

├── app.py

├── fruit_quality_model.keras

├── requirements.txt

├── README.md

├── dataset/

│ ├── Train/

│ └── Test/

└── notebook/

└── training_model.ipynb

---

## Cara Menjalankan Program

### 1. Install Dependencies

pip install -r requirements.txt

### 2. Jalankan Aplikasi

streamlit run app.py

### 3. Gunakan Sistem

* Upload gambar buah melalui menu Upload Gambar
* Atau gunakan fitur Kamera
* Sistem akan melakukan analisis otomatis menggunakan model CNN

---

## Output Sistem

Sistem akan menampilkan:

* Tingkat Kematangan Buah
* Kualitas Buah
* Kondisi Buah
* Tingkat Kepercayaan Prediksi
* Kesimpulan Hasil Analisis

---

## Hasil Klasifikasi

Model mampu mengklasifikasikan buah ke dalam kategori:

| Kelas    | Keterangan          |
| -------- | ------------------- |
| Unripe   | Buah belum matang   |
| Ripe     | Buah matang         |
| Overripe | Buah terlalu matang |

---

## Kesimpulan

Model Convolutional Neural Network (CNN) berhasil diimplementasikan untuk melakukan klasifikasi kualitas buah berdasarkan tingkat kematangan. Sistem mampu mengenali kondisi buah secara otomatis dari gambar yang diberikan dan menampilkan hasil klasifikasi melalui aplikasi web berbasis Streamlit.

---

## Penulis

Mini Project UAS Artificial Intelligence

Nama  : Naya Resda Novalia
NIM   : 24090073
Kelas : 4C

Program Studi Teknik Informatika

Universitas Harkat Negeri