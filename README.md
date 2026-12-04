# 📊 DataLab LMS — Sistem Pembelajaran Mandiri Data Analisis Step-by-Step

**DataLab LMS** adalah *Learning Management System (LMS)* mandiri yang **100% gratis, ringan, dan open-source** berbasis **Streamlit** untuk mempelajari **Data Analisis dari nol hingga siap portofolio**.

Seluruh dataset latihan dibuat secara deterministik di dalam aplikasi (*zero external API / database setup*), sehingga bisa langsung di-push ke **GitHub** dan di-deploy gratis ke **Streamlit Community Cloud** dalam hitungan menit!

---

## ✨ Fitur Utama

- **🗺️ Kurikulum Terstruktur 8 Modul (Step-by-Step)** dari level *Pemula*, *Menengah*, hingga *Lanjutan*.
- **🧪 Lab Interaktif di Setiap Modul**:
  - **Modul 1:** Simulator KPI Bisnis & Pemetaan Pertanyaan Analitik
  - **Modul 2:** Pandas DataFrame Explorer + **Generator Kode Python Otomatis**
  - **Modul 3:** Data Cleaning Workbench pada `data_kotor.csv` + Skor Kualitas Data Real-Time
  - **Modul 4:** EDA Workbench (Histogram, Boxplot, Skewness, Scatter Plot, & Heatmap Korelasi)
  - **Modul 5:** Studio Visualisasi Storytelling & Demo Grafik Menyesatkan vs Jujur
  - **Modul 6:** **Live SQL Sandbox (`sqlite3`)** dengan 3 tabel relasional + auto-grader misi SQL
  - **Modul 7:** Uji Hipotesis & Simulator A/B Testing (Chi-Square, Welch's t-test, Z-test kustom)
  - **Modul 8:** Model Regresi Linear Prediktif + **Capstone Sandbox (upload CSV sendiri & ekspor laporan portofolio `.md`)**
- **✅ Kuis Evaluasi Otomatis** di setiap modul lengkap dengan pembahasan jawaban.
- **🎮 Gamifikasi & Catatan Belajar:** XP, lencana pencapaian (*badges*), dan catatan pribadi per modul.
- **💾 Ekspor & Impor Progres (`.json`):** Aman digunakan di Streamlit Community Cloud gratis.
- **🏆 Sertifikat Penyelesaian (`.html` siap cetak PDF)** setelah menyelesaikan minimal 6 dari 8 modul.
- **📂 Bank Dataset & Cheat Sheet:** Unduh dataset latihan dalam format `.csv` & `.xlsx` plus ringkasan Pandas, SQL, dan Statistik.

---

## 📁 Struktur Proyek

```text
lms-data-analisis/
├── app.py                        # Entry point utama Streamlit
├── requirements.txt              # Dependensi ringan untuk Streamlit Cloud
├── .streamlit/
│   └── config.toml               # Tema & konfigurasi Streamlit
├── .github/
│   └── workflows/
│       └── ci.yml                # GitHub Actions syntax & smoke test
├── src/
│   ├── __init__.py
│   ├── curriculum.py             # 8 Modul kurikulum, materi, tantangan, & kuis
│   ├── datasets.py               # Generator 4 dataset realistis + export CSV/Excel
│   ├── labs.py                   # 8 Lab interaktif (Pandas, Cleaning, EDA, SQL, A/B, Regresi, Capstone)
│   ├── progress.py               # Manajemen progres, XP, badge, JSON backup, & sertifikat
│   └── ui_components.py          # Styling CSS & komponen antarmuka
├── LICENSE                       # Lisensi MIT (Gratis & Open Source)
└── README.md
```

---

## 💻 Menjalankan Secara Lokal

```bash
# 1. Masuk ke folder proyek
cd lms-data-analisis

# 2. (Opsional) Buat virtual environment
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1

# 3. Install dependensi
pip install -r requirements.txt

# 4. Jalankan LMS
streamlit run app.py
```

Aplikasi akan terbuka otomatis di `http://localhost:8501`.

---

## 🚀 Panduan Push ke GitHub & Deploy Gratis di Streamlit Cloud

### Langkah 1: Buat Repository Baru di GitHub
1. Buka [https://github.com/new](https://github.com/new)
2. Beri nama repository, misalnya: `lms-data-analisis`
3. Pilih **Public** (agar gratis di Streamlit Community Cloud)
4. Jangan centang *Add a README* (karena proyek ini sudah memiliki `README.md` dan commit awal)
5. Klik **Create repository**

### Langkah 2: Push Proyek dari Komputer Anda (`D:\kampus\lms-data-analisis`)
Jalankan perintah berikut di PowerShell (ganti `<USERNAME>` dengan username GitHub Anda):

```powershell
cd D:\kampus\lms-data-analisis
git branch -M main
git remote add origin https://github.com/<USERNAME>/lms-data-analisis.git
git push -u origin main
```

### Langkah 3: Deploy ke Streamlit Community Cloud (Gratis)
1. Buka [https://share.streamlit.io](https://share.streamlit.io) lalu masuk menggunakan akun **GitHub** Anda.
2. Klik **Create app** → **Deploy a public app from GitHub**.
3. Pilih:
   - **Repository:** `<USERNAME>/lms-data-analisis`
   - **Branch:** `main`
   - **Main file path:** `app.py`
4. Klik **Deploy!**
5. Dalam 1–2 menit, LMS Data Analisis Anda aktif secara online dan bisa dibagikan link-nya kepada siapa saja secara gratis!

---

## 📄 Lisensi
Proyek ini menggunakan lisensi **MIT** — bebas digunakan, dimodifikasi, dan disebarluaskan untuk tujuan belajar maupun pengajaran.
