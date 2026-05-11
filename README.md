# 🫀 CardioGuard: Sistem Pendukung Keputusan Deteksi Risiko Jantung

CardioGuard adalah aplikasi *web* cerdas berbasis **Machine Learning** yang dirancang untuk memprediksi probabilitas risiko penyakit jantung (kardiovaskular) berdasarkan 13 parameter klinis medis. Aplikasi ini dikembangkan sebagai *Final Project* untuk mata kuliah **Pemrograman Sistem Cerdas**.

Aplikasi ini menggunakan pendekatan **Multimodel**, memungkinkan pengguna untuk membandingkan hasil analisis dari 4 algoritma klasifikasi yang berbeda secara *real-time*. Antarmuka pengguna (UI) dibangun dengan mengusung gaya **Neo-Brutalism**, memberikan pengalaman visual yang *edgy*, tegas, dan modern.

## 🚀 Fitur Utama
- **Komparasi Algoritma:** Mendukung 4 model prediktif (Support Vector Machine, Random Forest, Regresi Logistik, dan K-Nearest Neighbors).
- **Pemrosesan Data Otomatis:** Dilengkapi dengan *Scaler* (Standardization) dan *One-Hot Encoding* internal untuk menyelaraskan data pasien dengan memori model AI.
- **Neo-Brutalist UI:** Desain antarmuka kustom menggunakan Tailwind CSS yang responsif dan dilengkapi animasi *fade-up*.
- **State Retention:** Form input menyimpan data otomatis menggunakan *Session Storage* (JS) agar pengguna tidak perlu mengetik ulang saat kembali dari halaman hasil.

## 🛠️ Teknologi yang Digunakan
**Backend & Machine Learning:**
- Python 3.12+
- Flask (Web Framework)
- Scikit-Learn (Library Machine Learning)
- Pandas (Manipulasi Data Tabular)
- Joblib (Ekspor/Impor Model)

**Frontend:**
- HTML5 & CSS3
- Tailwind CSS (via CDN)
- Vanilla JavaScript

## 📁 Struktur Direktori
```text
mediscan/
├── app.py                  # File utama aplikasi (Flask Routing & Logic)
├── README.md               # Dokumentasi proyek
├── model/                  # Direktori penyimpanan model AI (.pkl)
│   ├── svm_model.pkl
│   ├── rf_model.pkl
│   ├── lr_model.pkl
│   ├── knn_model.pkl
│   └── scaler.pkl          # Model standardisasi data numerik
├── static/                 # Aset statis untuk Frontend
│   ├── css/
│   │   └── style.css       # Animasi kustom & scrollbar
│   └── js/
│       └── script.js       # Logika form, loading, & session storage
└── templates/              # File antarmuka HTML
    ├── index.html          # Landing Page
    ├── predict.html        # Form Input 13 Parameter Medis
    └── result.html         # Halaman Hasil Analisis Probabilitas
```

## ⚙️ Panduan Instalasi & Eksekusi

1. **Pastikan Python sudah terinstal** di perangkat Anda (disarankan versi 3.10 ke atas).
2. Buka Terminal/Command Prompt, lalu arahkan (*navigate*) ke dalam folder proyek ini:
   ```bash
   cd path/to/mediscan
   ```
3. **Instal dependensi** library yang dibutuhkan dengan menjalankan perintah berikut:
   ```bash
   pip install Flask pandas scikit-learn joblib
   ```
   *(Catatan: Pastikan versi `scikit-learn` yang terinstal di komputer sama dengan versi yang digunakan saat melatih model untuk menghindari InconsistentVersionWarning).*
4. **Jalankan aplikasi** menggunakan server pengembangan Flask:
   ```bash
   python app.py
   ```
5. Buka *browser* web dan akses URL berikut:
   ```text
   [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
   ```

## 👨‍💻 Identitas Pengembang
Proyek ini disusun dan dikembangkan oleh **Kelompok 00** untuk memenuhi kriteria penilaian akhir semester:

- **Nama:** Royhan Firdaus dan Januar Surya Mukti
- **Program Studi:** Informatika
- **Semester:** 6 (Enam)
- **Mata Kuliah:** Pemrograman Sistem Cerdas
- **Instansi:** Universitas Amikom Purwokerto

---
*Disclaimer: Aplikasi ini adalah simulasi berbasis data observasi (Dataset Cleveland) untuk keperluan akademik. Hasil prediksi yang dikeluarkan oleh sistem bukan merupakan diagnosa medis resmi.*