# CardioGuard: Sistem Pendukung Keputusan Deteksi Risiko Jantung

CardioGuard adalah aplikasi *web* cerdas berarsitektur **Hybrid AI** yang dirancang untuk memprediksi probabilitas risiko penyakit jantung (kardiovaskular). Aplikasi ini dikembangkan sebagai *Final Project* untuk mata kuliah **Pemrograman Sistem Cerdas**.

Sistem ini tidak hanya mengandalkan angka medis baku, tetapi juga memproses teks keluhan pasien secara langsung. Antarmuka pengguna (UI) dibangun dengan mengusung gaya **Neo-Brutalism**, memberikan pengalaman visual yang *edgy*, tegas, dan modern.

## Fitur Utama
- **Arsitektur Hybrid AI:** Menggabungkan Machine Learning untuk data tabular (13 parameter medis) dan Natural Language Processing (NLP) untuk menganalisis teks keluhan fisik pasien.
- **Komparasi Algoritma:** Mendukung 4 model prediktif (Support Vector Machine, Random Forest, Regresi Logistik, dan K-Nearest Neighbors) secara *real-time*.
- **Visualisasi Data & Rekomendasi Dinamis:** Menampilkan persentase risiko menggunakan *Doughnut Chart* (Chart.js) dan merumuskan kesimpulan serta rekomendasi medis otomatis berdasarkan deteksi algoritma silang (ML & NLP).
- **Pemrosesan Data Otomatis:** Dilengkapi dengan *Scaler* (Standardization) dan *One-Hot Encoding* internal.
- **State Retention & Export:** Form input menyimpan memori otomatis (*Session Storage*) tanpa perlu mengetik ulang, ditambah fitur cetak laporan langsung ke format PDF.

## Teknologi yang Digunakan
**Backend, Machine Learning & NLP:**
- Python 3.12+
- Flask (Web Framework)
- Scikit-Learn (Library Machine Learning)
- Pandas (Manipulasi Data Tabular)
- Sastrawi (Stemming & NLP Bahasa Indonesia)
- Joblib (Ekspor/Impor Model)

**Frontend:**
- HTML5 & CSS3
- Tailwind CSS (via CDN)
- Vanilla JavaScript
- Chart.js (Visualisasi Grafik)

## Struktur Direktori
```text
mediscan/
├── app.py                  # File utama aplikasi (Flask Routing, Prediksi ML & Pemrosesan NLP)
├── requirements.txt        # Daftar library dependensi proyek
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
    ├── index.html          # Landing Page (Edukasi, Dataset & Arsitektur)
    ├── predict.html        # Form Input Parameter Medis & Teks Keluhan
    └── result.html         # Halaman Hasil, Grafik, Log NLP & Rekomendasi
```

## Panduan Instalasi & Eksekusi

1. **Pastikan Python sudah terinstal** di perangkat Anda (disarankan versi 3.10 ke atas).
2. Buka Terminal/Command Prompt, lalu arahkan (*navigate*) ke dalam folder proyek ini:
   ```bash
   cd path/to/mediscan
   ```
3. **Instal dependensi** library yang dibutuhkan dengan menjalankan perintah berikut:
   ```bash
   pip install -r requirements.txt
   ```
   *(Atau install manual: `pip install Flask pandas scikit-learn joblib Sastrawi`)*
4. **Jalankan aplikasi** menggunakan server pengembangan Flask:
   ```bash
   python app.py
   ```
5. Buka *browser* web dan akses URL berikut:
   ```text
   [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
   ```

## Identitas Pengembang
Proyek ini disusun dan dikembangkan oleh **Kelompok 00** untuk memenuhi kriteria penilaian akhir semester:

- **Nama:** Royhan Firdaus (23SA11A163) dan Januar Surya Mukti (23SA11A152)
- **Program Studi:** Informatika
- **Semester:** 6 (Enam)
- **Mata Kuliah:** Pemrograman Sistem Cerdas
- **Instansi:** Universitas Amikom Purwokerto

---
*Disclaimer: Aplikasi ini adalah simulasi berbasis data observasi (Dataset Cleveland) untuk keperluan akademik. Hasil prediksi yang dikeluarkan oleh sistem bukan merupakan diagnosa medis resmi.*