"""Kurikulum lengkap 8 Modul Pembelajaran Mandiri Data Analisis Step-by-Step."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class QuizQuestion:
    question: str
    options: List[str]
    correct_index: int
    explanation: str


@dataclass
class LessonSection:
    title: str
    body: str
    code_example: str = ""
    code_lang: str = "python"
    tip: str = ""


@dataclass
class ModuleSpec:
    id: str
    number: int
    title: str
    short_title: str
    level: str  # Pemula | Menengah | Lanjutan
    duration_min: int
    xp_reward: int
    icon: str
    summary: str
    objectives: List[str]
    sections: List[LessonSection]
    challenge_title: str
    challenge_prompt: str
    challenge_hint: str
    challenge_solution: str
    quiz: List[QuizQuestion]
    lab_key: str


CURRICULUM: List[ModuleSpec] = [
    ModuleSpec(
        id="modul-01",
        number=1,
        title="Modul 1: Pengantar Data Analisis & Pola Pikir Analis",
        short_title="1. Pola Pikir Data Analis",
        level="Pemula",
        duration_min=25,
        xp_reward=100,
        icon="🧭",
        summary="Memahami siklus hidup analisis data (Ask → Prepare → Process → Analyze → Share → Act), jenis data, serta cara menerjemahkan masalah bisnis menjadi metrik terukur.",
        objectives=[
            "Membedakan 4 tingkatan analitik: Deskriptif, Diagnostik, Prediktif, dan Preskriptif.",
            "Menerapkan kerangka kerja 6 langkah analisis data pada kasus bisnis nyata.",
            "Merumuskan pertanyaan bisnis (Business Question) menjadi KPI yang jelas dan terukur.",
            "Mengenali tipe data kuantitatif (diskrit & kontinu) dan kualitatif (nominal & ordinal).",
        ],
        sections=[
            LessonSection(
                title="1.1 Apa Itu Data Analisis?",
                body=(
                    "**Data Analisis** adalah proses mengumpulkan, membersihkan, mentransformasi, "
                    "dan memodelkan data untuk menemukan informasi berguna, menarik kesimpulan, "
                    "dan mendukung pengambilan keputusan.\n\n"
                    "Seorang Data Analyst yang baik **tidak memulai dari grafik atau kode**, melainkan "
                    "dari **pertanyaan bisnis**. Data tanpa konteks hanyalah angka; data dengan konteks adalah keputusan.\n\n"
                    "| Tingkatan Analitik | Pertanyaan Utama | Contoh Bisnis |\n"
                    "|---|---|---|\n"
                    "| **Deskriptif** | Apa yang terjadi? | Total penjualan bulan lalu naik 12% |\n"
                    "| **Diagnostik** | Mengapa itu terjadi? | Kenaikan berasal dari promo gajian di kategori Fashion |\n"
                    "| **Prediktif** | Apa yang mungkin terjadi? | Proyeksi penjualan kuartal depan sekitar Rp 1,4 M |\n"
                    "| **Preskriptif** | Tindakan apa yang harus diambil? | Alokasikan 60% budget iklan ke Mobile App |"
                ),
                tip="Selalu tanyakan: 'Keputusan apa yang akan berubah setelah kita mengetahui hasil analisis ini?'",
            ),
            LessonSection(
                title="1.2 Siklus Hidup Analisis Data (6 Tahap)",
                body=(
                    "1. **Ask (Merumuskan Masalah)**: Pahami tujuan pemangku kepentingan dan definisikan metrik keberhasilan (KPI).\n"
                    "2. **Prepare (Menyiapkan Data)**: Kumpulkan data dari database, spreadsheet, API, atau survei; cek hak akses dan kualitas sumber.\n"
                    "3. **Process (Membersihkan Data)**: Tangani nilai kosong (*missing values*), duplikasi, format tanggal/teks tidak konsisten, dan *outlier*.\n"
                    "4. **Analyze (Menganalisis Data)**: Lakukan agregasi, perbandingan antar segmen, korelasi, dan uji hipotesis.\n"
                    "5. **Share (Menyampaikan Insight)**: Visualisasikan temuan secara jelas dan susun cerita (*data storytelling*) yang mudah dipahami audiens.\n"
                    "6. **Act (Tindak Lanjut)**: Berikan rekomendasi konkret dan ukur dampaknya setelah diterapkan."
                ),
            ),
            LessonSection(
                title="1.3 Mengenal Tipe Data & Metrik Dasar",
                body=(
                    "Kesalahan mengenali tipe data akan menyebabkan salah memilih statistik atau jenis grafik.\n\n"
                    "- **Kualitatif / Kategorikal**:\n"
                    "  - *Nominal*: label tanpa urutan (contoh: `kota`, `kategori_produk`, `channel`).\n"
                    "  - *Ordinal*: label dengan urutan bermakna (contoh: `Reguler < Silver < Gold`, skala kepuasan 1–5).\n"
                    "- **Kuantitatif / Numerik**:\n"
                    "  - *Diskrit*: bilangan bulat hasil cacahan (contoh: `jumlah_item`, `jumlah_pelanggan`).\n"
                    "  - *Kontinu*: nilai hasil pengukuran yang bisa berkoma (contoh: `pendapatan`, `durasi_detik`, `rasio_konversi`)."
                ),
                code_example=(
                    "# Contoh merumuskan KPI utama dari data transaksi\n"
                    "aov = df['pendapatan'].mean()                 # Average Order Value\n"
                    "margin_pct = df['profit'].sum() / df['pendapatan'].sum() * 100\n"
                    "print(f'AOV: Rp {aov:,.0f} | Profit Margin: {margin_pct:.1f}%')"
                ),
                tip="Rata-rata (mean) mudah dipengaruhi nilai ekstrem. Untuk data gaji atau harga rumah, selalu bandingkan mean dengan median!",
            ),
        ],
        challenge_title="Merancang Kerangka Analisis Penurunan Penjualan",
        challenge_prompt=(
            "Sebuah toko online melihat total pendapatan turun 18% bulan ini dibanding bulan lalu. "
            "Tuliskan 3 pertanyaan diagnostik yang spesifik dan tentukan kolom data apa saja yang dibutuhkan untuk menjawabnya!"
        ),
        challenge_hint="Pecah pendapatan menjadi rumus: Pendapatan = Jumlah Transaksi × Average Order Value (AOV). Cek juga per kota, kategori, dan channel.",
        challenge_solution=(
            "1. Apakah penurunan disebabkan jumlah transaksi (traffic/konversi turun) atau nilai rata-rata belanja (AOV turun)? → Butuh kolom `order_id`, `tanggal`, `pendapatan`.\n"
            "2. Kategori produk atau kota mana yang mengalami penurunan terbesar? → Butuh `kategori`, `kota`, `pendapatan`, `bulan`.\n"
            "3. Apakah kenaikan `lama_kirim_hari` atau penurunan `diskon_persen` berkorelasi dengan penurunan order? → Butuh `lama_kirim_hari`, `diskon_persen`, `rating_pelanggan`."
        ),
        quiz=[
            QuizQuestion(
                question="Manakah urutan tahapan siklus hidup analisis data yang paling tepat?",
                options=[
                    "Analyze → Prepare → Ask → Share → Process → Act",
                    "Ask → Prepare → Process → Analyze → Share → Act",
                    "Prepare → Ask → Analyze → Process → Act → Share",
                    "Share → Ask → Prepare → Process → Analyze → Act",
                ],
                correct_index=1,
                explanation="Analisis data selalu dimulai dari Ask (memahami masalah & tujuan) sebelum menyiapkan, membersihkan, menganalisis, membagikan, dan menindaklanjuti.",
            ),
            QuizQuestion(
                question="Tim manajemen bertanya: 'Mengapa tingkat pembatalan pesanan di Makassar melonjak minggu lalu?' Ini termasuk jenis analitik apa?",
                options=[
                    "Analitik Deskriptif",
                    "Analitik Diagnostik",
                    "Analitik Prediktif",
                    "Analitik Preskriptif",
                ],
                correct_index=1,
                explanation="Analitik Diagnostik berfokus menjawab pertanyaan 'Mengapa hal tersebut terjadi?' dengan menelusuri akar penyebabnya.",
            ),
            QuizQuestion(
                question="Kolom `segmen_pelanggan` yang berisi nilai 'Reguler', 'Member Silver', dan 'Member Gold' termasuk tipe data apa?",
                options=[
                    "Numerik Kontinu",
                    "Numerik Diskrit",
                    "Kategorikal Nominal",
                    "Kategorikal Ordinal",
                ],
                correct_index=3,
                explanation="Ada tingkatan/urutan logis yang jelas (Reguler < Silver < Gold), sehingga disebut Kategorikal Ordinal.",
            ),
        ],
        lab_key="lab_m1",
    ),
    ModuleSpec(
        id="modul-02",
        number=2,
        title="Modul 2: Dasar Python & Pandas untuk Manipulasi Data",
        short_title="2. Python & Pandas",
        level="Pemula",
        duration_min=35,
        xp_reward=120,
        icon="🐼",
        summary="Menguasai objek DataFrame Pandas: membaca data, memilih kolom, menyaring baris (filtering), mengurutkan, membuat kolom turunan, serta agregasi menggunakan groupby.",
        objectives=[
            "Memahami struktur DataFrame dan Series di Pandas.",
            "Melakukan inspeksi awal data dengan `.head()`, `.info()`, `.shape`, dan `.describe()`.",
            "Menyaring baris dengan kondisi logika (`&`, `|`, `.isin()`) dan mengurutkan data.",
            "Melakukan ringkasan tabel bisnis menggunakan `.groupby()` dan `.agg()`.",
        ],
        sections=[
            LessonSection(
                title="2.1 Inspeksi Awal DataFrame",
                body=(
                    "**Pandas** adalah library Python paling populer untuk mengolah data tabular (baris & kolom, mirip Excel tetapi jauh lebih cepat dan dapat diotomatisasi).\n\n"
                    "Setiap kali membuka dataset baru, biasakan menjalankan 4 perintah 'cek kesehatan' data berikut:"
                ),
                code_example=(
                    "import pandas as pd\n\n"
                    "df = pd.read_csv('penjualan_ecommerce.csv')\n"
                    "df.shape          # (jumlah_baris, jumlah_kolom)\n"
                    "df.head(5)        # 5 baris pertama\n"
                    "df.info()         # Tipe data tiap kolom & jumlah non-null\n"
                    "df.describe()     # Ringkasan statistik kolom numerik"
                ),
                tip="Jangan langsung membuat grafik sebelum memeriksa `df.info()` — sering kali kolom angka terbaca sebagai teks (`object`) karena ada simbol Rp atau koma.",
            ),
            LessonSection(
                title="2.2 Seleksi, Filtering, & Sorting",
                body=(
                    "Filtering memungkinkan kita fokus pada irisan data tertentu (misalnya hanya transaksi di Jakarta dengan diskon > 10%).\n"
                    "Perhatikan bahwa di Pandas, operator logika AND adalah `&`, OR adalah `|`, dan setiap kondisi **wajib dibungkus tanda kurung `()`**."
                ),
                code_example=(
                    "# Memilih kolom tertentu\n"
                    "subset = df[['order_id', 'kota', 'kategori', 'pendapatan']]\n\n"
                    "# Filtering dengan beberapa kondisi\n"
                    "jakarta_high = df[(df['kota'] == 'Jakarta') & (df['pendapatan'] >= 2_000_000)]\n\n"
                    "# Sorting dari pendapatan tertinggi\n"
                    "top5 = jakarta_high.sort_values('pendapatan', ascending=False).head(5)"
                ),
            ),
            LessonSection(
                title="2.3 Agregasi Bisnis dengan GroupBy",
                body=(
                    "Di Excel kita mengenal *Pivot Table*; di Pandas kita memakai `.groupby()`. "
                    "Pola kerjanya disebut **Split → Apply → Combine**: memecah data berdasarkan kategori, menerapkan fungsi (`sum`, `mean`, `count`), lalu menggabungkan hasilnya."
                ),
                code_example=(
                    "ringkasan_kota = (\n"
                    "    df.groupby('kota', as_index=False)\n"
                    "      .agg(\n"
                    "          total_transaksi=('order_id', 'count'),\n"
                    "          total_pendapatan=('pendapatan', 'sum'),\n"
                    "          rata_rating=('rating_pelanggan', 'mean')\n"
                    "      )\n"
                    "      .sort_values('total_pendapatan', ascending=False)\n"
                    ")"
                ),
                tip="Gunakan named aggregation seperti `total_pendapatan=('pendapatan', 'sum')` agar nama kolom hasil rapi dan langsung siap dipresentasikan.",
            ),
        ],
        challenge_title="Menemukan Kategori Paling Menguntungkan di Mobile App",
        challenge_prompt=(
            "Gunakan Lab Interaktif Modul 2 di tab berikutnya: filter channel = 'Mobile App', "
            "lalu kelompokkan berdasarkan `kategori` dengan metrik `sum` pada `profit`. "
            "Kategori manakah yang menghasilkan total profit terbesar?"
        ),
        challenge_hint="Di Lab Pandas Explorer, pilih filter channel 'Mobile App', aktifkan GroupBy pada kolom 'kategori', pilih metrik 'profit' dan fungsi agregasi 'sum'.",
        challenge_solution=(
            "df[df['channel'] == 'Mobile App']\n"
            "  .groupby('kategori', as_index=False)['profit']\n"
            "  .sum()\n"
            "  .sort_values('profit', ascending=False)"
        ),
        quiz=[
            QuizQuestion(
                question="Perintah Pandas mana yang paling tepat untuk melihat tipe data setiap kolom sekaligus mendeteksi jumlah nilai kosong (missing values)?",
                options=["df.head()", "df.info()", "df.columns", "df.sort_values()"],
                correct_index=1,
                explanation="`df.info()` menampilkan nama kolom, jumlah baris non-null, tipe data (dtype), serta penggunaan memori.",
            ),
            QuizQuestion(
                question="Manakah penulisan filter Pandas yang BENAR untuk mengambil baris dengan kota 'Bandung' DAN diskon_persen >= 10?",
                options=[
                    "df[df['kota'] == 'Bandung' and df['diskon_persen'] >= 10]",
                    "df[(df['kota'] == 'Bandung') & (df['diskon_persen'] >= 10)]",
                    "df[df['kota'] = 'Bandung' & df['diskon_persen'] >= 10]",
                    "df.filter('kota' == 'Bandung', 'diskon_persen' >= 10)",
                ],
                correct_index=1,
                explanation="Di Pandas, filter multi-kondisi menggunakan operator bitwise `&` (bukan `and`) dan setiap kondisi wajib diapit tanda kurung.",
            ),
            QuizQuestion(
                question="Operasi Pandas apa yang fungsinya paling mirip dengan Pivot Table di Excel untuk meringkas total penjualan per kategori?",
                options=["df.drop_duplicates()", "df.groupby()", "df.fillna()", "df.rename()"],
                correct_index=1,
                explanation="`.groupby()` mengelompokkan baris berdasarkan nilai kategori dan menerapkan fungsi agregasi seperti sum, mean, atau count.",
            ),
        ],
        lab_key="lab_m2",
    ),
    ModuleSpec(
        id="modul-03",
        number=3,
        title="Modul 3: Data Cleaning & Preparation (Pembersihan Data)",
        short_title="3. Data Cleaning",
        level="Pemula",
        duration_min=35,
        xp_reward=130,
        icon="🧹",
        summary="Prinsip 'Garbage In, Garbage Out'. Belajar mendiagnosis dan membersihkan data kotor: missing values, duplikat, teks tidak standar, nilai tidak masuk akal, dan outlier (metode IQR).",
        objectives=[
            "Mengaudit kualitas data: menghitung rasio missing values, duplikat, dan anomali.",
            "Memilih strategi penanganan missing values yang tepat (hapus vs imputasi mean/median/modus).",
            "Menstandarkan data teks (trim spasi, konsistensi kapitalisasi).",
            "Mendeteksi dan menangani outlier menggunakan metode Interquartile Range (IQR).",
        ],
        sections=[
            LessonSection(
                title="3.1 Mengapa 60–80% Waktu Analis Ada di Data Cleaning?",
                body=(
                    "Data dunia nyata hampir tidak pernah rapi. Sering kali ditemukan:\n"
                    "- **Missing Values (`NaN`)**: pengguna lupa mengisi usia atau sistem gagal mencatat nilai.\n"
                    "- **Duplikat**: transaksi tercatat 2 kali karena tombol bayar diklik berulang.\n"
                    "- **Inkonsistensi Teks**: `'Jakarta'`, `'jakarta'`, dan `'JAKARTA '` akan dihitung sebagai **3 kota berbeda** jika tidak dibersihkan!\n"
                    "- **Outlier & Nilai Tidak Valid**: misalnya `usia_pelanggan = 135` atau `total_belanja = -150.000`."
                ),
                code_example=(
                    "# Audit kualitas data cepat\n"
                    "print('Missing per kolom:\\n', df.isna().sum())\n"
                    "print('Jumlah baris duplikat:', df.duplicated().sum())\n"
                    "print('Nilai unik kota:', df['kota'].unique())"
                ),
            ),
            LessonSection(
                title="3.2 Strategi Menangani Missing Values",
                body=(
                    "Tidak semua baris yang punya `NaN` boleh langsung dihapus (`dropna`), karena kita bisa kehilangan informasi penting.\n\n"
                    "| Kondisi | Strategi yang Disarankan |\n"
                    "|---|---|\n"
                    "| Missing < 5% & acak | Boleh dihapus (`dropna`) atau imputasi |\n"
                    "| Numerik berdistribusi normal | Imputasi **Mean** |\n"
                    "| Numerik miring / ada outlier | Imputasi **Median** (lebih tahan outlier!) |\n"
                    "| Kategorikal (kota, segmen) | Imputasi **Modus** atau label `'Tidak Diketahui'` |"
                ),
                code_example=(
                    "# Standarisasi teks & hapus duplikat\n"
                    "df = df.drop_duplicates()\n"
                    "df['kota'] = df['kota'].str.strip().str.title()\n\n"
                    "# Imputasi median untuk numerik dan modus untuk kategorikal\n"
                    "df['total_belanja'] = df['total_belanja'].fillna(df['total_belanja'].median())\n"
                    "df['kota'] = df['kota'].fillna(df['kota'].mode()[0])"
                ),
            ),
            LessonSection(
                title="3.3 Deteksi Outlier dengan Metode IQR",
                body=(
                    "**Interquartile Range (IQR)** adalah jarak antara kuartil ke-3 ($Q_3$, persentil 75%) dan kuartil ke-1 ($Q_1$, persentil 25%):\n"
                    "- $\\text{IQR} = Q_3 - Q_1$\n"
                    "- Batas Bawah = $Q_1 - 1.5 \\times \\text{IQR}$\n"
                    "- Batas Atas = $Q_3 + 1.5 \\times \\text{IQR}$\n\n"
                    "Nilai di luar rentang tersebut dicurigai sebagai *outlier*. Sebelum menghapusnya, pastikan apakah itu **kesalahan input** (hapus/perbaiki) atau **kejadian nyata yang berharga** (misal pelanggan VIP)."
                ),
                code_example=(
                    "q1 = df['total_belanja'].quantile(0.25)\n"
                    "q3 = df['total_belanja'].quantile(0.75)\n"
                    "iqr = q3 - q1\n"
                    "batas_bawah = max(0, q1 - 1.5 * iqr)\n"
                    "batas_atas = q3 + 1.5 * iqr\n"
                    "df_bersih = df[df['total_belanja'].between(batas_bawah, batas_atas)]"
                ),
                tip="Selalu simpan salinan data mentah (`raw_data`) dan dokumentasikan setiap langkah pembersihan agar analisis dapat direproduksi.",
            ),
        ],
        challenge_title="Meningkatkan Skor Kualitas Data Menjadi ≥ 95%",
        challenge_prompt=(
            "Buka Lab Data Cleaning Modul 3 yang memuat `data_kotor.csv`. Aktifkan kombinasi langkah pembersihan "
            "(hapus duplikat, standarisasi teks, imputasi missing values, dan filter nilai tidak valid/outlier) "
            "hingga Skor Kualitas Data mencapai 100%, lalu perhatikan perubahan nilai Mean vs Median `total_belanja`!"
        ),
        challenge_hint="Aktifkan keempat langkah pembersihan di panel kontrol Lab Modul 3 dan bandingkan metrik Sebelum vs Sesudah.",
        challenge_solution=(
            "Setelah menghapus duplikat, menstandarkan teks kota (.str.strip().str.title()), "
            "mengisi missing value dengan median/modus, serta membuang nilai negatif dan outlier IQR, "
            "rata-rata `total_belanja` turun dari nilai yang terdistorsi outlier menjadi sangat dekat dengan median (~Rp 650.000)."
        ),
        quiz=[
            QuizQuestion(
                question="Jika kolom `pendapatan` memiliki beberapa nilai outlier yang sangat besar dan terdapat nilai kosong (NaN), metode imputasi numerik mana yang paling aman?",
                options=["Mengisi dengan angka 0", "Mengisi dengan Mean", "Mengisi dengan Median", "Mengisi dengan nilai Maksimum"],
                correct_index=2,
                explanation="Median jauh lebih tahan (robust) terhadap outlier dibanding mean, sehingga tidak mendistorsi distribusi data.",
            ),
            QuizQuestion(
                question="Apa akibatnya jika nilai `'Jakarta'`, `'jakarta'`, dan `'JAKARTA '` tidak distandarkan sebelum melakukan `groupby('kota')`?",
                options=[
                    "Pandas otomatis menggabungkannya",
                    "Ketiganya dianggap sebagai 3 grup kota terpisah",
                    "Pandas akan menampilkan error sintaks",
                    "Nilai yang huruf kecil otomatis terhapus",
                ],
                correct_index=1,
                explanation="String di Python/Pandas bersifat case-sensitive dan memperhitungkan spasi, sehingga ketiganya akan dihitung terpisah.",
            ),
            QuizQuestion(
                question="Dalam metode deteksi outlier IQR, bagaimana rumus Batas Atas (Upper Fence)?",
                options=[
                    "Q3 + 1.5 * IQR",
                    "Q1 + 1.5 * IQR",
                    "Mean + 1.5 * IQR",
                    "Q3 - 1.5 * IQR",
                ],
                correct_index=0,
                explanation="Batas atas IQR standar (Tukey's Fence) adalah Q3 + 1.5 × IQR, sedangkan batas bawahnya adalah Q1 - 1.5 × IQR.",
            ),
        ],
        lab_key="lab_m3",
    ),
    ModuleSpec(
        id="modul-04",
        number=4,
        title="Modul 4: Exploratory Data Analysis (EDA) & Statistik Deskriptif",
        short_title="4. EDA & Statistik Deskriptif",
        level="Menengah",
        duration_min=40,
        xp_reward=140,
        icon="🔍",
        summary="Menggali pola tersembunyi dalam data melalui analisis univariat, bivariat, ukuran pemusatan & sebaran (mean, median, std, skewness), serta matriks korelasi.",
        objectives=[
            "Menghitung dan menafsirkan ukuran pemusatan (Mean, Median, Modus) dan sebaran (Range, IQR, Standar Deviasi).",
            "Membaca bentuk distribusi data: simetris, miring kanan (right-skewed), dan miring kiri (left-skewed).",
            "Melakukan analisis univariat (1 variabel) dan bivariat (hubungan 2 variabel).",
            "Memahami korelasi Pearson serta prinsip penting: 'Korelasi ≠ Kausalitas'.",
        ],
        sections=[
            LessonSection(
                title="4.1 Ukuran Pemusatan & Sebaran",
                body=(
                    "Statistik deskriptif merangkum ribuan baris data menjadi angka-angka kunci:\n"
                    "- **Pemusatan (Central Tendency)**:\n"
                    "  - *Mean*: rata-rata aritmetika; sensitif terhadap outlier.\n"
                    "  - *Median*: nilai tengah (persentil 50%); stabil terhadap outlier.\n"
                    "  - *Modus*: nilai yang paling sering muncul.\n"
                    "- **Sebaran (Dispersion)**:\n"
                    "  - *Standar Deviasi (Std)*: seberapa jauh rata-rata data menyebar dari mean.\n"
                    "  - *IQR ($Q_3 - Q_1$)*: rentang 50% data di bagian tengah."
                ),
                code_example=(
                    "col = df['pendapatan']\n"
                    "print('Mean  :', col.mean())\n"
                    "print('Median:', col.median())\n"
                    "print('Std   :', col.std())\n"
                    "print('Skew  :', col.skew())  # > 0 berarti miring kanan (ekor di kanan)"
                ),
            ),
            LessonSection(
                title="4.2 Analisis Univariat vs Bivariat",
                body=(
                    "- **Univariat** memeriksa **1 variabel saja** untuk memahami distribusi dan anomali:\n"
                    "  - Numerik → Histogram, Boxplot.\n"
                    "  - Kategorikal → Bar chart frekuensi (`value_counts()`).\n"
                    "- **Bivariat** memeriksa **hubungan antara 2 variabel**:\n"
                    "  - Numerik vs Numerik → Scatter plot & koefisien korelasi ($r \\in [-1, +1]$).\n"
                    "  - Kategorikal vs Numerik → Grouped Bar Chart / Boxplot per kategori.\n"
                    "  - Kategorikal vs Kategorikal → Tabel kontingensi (`pd.crosstab`)."
                ),
                tip="Jika korelasi antara jumlah penjualan es krim dan kasus tenggelam bernilai +0,85, bukan berarti es krim menyebabkan orang tenggelam — keduanya dipengaruhi variabel ketiga (suhu musim panas / confounding variable)!",
            ),
            LessonSection(
                title="4.3 Membaca Koefisien Korelasi",
                body=(
                    "- **$r \\approx +1$**: hubungan linear positif sangat kuat (X naik → Y ikut naik).\n"
                    "- **$r \\approx 0$**: tidak ada hubungan *linear* (tetapi bisa saja ada hubungan non-linear seperti parabola!).\n"
                    "- **$r \\approx -1$**: hubungan linear negatif sangat kuat (X naik → Y turun).\n\n"
                    "Itulah sebabnya dalam EDA kita **wajib melihat scatter plot**, bukan hanya angka korelasi."
                ),
                code_example=(
                    "corr_matrix = df.select_dtypes('number').corr()\n"
                    "print(corr_matrix['gaji_bulanan_idr'].sort_values(ascending=False))"
                ),
            ),
        ],
        challenge_title="Menemukan Faktor Pendorong Gaji di Dataset HR",
        challenge_prompt=(
            "Pada Lab EDA Modul 4, pilih dataset **HR Analytics** lalu buka tab Analisis Bivariat / Korelasi. "
            "Variabel numerik manakah yang memiliki korelasi paling kuat dengan `gaji_bulanan_idr`?"
        ),
        challenge_hint="Lihat Heatmap Korelasi pada dataset HR Analytics dan cek kolom/baris `gaji_bulanan_idr`.",
        challenge_solution="`pengalaman_tahun` memiliki korelasi positif terkuat dengan `gaji_bulanan_idr`, diikuti oleh `skor_kinerja`.",
        quiz=[
            QuizQuestion(
                question="Jika distribusi pendapatan memiliki Mean jauh lebih besar daripada Median (Mean > Median), bentuk distribusinya cenderung apa?",
                options=[
                    "Miring kiri (Left-skewed / negatively skewed)",
                    "Miring kanan (Right-skewed / positively skewed)",
                    "Simetris sempurna",
                    "Seragam (Uniform)",
                ],
                correct_index=1,
                explanation="Nilai-nilai ekstrem di sisi kanan menarik Mean ke atas, sehingga Mean > Median (right-skewed). Contoh klasik: pendapatan dan harga properti.",
            ),
            QuizQuestion(
                question="Grafik apa yang paling cocok untuk melihat hubungan antara 2 variabel numerik (misalnya pengalaman kerja vs gaji)?",
                options=["Pie Chart", "Scatter Plot", "Word Cloud", "Histogram 1 variabel"],
                correct_index=1,
                explanation="Scatter plot menampilkan pasangan titik (X, Y) sehingga pola hubungan linear, non-linear, klaster, maupun outlier langsung terlihat.",
            ),
            QuizQuestion(
                question="Jika korelasi antara variabel A dan B adalah r = 0,88, kesimpulan mana yang PALING TEPAT?",
                options=[
                    "Variabel A pasti menyebabkan kenaikan variabel B",
                    "Variabel B pasti menyebabkan kenaikan variabel A",
                    "Terdapat hubungan linear positif yang kuat antara A dan B, namun belum membuktikan sebab-akibat",
                    "Tidak ada hubungan berarti antara A dan B",
                ],
                correct_index=2,
                explanation="Korelasi mengukur keterkaitan arah dan kekuatan hubungan linear, bukan hubungan sebab-akibat (causation).",
            ),
        ],
        lab_key="lab_m4",
    ),
    ModuleSpec(
        id="modul-05",
        number=5,
        title="Modul 5: Visualisasi Data & Data Storytelling",
        short_title="5. Visualisasi & Storytelling",
        level="Menengah",
        duration_min=35,
        xp_reward=140,
        icon="📊",
        summary="Memilih jenis grafik yang tepat sesuai tujuan komunikasi, menghindari visualisasi menyesatkan, serta merancang narasi bisnis dengan prinsip Data Storytelling.",
        objectives=[
            "Memilih grafik yang tepat untuk Perbandingan, Tren Waktu, Distribusi, Komposisi, dan Hubungan.",
            "Menerapkan prinsip desain bersih: rasio data-ink tinggi, judul berbasis insight, dan warna bermakna.",
            "Menghindari kesalahan umum seperti pie chart terlalu banyak irisan atau sumbu Y terpotong pada bar chart.",
            "Menyusun narasi 3 babak: Konteks → Temuan Utama → Rekomendasi Aksi.",
        ],
        sections=[
            LessonSection(
                title="5.1 Panduan Memilih Grafik yang Tepat",
                body=(
                    "| Tujuan Komunikasi | Grafik Rekomendasi | Hindari |\n"
                    "|---|---|---|\n"
                    "| **Perbandingan kategori** | Bar Chart / Horizontal Bar | Pie Chart > 5 kategori |\n"
                    "| **Tren dari waktu ke waktu** | Line Chart / Area Chart | Bar chart dengan terlalu banyak tanggal |\n"
                    "| **Distribusi 1 variabel** | Histogram / Box Plot / Violin | Line chart acak |\n"
                    "| **Hubungan 2 variabel** | Scatter Plot / Bubble Chart | Dual-axis yang skalanya menipu |\n"
                    "| **Komposisi / hierarki** | Stacked Bar / Treemap / Sunburst | 3D Pie Chart |"
                ),
            ),
            LessonSection(
                title="5.2 Judul Deskriptif vs Judul Berbasis Insight",
                body=(
                    "Banyak analis pemula menulis judul grafik yang terlalu pasif. Ubah judul Anda agar audiens langsung menangkap pesan utamanya dalam 3 detik:\n\n"
                    "- ❌ *Kurang kuat*: `Grafik Penjualan per Channel Tahun 2025`\n"
                    "- ✅ *Berbasis insight*: `Mobile App Menyumbang 42% Pendapatan, Melampaui Semua Channel Lain`\n\n"
                    "Gunakan **warna aksen** untuk menyorot kategori yang paling penting, dan biarkan elemen lain bernuansa netral."
                ),
                code_example=(
                    "import plotly.express as px\n\n"
                    "fig = px.bar(\n"
                    "    ringkasan, x='kota', y='pendapatan', color='kota',\n"
                    "    title='Jakarta Memimpin Pendapatan E-Commerce 2025'\n"
                    ")\n"
                    "fig.update_layout(showlegend=False, yaxis_title='Total Pendapatan (Rp)')"
                ),
                tip="Untuk Bar Chart, sumbu Y **harus selalu dimulai dari 0** agar perbandingan panjang batang tidak menipu mata pembaca!",
            ),
        ],
        challenge_title="Membuat Grafik Tren Bulanan & Highlight Insight",
        challenge_prompt=(
            "Buka Visualisasi Studio di Lab Modul 5. Buat **Line Chart** dengan sumbu X = `bulan`, "
            "sumbu Y = `pendapatan` (agregasi `sum`), lalu tuliskan judul berbasis insight yang menjelaskan pola tren yang Anda lihat."
        ),
        challenge_hint="Pilih jenis grafik 'Line Chart', sumbu X 'bulan', sumbu Y 'pendapatan', agregasi 'sum', lalu isi kolom Judul Kustom.",
        challenge_solution="Line chart agregasi bulanan memperlihatkan fluktuasi pendapatan per bulan sepanjang 2025 sehingga bulan puncak (peak season) dan bulan terendah langsung terlihat jelas.",
        quiz=[
            QuizQuestion(
                question="Anda ingin membandingkan total penjualan di 12 kota berbeda. Jenis grafik mana yang PALING mudah dibaca?",
                options=[
                    "3D Pie Chart",
                    "Horizontal Bar Chart terurut dari terbesar ke terkecil",
                    "Line Chart",
                    "Scatter Plot",
                ],
                correct_index=1,
                explanation="Horizontal Bar Chart yang diurutkan memudahkan pembaca membandingkan panjang batang dan membaca label 12 nama kota tanpa miring.",
            ),
            QuizQuestion(
                question="Mengapa memotong sumbu Y (tidak mulai dari 0) pada Bar Chart dianggap menyesatkan?",
                options=[
                    "Membuat ukuran file grafik lebih besar",
                    "Melebih-lebihkan perbedaan visual antar batang dibanding proporsi aslinya",
                    "Membuat warna grafik menjadi pudar",
                    "Tidak didukung oleh Plotly",
                ],
                correct_index=1,
                explanation="Mata manusia menilai Bar Chart dari perbandingan panjang batangnya; jika tidak mulai dari 0, selisih 2% bisa tampak seolah 3 kali lipat.",
            ),
            QuizQuestion(
                question="Manakah contoh judul grafik berbasis insight (storytelling) yang paling baik?",
                options=[
                    "Data Profit per Kategori",
                    "Grafik 1.2: Profit",
                    "Kategori Elektronik Menghasilkan Profit Tertinggi Meski Volume Transaksi Lebih Kecil",
                    "Analisis Menggunakan Python Plotly",
                ],
                correct_index=2,
                explanation="Judul berbasis insight langsung menyampaikan temuan utama kepada audiens bisnis tanpa memaksa mereka menebak sendiri.",
            ),
        ],
        lab_key="lab_m5",
    ),
    ModuleSpec(
        id="modul-06",
        number=6,
        title="Modul 6: SQL untuk Data Analisis (Live SQL Sandbox)",
        short_title="6. SQL Data Analisis",
        level="Menengah",
        duration_min=45,
        xp_reward=160,
        icon="🗄️",
        summary="Menguasai bahasa wajib setiap Data Analyst: SELECT, WHERE, GROUP BY, HAVING, ORDER BY, JOIN antar tabel, CTE (WITH), dan fungsi agregasi langsung di database SQLite interaktif.",
        objectives=[
            "Menulis query dasar SELECT, WHERE, ORDER BY, dan LIMIT.",
            "Melakukan agregasi dengan GROUP BY dan menyaring hasil agregasi menggunakan HAVING.",
            "Menggabungkan dua tabel relasional menggunakan INNER JOIN / LEFT JOIN.",
            "Menyusun query kompleks secara rapi menggunakan CTE (`WITH`) dan `CASE WHEN`.",
        ],
        sections=[
            LessonSection(
                title="6.1 Urutan Eksekusi Query SQL",
                body=(
                    "Kita menulis SQL dengan urutan `SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT`, "
                    "tetapi database **menjalankannya** dengan urutan:\n"
                    "1. `FROM` & `JOIN` (ambil tabel sumber)\n"
                    "2. `WHERE` (saring baris mentah)\n"
                    "3. `GROUP BY` (kelompokkan baris)\n"
                    "4. `HAVING` (saring hasil kelompok/agregasi)\n"
                    "5. `SELECT` (pilih kolom & hitung ekspresi)\n"
                    "6. `ORDER BY` (urutkan hasil)\n"
                    "7. `LIMIT` (batasi jumlah baris yang ditampilkan)"
                ),
                code_example=(
                    "SELECT\n"
                    "    kota,\n"
                    "    COUNT(*) AS jumlah_order,\n"
                    "    SUM(pendapatan) AS total_pendapatan,\n"
                    "    ROUND(AVG(rating_pelanggan), 2) AS rata_rating\n"
                    "FROM penjualan\n"
                    "WHERE diskon_persen >= 10\n"
                    "GROUP BY kota\n"
                    "HAVING COUNT(*) >= 10\n"
                    "ORDER BY total_pendapatan DESC;"
                ),
                code_lang="sql",
                tip="Ingat perbedaan emas: `WHERE` menyaring baris **sebelum** dikelompokkan, sedangkan `HAVING` menyaring hasil **setelah** `GROUP BY`.",
            ),
            LessonSection(
                title="6.2 Menggabungkan Tabel dengan JOIN & CTE",
                body=(
                    "Dalam database perusahaan, data transaksi dan detail segmen pelanggan disimpan di tabel terpisah agar tidak boros ruang (*normalisasi*). "
                    "Kita menggunakan `JOIN` untuk menyatukannya berdasarkan kolom kunci (*key*), dan `WITH` (CTE) untuk memecah query panjang agar mudah dibaca."
                ),
                code_example=(
                    "WITH ringkas AS (\n"
                    "    SELECT\n"
                    "        p.segmen_pelanggan,\n"
                    "        COUNT(*) AS total_transaksi,\n"
                    "        SUM(p.pendapatan) AS total_pendapatan\n"
                    "    FROM penjualan p\n"
                    "    GROUP BY p.segmen_pelanggan\n"
                    ")\n"
                    "SELECT\n"
                    "    r.segmen_pelanggan,\n"
                    "    s.prioritas_layanan,\n"
                    "    s.cashback_persen,\n"
                    "    r.total_transaksi,\n"
                    "    r.total_pendapatan\n"
                    "FROM ringkas r\n"
                    "JOIN segmen_info s ON r.segmen_pelanggan = s.segmen_pelanggan\n"
                    "ORDER BY r.total_pendapatan DESC;"
                ),
                code_lang="sql",
            ),
        ],
        challenge_title="Misi SQL: Top 3 Kota dengan Total Profit Tertinggi",
        challenge_prompt=(
            "Di Live SQL Sandbox Modul 6, tulis query SQL terhadap tabel `penjualan` untuk menampilkan "
            "`kota` dan `SUM(profit) AS total_profit`, diurutkan dari profit terbesar, dan batasi hanya 3 kota teratas (`LIMIT 3`)."
        ),
        challenge_hint="Gunakan SELECT kota, SUM(profit) AS total_profit FROM penjualan GROUP BY kota ORDER BY total_profit DESC LIMIT 3;",
        challenge_solution=(
            "SELECT kota, SUM(profit) AS total_profit\n"
            "FROM penjualan\n"
            "GROUP BY kota\n"
            "ORDER BY total_profit DESC\n"
            "LIMIT 3;"
        ),
        quiz=[
            QuizQuestion(
                question="Klausa SQL mana yang digunakan untuk menyaring hasil agregasi (misalnya hanya menampilkan kota dengan SUM(pendapatan) > 50.000.000)?",
                options=["WHERE", "HAVING", "ORDER BY", "DISTINCT"],
                correct_index=1,
                explanation="`HAVING` digunakan untuk memfilter hasil fungsi agregasi setelah `GROUP BY`, sedangkan `WHERE` memfilter baris mentah sebelum agregasi.",
            ),
            QuizQuestion(
                question="Apa fungsi `LEFT JOIN` antara tabel A (kiri) dan tabel B (kanan)?",
                options=[
                    "Hanya mengambil baris yang cocok di kedua tabel",
                    "Mengambil semua baris dari tabel A, dan mencocokkan data dari tabel B (NULL jika tidak ada pasangan)",
                    "Menghapus baris duplikat dari tabel A",
                    "Menggabungkan tabel secara vertikal ke bawah",
                ],
                correct_index=1,
                explanation="LEFT JOIN mempertahankan seluruh baris tabel kiri dan mengisi NULL untuk kolom tabel kanan yang tidak memiliki pasangan.",
            ),
            QuizQuestion(
                question="Apa kepanjangan dan fungsi utama CTE (`WITH nama_cte AS (...)`) dalam SQL?",
                options=[
                    "Common Table Expression — membuat tabel sementara bernama agar query kompleks lebih rapi dan terstruktur",
                    "Create Table Engine — membuat database baru di server",
                    "Column Type Editor — mengubah tipe data permanen di tabel",
                    "Cascade Trigger Event — menghapus tabel otomatis",
                ],
                correct_index=0,
                explanation="CTE (Common Table Expression) menyederhanakan query bertingkat agar jauh lebih mudah dibaca, diuji, dan dipelihara.",
            ),
        ],
        lab_key="lab_m6",
    ),
    ModuleSpec(
        id="modul-07",
        number=7,
        title="Modul 7: Statistik Inferensial, Uji Hipotesis & A/B Testing",
        short_title="7. Uji Hipotesis & A/B Test",
        level="Lanjutan",
        duration_min=45,
        xp_reward=170,
        icon="🧪",
        summary="Mengambil keputusan di bawah ketidakpastian: populasi vs sampel, hipotesis nol ($H_0$), p-value, tingkat signifikansi ($\\alpha$), uji t-test & chi-square, serta studi kasus A/B Testing produk.",
        objectives=[
            "Merumuskan Hipotesis Nol ($H_0$) dan Hipotesis Alternatif ($H_1$) untuk eksperimen bisnis.",
            "Menafsirkan p-value dan tingkat signifikansi ($\\alpha = 0.05$) secara akurat.",
            "Memilih uji statistik yang tepat: Two-Sample t-test (rata-rata) vs Chi-Square / Z-test (proporsi/konversi).",
            "Membedakan signifikansi statistik vs signifikansi praktis (dampak bisnis).",
        ],
        sections=[
            LessonSection(
                title="7.1 Logika Uji Hipotesis & P-Value",
                body=(
                    "Misalkan tim produk meluncurkan desain halaman checkout baru (Grup B) dan melihat konversinya 15,6%, "
                    "lebih tinggi dari desain lama (Grup A) sebesar 11,8%. Apakah kenaikan ini **nyata**, atau hanya **kebetulan acak**?\n\n"
                    "Di sinilah kita menggunakan **Uji Hipotesis**:\n"
                    "- **$H_0$ (Hipotesis Nol)**: Tidak ada perbedaan nyata antara Grup A dan Grup B.\n"
                    "- **$H_1$ (Hipotesis Alternatif)**: Ada perbedaan nyata antara Grup A dan Grup B.\n"
                    "- **p-value**: Probabilitas mengamati perbedaan sebesar ini (atau lebih ekstrem) *seandainya $H_0$ benar*.\n"
                    "- **Aturan Keputusan**: Jika $\\text{p-value} < \\alpha$ (umumnya $\\alpha = 0.05$), kita **Menolak $H_0$** → hasil signifikan secara statistik."
                ),
                code_example=(
                    "from scipy import stats\n\n"
                    "# Contoh uji Chi-Square untuk rasio konversi A/B Test\n"
                    "contingency = pd.crosstab(df['grup'], df['konversi'])\n"
                    "chi2, p_value, dof, expected = stats.chi2_contingency(contingency)\n"
                    "print(f'Chi2 = {chi2:.3f}, p-value = {p_value:.4f}')"
                ),
                tip="p-value < 0.05 TIDAK berarti 'peluang H0 benar kurang dari 5%'. Artinya: jika sebenarnya tidak ada efek, peluang muncul data seekstrem ini secara acak kurang dari 5%.",
            ),
            LessonSection(
                title="7.2 Memilih Uji Statistik & Signifikansi Praktis",
                body=(
                    "| Metrik yang Diuji | Uji Statistik Umum |\n"
                    "|---|---|\n"
                    "| Rasio Konversi / Proporsi (Ya vs Tidak) | **Chi-Square Test** atau **Two-Proportion Z-Test** |\n"
                    "| Rata-rata 2 grup (misal: nilai belanja, durasi) | **Welch's Two-Sample t-test** |\n"
                    "| Hubungan 2 variabel numerik | **Pearson / Spearman Correlation Test** |\n\n"
                    "**Signifikansi Statistik ≠ Signifikansi Praktis**: Dengan 1 juta pengguna, kenaikan konversi 0,05% bisa menghasilkan p-value < 0.01, "
                    "tetapi belum tentu sepadan dengan biaya pengembangan fiturnya. Selalu hitung dampak finansialnya!"
                ),
            ),
        ],
        challenge_title="Mengambil Keputusan Go / No-Go dari Hasil A/B Testing",
        challenge_prompt=(
            "Buka Lab A/B Testing Modul 7. Jalankan uji Chi-Square pada metrik `konversi` dan Welch's t-test pada `durasi_detik` "
            "dengan tingkat signifikansi $\\alpha = 0.05$. Apakah desain checkout baru layak dirilis ke 100% pengguna?"
        ),
        challenge_hint="Cek nilai p-value dan arah perubahan (lift konversi serta perubahan durasi checkout) di Lab Modul 7.",
        challenge_solution=(
            "Jika p-value < 0.05 pada rasio konversi (Grup B lebih tinggi secara signifikan) dan durasi checkout Grup B lebih cepat secara signifikan, "
            "maka keputusan bisnisnya adalah **GO (Rilis Desain Baru)** dengan tetap memantau metrik guardrail (error rate & nilai transaksi)."
        ),
        quiz=[
            QuizQuestion(
                question="Jika hasil A/B test menghasilkan p-value = 0.018 dengan batas signifikansi α = 0.05, apa keputusan statistiknya?",
                options=[
                    "Gagal menolak H0 (tidak signifikan)",
                    "Menolak H0 (terdapat perbedaan signifikan secara statistik)",
                    "Data harus dihapus",
                    "Eksperimen pasti salah",
                ],
                correct_index=1,
                explanation="Karena p-value (0.018) < α (0.05), bukti cukup kuat untuk menolak H0 dan menyimpulkan perbedaan signifikan secara statistik.",
            ),
            QuizQuestion(
                question="Uji statistik mana yang paling tepat untuk membandingkan rata-rata nilai transaksi (numerik kontinu) antara Grup A dan Grup B?",
                options=[
                    "Welch's Two-Sample t-test",
                    "Chi-Square Test of Independence",
                    "Modus Test",
                    "Pie Chart Comparison",
                ],
                correct_index=0,
                explanation="Welch's t-test membandingkan rata-rata dua kelompok numerik independen tanpa harus mengasumsikan varians kedua kelompok identik.",
            ),
            QuizQuestion(
                question="Sebuah eksperimen menghasilkan kenaikan klik 0,02% dengan p-value = 0,001 (karena sampel sangat besar), namun biaya server naik Rp 200 juta/bulan. Apa kesimpulan terbaik?",
                options=[
                    "Langsung rilis karena p-value < 0,05",
                    "Signifikan secara statistik, tetapi tidak signifikan secara praktis/bisnis → jangan rilis begitu saja",
                    "Naikkan α menjadi 0,20",
                    "Ubah rumus p-value",
                ],
                correct_index=1,
                explanation="Data Analyst harus selalu memadukan signifikansi statistik dengan dampak bisnis (signifikansi praktis & ROI).",
            ),
        ],
        lab_key="lab_m7",
    ),
    ModuleSpec(
        id="modul-08",
        number=8,
        title="Modul 8: Analisis Prediktif (Regresi) & Capstone Portofolio",
        short_title="8. Prediktif & Capstone",
        level="Lanjutan",
        duration_min=50,
        xp_reward=200,
        icon="🚀",
        summary="Membangun model regresi linear sederhana & berganda, mengevaluasi performa model ($R^2$, RMSE, MAE), serta menyelesaikan Capstone Project lengkap yang dapat diekspor sebagai laporan portofolio.",
        objectives=[
            "Memahami konsep Regresi Linear ($\\hat{y} = \\beta_0 + \\beta_1 x_1 + \\dots + \\beta_k x_k$) untuk prediksi & penjelasan faktor.",
            "Menafsirkan koefisien regresi, $R^2$ (koefisien determinasi), RMSE, dan plot residual.",
            "Melakukan analisis menyeluruh end-to-end pada dataset bawaan atau CSV unggahan sendiri.",
            "Menyusun dan mengunduh Laporan Analisis Eksekutif (Markdown) untuk portofolio GitHub/LinkedIn.",
        ],
        sections=[
            LessonSection(
                title="8.1 Pengantar Regresi Linear untuk Analis Data",
                body=(
                    "Regresi linear mencari garis terbaik yang memetakan hubungan antara satu atau lebih variabel prediktor ($X$) terhadap target numerik ($Y$):\n\n"
                    "$$\\hat{y} = \\beta_0 + \\beta_1 x_1 + \\beta_2 x_2 + \\dots + \\beta_k x_k$$\n\n"
                    "- **Intercept ($\\beta_0$)**: nilai prediksi dasar saat semua $X = 0$.\n"
                    "- **Koefisien ($\\beta_i$)**: rata-rata perubahan $Y$ untuk setiap kenaikan 1 satuan $x_i$ (dengan variabel lain tetap).\n"
                    "- **$R^2$ (R-squared)**: proporsi variasi $Y$ yang berhasil dijelaskan oleh model (0% – 100%).\n"
                    "- **MAE & RMSE**: rata-rata besar kesalahan prediksi dalam satuan asli $Y$ (semakin kecil semakin akurat)."
                ),
                code_example=(
                    "import numpy as np\n\n"
                    "# Regresi Linear OLS dengan NumPy\n"
                    "X = np.column_stack([np.ones(len(df)), df['pengalaman_tahun'], df['skor_kinerja']])\n"
                    "y = df['gaji_bulanan_idr'].values\n"
                    "beta, *_ = np.linalg.lstsq(X, y, rcond=None)\n"
                    "y_pred = X @ beta\n"
                    "r2 = 1 - np.sum((y - y_pred)**2) / np.sum((y - y.mean())**2)"
                ),
                tip="Jangan tertipu $R^2$ tinggi pada data latih saja! Selalu evaluasi pada data uji (train/test split) dan periksa plot residual agar model tidak *overfitting*.",
            ),
            LessonSection(
                title="8.2 Checklist Portofolio Data Analyst Siap Kerja",
                body=(
                    "Untuk memamerkan kemampuan Anda di GitHub atau melamar kerja, pastikan setiap proyek portofolio memuat:\n"
                    "1. **Konteks & Pertanyaan Bisnis** yang jelas (bukan sekadar 'analisis dataset X').\n"
                    "2. **Ringkasan Pembersihan Data** (masalah apa yang ditemukan dan bagaimana ditangani).\n"
                    "3. **3–5 Visualisasi Utama** dengan judul berbasis insight.\n"
                    "4. **Temuan Kunci Kuantitatif** (angka nyata, persentase, perbandingan).\n"
                    "5. **Rekomendasi Bisnis Konkret** yang bisa dieksekusi oleh tim terkait."
                ),
            ),
        ],
        challenge_title="Capstone Project: Menyusun Laporan Analisis Eksekutif",
        challenge_prompt=(
            "Di Lab Modul 8, uji model regresi gaji pada dataset HR (atau unggah dataset CSV milik Anda sendiri di mode Capstone), "
            "lalu lengkapi Ringkasan Eksekutif & Rekomendasi dan unduh laporan portofolio `.md` Anda!"
        ),
        challenge_hint="Gunakan tab 'Capstone & Generator Laporan' di Lab Modul 8 untuk mengeksplorasi data dan mengunduh file Markdown siap upload ke GitHub.",
        challenge_solution="Model regresi dengan prediktor `pengalaman_tahun`, `skor_kinerja`, dan `jam_pelatihan_per_tahun` menjelaskan sebagian besar variasi gaji dan dapat dipakai sebagai simulasi kompensasi yang objektif.",
        quiz=[
            QuizQuestion(
                question="Jika sebuah model regresi prediksi gaji memiliki nilai R² = 0,78 pada data uji, apa artinya?",
                options=[
                    "Model salah 78% dari waktu",
                    "78% variasi pada variabel gaji berhasil dijelaskan oleh variabel-variabel prediktor dalam model",
                    "Gaji rata-rata adalah Rp 78 juta",
                    "Terdapat 78 outlier dalam dataset",
                ],
                correct_index=1,
                explanation="R² (koefisien determinasi) menunjukkan proporsi varians target Y yang dapat dijelaskan oleh model regresi.",
            ),
            QuizQuestion(
                question="Mengapa kita membagi data menjadi Train Set dan Test Set saat membangun model prediktif?",
                options=[
                    "Agar kode berjalan lebih lambat",
                    "Untuk mengukur kemampuan generalisasi model pada data baru dan mencegah overfitting",
                    "Untuk menghapus nilai kosong",
                    "Karena regresi hanya bekerja pada 50 baris data",
                ],
                correct_index=1,
                explanation="Evaluasi pada Test Set memastikan model benar-benar belajar pola umum, bukan sekadar menghafal data latih (overfitting).",
            ),
            QuizQuestion(
                question="Komponen apa yang PALING membedakan proyek portofolio Data Analyst yang menonjol di mata rekruter?",
                options=[
                    "Jumlah baris kode paling panjang",
                    "Pertanyaan bisnis yang jelas, visualisasi bersih berbasis insight, dan rekomendasi aksi yang terukur",
                    "Menggunakan warna grafik sebanyak mungkin",
                    "Menampilkan seluruh tabel mentah tanpa ringkasan",
                ],
                correct_index=1,
                explanation="Rekruter dan manajer bisnis menilai kemampuan menerjemahkan data menjadi insight dan keputusan bisnis yang berdampak.",
            ),
        ],
        lab_key="lab_m8",
    ),
]


def get_module_by_id(module_id: str) -> ModuleSpec:
    for mod in CURRICULUM:
        if mod.id == module_id:
            return mod
    return CURRICULUM[0]


def get_total_possible_xp() -> int:
    return sum(m.xp_reward for m in CURRICULUM)
