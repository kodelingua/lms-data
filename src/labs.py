"""Lab interaktif untuk seluruh 8 modul Data Analisis LMS."""

from __future__ import annotations

import sqlite3
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats
import streamlit as st

from src.datasets import (
    dataframe_to_csv_bytes,
    get_ab_test_dataset,
    get_dirty_dataset,
    get_ecommerce_dataset,
    get_hr_dataset,
    get_sql_customers_table,
)
from src.progress import mark_lab_completed


def _lab_done_button(module_id: str, label: str = "✅ Tandai Lab Selesai (+30 XP)") -> None:
    st.divider()
    if st.button(label, key=f"complete_lab_{module_id}", type="primary"):
        mark_lab_completed(module_id)
        st.success("Mantap! Lab interaktif tercatat selesai dan +30 XP ditambahkan.")


# ---------------------------------------------------------------------------
# MODUL 1 LAB: KPI & Business Question Simulator
# ---------------------------------------------------------------------------
def render_lab_m1() -> None:
    st.subheader("🧭 Lab 1: Eksplorasi KPI Bisnis & Pemetaan Pertanyaan")
    st.write(
        "Ubah filter segmen bisnis di bawah ini untuk melihat bagaimana pertanyaan bisnis "
        "diterjemahkan menjadi metrik KPI nyata dari dataset **E-Commerce Indonesia**."
    )
    df = get_ecommerce_dataset()

    c1, c2 = st.columns(2)
    kota_sel = c1.multiselect("Filter Kota", sorted(df["kota"].unique()), default=sorted(df["kota"].unique()))
    kat_sel = c2.multiselect("Filter Kategori", sorted(df["kategori"].unique()), default=sorted(df["kategori"].unique()))

    filtered = df[df["kota"].isin(kota_sel) & df["kategori"].isin(kat_sel)]
    if filtered.empty:
        st.warning("Pilih minimal 1 kota dan 1 kategori untuk menghitung KPI.")
        return

    total_rev = filtered["pendapatan"].sum()
    total_profit = filtered["profit"].sum()
    aov = filtered["pendapatan"].mean()
    margin = (total_profit / total_rev * 100) if total_rev else 0.0

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Transaksi", f"{len(filtered):,}")
    m2.metric("Total Pendapatan", f"Rp {total_rev/1e6:,.1f} Jt")
    m3.metric("Average Order Value (AOV)", f"Rp {aov:,.0f}")
    m4.metric("Profit Margin", f"{margin:.1f}%")

    st.markdown("#### 🔍 Simulasi Jenis Pertanyaan Analitik")
    q_type = st.radio(
        "Pilih jenis analitik untuk melihat contoh output dari data yang sedang difilter:",
        ["Deskriptif (Apa yang terjadi?)", "Diagnostik (Mengapa terjadi?)", "Preskriptif (Saran aksi)"],
        horizontal=True,
    )
    if q_type.startswith("Deskriptif"):
        top_cat = filtered.groupby("kategori")["pendapatan"].sum().sort_values(ascending=False)
        st.info(
            f"**Temuan Deskriptif:** Dari {len(filtered)} transaksi, kategori penyumbang pendapatan terbesar adalah "
            f"**{top_cat.index[0]}** dengan total **Rp {top_cat.iloc[0]:,.0f}**."
        )
    elif q_type.startswith("Diagnostik"):
        by_disc = filtered.groupby("diskon_persen", as_index=False).agg(
            rata_profit=("profit", "mean"), jumlah_order=("order_id", "count")
        )
        fig = px.bar(
            by_disc,
            x="diskon_persen",
            y="rata_profit",
            text="jumlah_order",
            title="Diagnostik: Dampak Besaran Diskon (%) terhadap Rata-rata Profit",
            labels={"diskon_persen": "Diskon (%)", "rata_profit": "Rata-rata Profit (Rp)"},
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        channel_perf = filtered.groupby("channel")["profit"].sum().sort_values(ascending=False)
        st.success(
            f"**Rekomendasi Preskriptif:** Fokuskan optimasi kampanye pada channel **{channel_perf.index[0]}** "
            f"(kontribusi profit tertinggi: Rp {channel_perf.iloc[0]:,.0f}) sambil meninjau kembali promo diskon > 15% agar margin tetap sehat."
        )

    _lab_done_button("modul-01")


# ---------------------------------------------------------------------------
# MODUL 2 LAB: Interactive Pandas Explorer + Live Code Generator
# ---------------------------------------------------------------------------
def render_lab_m2() -> None:
    st.subheader("🐼 Lab 2: Pandas Explorer + Generator Kode Otomatis")
    st.write(
        "Eksplorasi dataset dengan filter & `groupby`, lalu pelajari **kode Python Pandas asli** "
        "yang otomatis tercipta dari setiap aksi yang Anda pilih."
    )
    df = get_ecommerce_dataset()

    with st.expander("1. Inspeksi Struktur Data (`df.info` & `df.describe`)", expanded=False):
        col_info = pd.DataFrame(
            {
                "Kolom": df.columns,
                "Tipe Data": df.dtypes.astype(str).values,
                "Non-Null": df.notna().sum().values,
                "Nilai Unik": df.nunique().values,
            }
        )
        st.dataframe(col_info, use_container_width=True, hide_index=True)

    st.markdown("#### 2. Filter Baris & Pilih Kolom")
    c1, c2, c3 = st.columns(3)
    channel_opt = c1.selectbox("Filter Channel", ["Semua"] + sorted(df["channel"].unique().tolist()))
    kota_opt = c2.selectbox("Filter Kota", ["Semua"] + sorted(df["kota"].unique().tolist()))
    min_disc = c3.slider("Minimal Diskon (%)", 0, 20, 0, step=5)

    filtered = df.copy()
    code_lines = ["import pandas as pd", "df = pd.read_csv('penjualan_ecommerce.csv')", "result = df.copy()"]

    if channel_opt != "Semua":
        filtered = filtered[filtered["channel"] == channel_opt]
        code_lines.append(f"result = result[result['channel'] == '{channel_opt}']")
    if kota_opt != "Semua":
        filtered = filtered[filtered["kota"] == kota_opt]
        code_lines.append(f"result = result[result['kota'] == '{kota_opt}']")
    if min_disc > 0:
        filtered = filtered[filtered["diskon_persen"] >= min_disc]
        code_lines.append(f"result = result[result['diskon_persen'] >= {min_disc}]")

    st.markdown("#### 3. Agregasi dengan `groupby()`")
    use_groupby = st.checkbox("Aktifkan GroupBy (Ringkasan Tabel)", value=True)
    if use_groupby:
        g1, g2, g3 = st.columns(3)
        group_col = g1.selectbox("Kelompokkan berdasarkan", ["kategori", "kota", "channel", "segmen_pelanggan", "bulan"])
        metric_col = g2.selectbox("Kolom Metrik", ["pendapatan", "profit", "jumlah_item", "rating_pelanggan", "lama_kirim_hari"])
        agg_func = g3.selectbox("Fungsi Agregasi", ["sum", "mean", "median", "count", "max"])

        if filtered.empty:
            st.warning("Tidak ada baris yang cocok dengan filter saat ini.")
            out_df = filtered
        else:
            out_df = (
                filtered.groupby(group_col, as_index=False)[metric_col]
                .agg(agg_func)
                .sort_values(metric_col, ascending=False)
                .reset_index(drop=True)
            )
            code_lines.append(
                f"summary = (\n    result.groupby('{group_col}', as_index=False)['{metric_col}']\n"
                f"          .agg('{agg_func}')\n          .sort_values('{metric_col}', ascending=False)\n)"
            )
            st.dataframe(out_df, use_container_width=True, hide_index=True)
    else:
        sort_col = st.selectbox("Urutkan berdasarkan", ["tanggal", "pendapatan", "profit", "rating_pelanggan"])
        out_df = filtered.sort_values(sort_col, ascending=False).head(25)
        code_lines.append(f"result = result.sort_values('{sort_col}', ascending=False).head(25)")
        st.dataframe(out_df, use_container_width=True, hide_index=True)

    st.markdown("#### 💻 Kode Python Pandas yang Dihasilkan")
    st.code("\n".join(code_lines), language="python")

    _lab_done_button("modul-02")


# ---------------------------------------------------------------------------
# MODUL 3 LAB: Data Cleaning Workbench
# ---------------------------------------------------------------------------
def _quality_score(df: pd.DataFrame) -> tuple[float, dict]:
    n_rows = len(df)
    dup_count = int(df.duplicated().sum())
    missing_cells = int(df.isna().sum().sum())
    messy_city = int(
        df["kota"].dropna().apply(lambda x: x != x.strip().title()).sum()
    )
    invalid_vals = int(
        (df["total_belanja"].dropna() <= 0).sum()
        + ((df["usia_pelanggan"].dropna() < 15) | (df["usia_pelanggan"].dropna() > 95)).sum()
    )

    # Outlier check on positive total_belanja
    valid_spend = df["total_belanja"].dropna()
    if len(valid_spend) > 4:
        q1, q3 = valid_spend.quantile(0.25), valid_spend.quantile(0.75)
        iqr = q3 - q1
        outliers = int(((valid_spend < q1 - 1.5 * iqr) | (valid_spend > q3 + 1.5 * iqr)).sum())
    else:
        outliers = 0

    penalties = (
        min(25, dup_count * 4)
        + min(25, missing_cells * 1.5)
        + min(20, messy_city * 0.5)
        + min(15, invalid_vals * 5)
        + min(15, outliers * 4)
    )
    score = max(0.0, round(100.0 - penalties, 1))
    details = {
        "rows": n_rows,
        "duplicates": dup_count,
        "missing": missing_cells,
        "messy_city": messy_city,
        "invalid_vals": invalid_vals,
        "outliers": outliers,
    }
    return score, details


def render_lab_m3() -> None:
    st.subheader("🧹 Lab 3: Data Cleaning Workbench (`data_kotor.csv`)")
    raw_df = get_dirty_dataset()
    raw_score, raw_det = _quality_score(raw_df)

    st.markdown("#### 1. Panel Kontrol Pembersihan")
    c1, c2 = st.columns(2)
    step_dup = c1.checkbox("1️⃣ Hapus baris duplikat (`drop_duplicates`)", value=False)
    step_text = c1.checkbox("2️⃣ Standarisasi teks kota (`strip().title()`)", value=False)
    step_invalid = c2.checkbox("3️⃣ Hapus nilai tidak valid (belanja ≤ 0, usia < 15 atau > 95)", value=False)
    step_outlier = c2.checkbox("4️⃣ Buang outlier `total_belanja` dengan metode IQR", value=False)
    missing_strategy = st.selectbox(
        "5️⃣ Strategi Missing Values (`NaN`)",
        ["Biarkan apa adanya", "Hapus baris yang punya NaN (dropna)", "Imputasi Median (numerik) & Modus (teks)"],
    )

    clean_df = raw_df.copy()
    script = ["df = pd.read_csv('data_kotor.csv')"]

    if step_dup:
        clean_df = clean_df.drop_duplicates()
        script.append("df = df.drop_duplicates()")
    if step_text:
        clean_df["kota"] = clean_df["kota"].apply(lambda x: x.strip().title() if isinstance(x, str) else x)
        script.append("df['kota'] = df['kota'].str.strip().str.title()")
    if step_invalid:
        clean_df = clean_df[
            (clean_df["total_belanja"].isna() | (clean_df["total_belanja"] > 0))
            & (clean_df["usia_pelanggan"].isna() | clean_df["usia_pelanggan"].between(15, 95))
        ]
        script.append("df = df[(df['total_belanja'] > 0) & (df['usia_pelanggan'].between(15, 95))]")
    if step_outlier:
        q1 = clean_df["total_belanja"].quantile(0.25)
        q3 = clean_df["total_belanja"].quantile(0.75)
        iqr = q3 - q1
        lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        clean_df = clean_df[clean_df["total_belanja"].isna() | clean_df["total_belanja"].between(lo, hi)]
        script.append(
            "q1, q3 = df['total_belanja'].quantile([0.25, 0.75])\n"
            "iqr = q3 - q1\n"
            "df = df[df['total_belanja'].between(q1 - 1.5*iqr, q3 + 1.5*iqr)]"
        )
    if missing_strategy == "Hapus baris yang punya NaN (dropna)":
        clean_df = clean_df.dropna()
        script.append("df = df.dropna()")
    elif missing_strategy == "Imputasi Median (numerik) & Modus (teks)":
        for col in ["usia_pelanggan", "total_belanja", "skor_kepuasan"]:
            clean_df[col] = clean_df[col].fillna(clean_df[col].median())
        if not clean_df["kota"].dropna().empty:
            clean_df["kota"] = clean_df["kota"].fillna(clean_df["kota"].mode()[0])
        script.append(
            "for col in ['usia_pelanggan', 'total_belanja', 'skor_kepuasan']:\n"
            "    df[col] = df[col].fillna(df[col].median())\n"
            "df['kota'] = df['kota'].fillna(df['kota'].mode()[0])"
        )

    clean_score, clean_det = _quality_score(clean_df)

    st.markdown("#### 2. Perbandingan Kualitas Data: Sebelum vs Sesudah")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Skor Kualitas Data", f"{clean_score}%", delta=f"{clean_score - raw_score:+.1f}%")
    k2.metric("Duplikat", clean_det["duplicates"], delta=clean_det["duplicates"] - raw_det["duplicates"], delta_color="inverse")
    k3.metric("Sel Missing (NaN)", clean_det["missing"], delta=clean_det["missing"] - raw_det["missing"], delta_color="inverse")
    k4.metric("Outlier & Tidak Valid", clean_det["outliers"] + clean_det["invalid_vals"], delta=(clean_det["outliers"] + clean_det["invalid_vals"]) - (raw_det["outliers"] + raw_det["invalid_vals"]), delta_color="inverse")

    b1, b2 = st.columns(2)
    b1.info(
        f"**Rata-rata `total_belanja` SEBELUM:** Rp {raw_df['total_belanja'].mean():,.0f} "
        f"| **Median:** Rp {raw_df['total_belanja'].median():,.0f}"
    )
    b2.success(
        f"**Rata-rata `total_belanja` SESUDAH:** Rp {clean_df['total_belanja'].mean():,.0f} "
        f"| **Median:** Rp {clean_df['total_belanja'].median():,.0f}"
    )

    tab_prev, tab_code = st.tabs(["📋 Pratinjau Data Bersih", "💻 Script Pembersihan Python"])
    with tab_prev:
        st.dataframe(clean_df.head(20), use_container_width=True, hide_index=True)
        st.download_button(
            "⬇️ Unduh Data Hasil Cleaning (.csv)",
            data=dataframe_to_csv_bytes(clean_df),
            file_name="data_bersih_modul3.csv",
            mime="text/csv",
        )
    with tab_code:
        st.code("\n".join(script), language="python")

    if clean_score >= 95:
        st.balloons()
        st.success("Luar biasa! Skor kualitas data mencapai ≥ 95%!")

    _lab_done_button("modul-03")


# ---------------------------------------------------------------------------
# MODUL 4 LAB: EDA & Descriptive Statistics Workbench
# ---------------------------------------------------------------------------
def render_lab_m4() -> None:
    st.subheader("🔍 Lab 4: Exploratory Data Analysis (EDA) Workbench")
    ds_choice = st.radio("Pilih Dataset:", ["E-Commerce Indonesia", "HR Analytics"], horizontal=True)
    df = get_ecommerce_dataset() if ds_choice == "E-Commerce Indonesia" else get_hr_dataset()
    num_cols = df.select_dtypes(include="number").columns.tolist()

    t_uni, t_bi, t_corr = st.tabs(["📊 Univariat (1 Variabel)", "🔗 Bivariat (2 Variabel)", "🔥 Matriks Korelasi"])

    with t_uni:
        col = st.selectbox("Pilih variabel numerik:", num_cols, key="eda_uni_col")
        s = df[col].dropna()
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Mean", f"{s.mean():,.2f}")
        c2.metric("Median", f"{s.median():,.2f}")
        c3.metric("Std Dev", f"{s.std():,.2f}")
        c4.metric("Skewness", f"{s.skew():.2f}")

        skew_val = s.skew()
        if skew_val > 0.5:
            st.info("📈 Distribusi **miring kanan (right-skewed)**: terdapat beberapa nilai tinggi ekstrem yang menarik Mean ke atas Median.")
        elif skew_val < -0.5:
            st.info("📉 Distribusi **miring kiri (left-skewed)**: ekor distribusi memanjang ke nilai rendah.")
        else:
            st.info("⚖️ Distribusi relatif **simetris** (Mean dan Median berdekatan).")

        fig = px.histogram(df, x=col, marginal="box", nbins=25, title=f"Distribusi & Boxplot: {col}")
        st.plotly_chart(fig, use_container_width=True)

    with t_bi:
        b1, b2 = st.columns(2)
        x_col = b1.selectbox("Variabel X", num_cols, index=0, key="eda_x")
        y_col = b2.selectbox("Variabel Y", num_cols, index=min(1, len(num_cols) - 1), key="eda_y")
        r_val, p_val = stats.pearsonr(df[x_col], df[y_col])
        st.metric(f"Korelasi Pearson (r) antara {x_col} & {y_col}", f"{r_val:.3f}", delta=f"p-value = {p_val:.4f}")
        fig_sc = px.scatter(
            df, x=x_col, y=y_col, opacity=0.72,
            title=f"Scatter Plot: {x_col} vs {y_col} (r = {r_val:.2f})"
        )
        # Add simple linear trendline via numpy
        slope, intercept = np.polyfit(df[x_col], df[y_col], 1)
        xs = np.linspace(df[x_col].min(), df[x_col].max(), 50)
        fig_sc.add_trace(go.Scatter(x=xs, y=slope * xs + intercept, mode="lines", name="Garis Tren Linear", line=dict(color="#ef4444", width=2)))
        st.plotly_chart(fig_sc, use_container_width=True)

    with t_corr:
        corr = df[num_cols].corr().round(2)
        fig_hm = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title=f"Heatmap Korelasi — {ds_choice}",
        )
        st.plotly_chart(fig_hm, use_container_width=True)

    _lab_done_button("modul-04")


# ---------------------------------------------------------------------------
# MODUL 5 LAB: Visualisasi Studio & Storytelling
# ---------------------------------------------------------------------------
def render_lab_m5() -> None:
    st.subheader("📊 Lab 5: Studio Visualisasi Data & Data Storytelling")
    df = get_ecommerce_dataset()

    tab_studio, tab_trap = st.tabs(["🎨 Builder Grafik Storytelling", "⚠️ Demo Grafik Menyesatkan vs Jujur"])

    with tab_studio:
        c1, c2, c3, c4 = st.columns(4)
        chart_type = c1.selectbox("Jenis Grafik", ["Bar Chart", "Horizontal Bar", "Line Chart", "Box Plot", "Scatter Plot"])
        cat_cols = ["kota", "kategori", "channel", "segmen_pelanggan", "bulan"]
        num_cols = ["pendapatan", "profit", "jumlah_item", "rating_pelanggan", "lama_kirim_hari"]

        x_col = c2.selectbox("Sumbu X", cat_cols if chart_type != "Scatter Plot" else num_cols)
        y_col = c3.selectbox("Sumbu Y", num_cols, index=0)
        agg = c4.selectbox("Agregasi (untuk Bar/Line)", ["sum", "mean", "count"])

        custom_title = st.text_input(
            "Judul Berbasis Insight (Storytelling):",
            value="Jakarta Memimpin Kontribusi Pendapatan E-Commerce Sepanjang 2025",
        )

        if chart_type in ["Bar Chart", "Horizontal Bar", "Line Chart"]:
            agg_df = df.groupby(x_col, as_index=False)[y_col].agg(agg)
            if chart_type != "Line Chart":
                agg_df = agg_df.sort_values(y_col, ascending=(chart_type == "Horizontal Bar"))
            if chart_type == "Bar Chart":
                fig = px.bar(agg_df, x=x_col, y=y_col, color=x_col, title=custom_title)
                fig.update_layout(showlegend=False)
            elif chart_type == "Horizontal Bar":
                fig = px.bar(agg_df, x=y_col, y=x_col, orientation="h", color=x_col, title=custom_title)
                fig.update_layout(showlegend=False)
            else:
                fig = px.line(agg_df, x=x_col, y=y_col, markers=True, title=custom_title)
        elif chart_type == "Box Plot":
            fig = px.box(df, x=x_col, y=y_col, color=x_col, title=custom_title)
            fig.update_layout(showlegend=False)
        else:
            fig = px.scatter(df, x=x_col, y=y_col, color="kategori", title=custom_title, opacity=0.75)

        st.plotly_chart(fig, use_container_width=True)

    with tab_trap:
        st.write(
            "Lihat bagaimana **memotong sumbu Y** pada Bar Chart membuat perbedaan rating yang sebenarnya kecil "
            "(4.2 vs 4.5) tampak seolah berbeda 3 kali lipat!"
        )
        rating_city = df.groupby("kota", as_index=False)["rating_pelanggan"].mean().sort_values("rating_pelanggan", ascending=False)
        col_bad, col_good = st.columns(2)
        with col_bad:
            fig_bad = px.bar(rating_city, x="kota", y="rating_pelanggan", title="❌ Menyesatkan (Sumbu Y dipotong 4.0–4.6)", color_discrete_sequence=["#ef4444"])
            fig_bad.update_yaxes(range=[4.0, 4.6])
            st.plotly_chart(fig_bad, use_container_width=True)
        with col_good:
            fig_good = px.bar(rating_city, x="kota", y="rating_pelanggan", title="✅ Jujur (Sumbu Y mulai dari 0)", color_discrete_sequence=["#10b981"])
            fig_good.update_yaxes(range=[0, 5.2])
            st.plotly_chart(fig_good, use_container_width=True)

    _lab_done_button("modul-05")


# ---------------------------------------------------------------------------
# MODUL 6 LAB: Live SQL Sandbox (SQLite in-memory)
# ---------------------------------------------------------------------------
def _build_sqlite_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    ecom = get_ecommerce_dataset().copy()
    ecom["tanggal"] = ecom["tanggal"].dt.strftime("%Y-%m-%d")
    ecom.to_sql("penjualan", conn, index=False, if_exists="replace")
    get_sql_customers_table().to_sql("segmen_info", conn, index=False, if_exists="replace")
    get_hr_dataset().to_sql("karyawan", conn, index=False, if_exists="replace")
    return conn


SQL_TEMPLATES = {
    "1. Dasar SELECT & LIMIT": "SELECT order_id, tanggal, kota, kategori, pendapatan, profit\nFROM penjualan\nORDER BY pendapatan DESC\nLIMIT 10;",
    "2. GROUP BY & Agregasi Kota": "SELECT\n    kota,\n    COUNT(*) AS jumlah_order,\n    SUM(pendapatan) AS total_pendapatan,\n    ROUND(AVG(rating_pelanggan), 2) AS rata_rating\nFROM penjualan\nGROUP BY kota\nORDER BY total_pendapatan DESC;",
    "3. WHERE + HAVING": "SELECT\n    kategori,\n    COUNT(*) AS order_diskon,\n    SUM(profit) AS total_profit\nFROM penjualan\nWHERE diskon_persen >= 10\nGROUP BY kategori\nHAVING COUNT(*) >= 15\nORDER BY total_profit DESC;",
    "4. JOIN Dua Tabel (penjualan + segmen_info)": "SELECT\n    p.segmen_pelanggan,\n    s.prioritas_layanan,\n    s.cashback_persen,\n    COUNT(*) AS jumlah_transaksi,\n    SUM(p.pendapatan) AS total_pendapatan\nFROM penjualan p\nJOIN segmen_info s ON p.segmen_pelanggan = s.segmen_pelanggan\nGROUP BY p.segmen_pelanggan, s.prioritas_layanan, s.cashback_persen\nORDER BY total_pendapatan DESC;",
    "5. CTE (WITH) — Departemen Gaji Tertinggi": "WITH rata_dept AS (\n    SELECT departemen, ROUND(AVG(gaji_bulanan_idr), 0) AS rata_gaji, COUNT(*) AS jml_karyawan\n    FROM karyawan\n    WHERE status = 'Aktif'\n    GROUP BY departemen\n)\nSELECT *\nFROM rata_dept\nORDER BY rata_gaji DESC;",
}


def render_lab_m6() -> None:
    st.subheader("🗄️ Lab 6: Live SQL Sandbox (SQLite Interaktif)")
    st.write(
        "Database sudah terisi 3 tabel siap pakai: **`penjualan`** (360 baris), "
        "**`segmen_info`** (3 baris), dan **`karyawan`** (240 baris)."
    )

    with st.expander("📖 Lihat Skema Tabel Database"):
        st.markdown(
            "- **`penjualan`**: `order_id, tanggal, kota, kategori, channel, segmen_pelanggan, jumlah_item, harga_satuan, diskon_persen, pendapatan, profit, rating_pelanggan, lama_kirim_hari, bulan`\n"
            "- **`segmen_info`**: `segmen_pelanggan, biaya_langganan_tahunan, cashback_persen, prioritas_layanan`\n"
            "- **`karyawan`**: `karyawan_id, departemen, pengalaman_tahun, jam_pelatihan_per_tahun, skor_kinerja, gaji_bulanan_idr, status`"
        )

    tmpl_choice = st.selectbox("Muat Template Query (opsional):", list(SQL_TEMPLATES.keys()))
    query = st.text_area("Tulis Query SQL Anda (hanya SELECT / WITH):", value=SQL_TEMPLATES[tmpl_choice], height=175)

    col_run, col_check = st.columns([1, 1])
    run_clicked = col_run.button("▶️ Jalankan Query SQL", type="primary")
    check_mission = col_check.button("🎯 Periksa Jawaban Misi (Top 3 Kota Profit)")

    if run_clicked or check_mission:
        cleaned = query.strip()
        upper_q = cleaned.upper()
        if not (upper_q.startswith("SELECT") or upper_q.startswith("WITH")):
            st.error("Demi keamanan sandbox, hanya query baca (`SELECT` atau `WITH`) yang diperbolehkan.")
        else:
            try:
                conn = _build_sqlite_conn()
                res_df = pd.read_sql_query(cleaned, conn)
                conn.close()
                st.success(f"Query berhasil dieksekusi! Menampilkan {len(res_df)} baris × {len(res_df.columns)} kolom.")
                st.dataframe(res_df, use_container_width=True, hide_index=True)

                if check_mission:
                    expected_conn = _build_sqlite_conn()
                    expected_df = pd.read_sql_query(
                        "SELECT kota, SUM(profit) AS total_profit FROM penjualan GROUP BY kota ORDER BY total_profit DESC LIMIT 3;",
                        expected_conn,
                    )
                    expected_conn.close()
                    if (
                        len(res_df) == 3
                        and "kota" in [c.lower() for c in res_df.columns]
                        and list(res_df.iloc[:, 0]) == list(expected_df["kota"])
                    ):
                        st.balloons()
                        st.success("🎉 Misi SQL Lulus Sempurna! Top 3 kota sesuai urutan profit tertinggi!")
                        mark_lab_completed("modul-06")
                    else:
                        st.warning(
                            "Hasil belum sesuai Misi Top 3 Kota Profit. Pastikan Anda mengelompokkan berdasarkan `kota`, "
                            "menjumlahkan `profit`, mengurutkan `DESC`, dan membatasi `LIMIT 3`."
                        )
            except Exception as exc:
                st.error(f"Kesalahan sintaks SQL: {exc}")

    _lab_done_button("modul-06")


# ---------------------------------------------------------------------------
# MODUL 7 LAB: Hypothesis Testing & A/B Testing Lab
# ---------------------------------------------------------------------------
def render_lab_m7() -> None:
    st.subheader("🧪 Lab 7: Uji Hipotesis & Simulator A/B Testing")
    tab_case, tab_sim = st.tabs(["🛒 Studi Kasus Checkout A/B Test", "🎛️ Kalkulator A/B Test Kustom"])

    with tab_case:
        df = get_ab_test_dataset()
        alpha = st.slider("Tingkat Signifikansi (α)", 0.01, 0.10, 0.05, step=0.01)

        grp_a = df[df["grup"].str.startswith("A")]
        grp_b = df[df["grup"].str.startswith("B")]

        conv_a = grp_a["konversi"].mean() * 100
        conv_b = grp_b["konversi"].mean() * 100
        lift = ((conv_b - conv_a) / conv_a) * 100

        # Chi-square test on conversion
        ct = pd.crosstab(df["grup"], df["konversi"])
        chi2, p_conv, _, _ = stats.chi2_contingency(ct)

        # Welch's t-test on checkout duration
        t_dur, p_dur = stats.ttest_ind(grp_a["durasi_detik"], grp_b["durasi_detik"], equal_var=False)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Konversi Grup A (Lama)", f"{conv_a:.2f}%")
        c2.metric("Konversi Grup B (Baru)", f"{conv_b:.2f}%", delta=f"+{lift:.1f}% lift")
        c3.metric("p-value Konversi (Chi²)", f"{p_conv:.4f}")
        c4.metric("p-value Durasi (t-test)", f"{p_dur:.4e}")

        if p_conv < alpha:
            st.success(
                f"✅ **Signifikan secara statistik (p = {p_conv:.4f} < α = {alpha})**: "
                f"Tolak $H_0$. Desain Checkout Baru (Grup B) terbukti meningkatkan konversi dan mempercepat durasi rata-rata "
                f"dari {grp_a['durasi_detik'].mean():.1f} detik menjadi {grp_b['durasi_detik'].mean():.1f} detik → **Rekomendasi: GO (Rilis)**."
            )
        else:
            st.warning(
                f"⚠️ **Belum signifikan pada α = {alpha} (p = {p_conv:.4f})**: "
                "Gagal menolak $H_0$. Pertimbangkan memperpanjang durasi eksperimen atau menambah ukuran sampel."
            )

        summary_plot = pd.DataFrame(
            {"Grup": ["A (Kontrol)", "B (Checkout Baru)"], "Rasio Konversi (%)": [conv_a, conv_b]}
        )
        fig = px.bar(
            summary_plot,
            x="Grup",
            y="Rasio Konversi (%)",
            color="Grup",
            text_auto=".2f",
            title="Perbandingan Rasio Konversi A/B Testing",
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with tab_sim:
        st.write("Masukkan angka eksperimen Anda sendiri untuk menghitung signifikansi Z-Test Proporsi secara instan:")
        s1, s2 = st.columns(2)
        n_a = s1.number_input("Jumlah Pengunjung Grup A", min_value=20, value=1000, step=50)
        c_a = s1.number_input("Jumlah Konversi Grup A", min_value=0, max_value=int(n_a), value=115, step=5)
        n_b = s2.number_input("Jumlah Pengunjung Grup B", min_value=20, value=1000, step=50)
        c_b = s2.number_input("Jumlah Konversi Grup B", min_value=0, max_value=int(n_b), value=148, step=5)

        p1, p2 = c_a / n_a, c_b / n_b
        p_pool = (c_a + c_b) / (n_a + n_b)
        se = np.sqrt(p_pool * (1 - p_pool) * (1 / n_a + 1 / n_b))
        z_stat = (p2 - p1) / se if se > 0 else 0.0
        p_val_z = 2 * (1 - stats.norm.cdf(abs(z_stat)))

        r1, r2, r3 = st.columns(3)
        r1.metric("Konversi A vs B", f"{p1*100:.2f}% vs {p2*100:.2f}%")
        r2.metric("Z-Statistic", f"{z_stat:.3f}")
        r3.metric("p-value (two-tailed)", f"{p_val_z:.4f}")

        if p_val_z < 0.05:
            st.success("Hasil signifikan pada α = 0.05!")
        else:
            st.info("Perbedaan belum cukup kuat untuk dinyatakan signifikan pada α = 0.05.")

    _lab_done_button("modul-07")


# ---------------------------------------------------------------------------
# MODUL 8 LAB: Predictive Regression + Capstone Portfolio Generator
# ---------------------------------------------------------------------------
def render_lab_m8() -> None:
    st.subheader("🚀 Lab 8: Model Regresi Prediktif & Capstone Portofolio")
    tab_reg, tab_cap = st.tabs(["📈 Lab Regresi Linear (Prediksi Gaji)", "🎓 Capstone Sandbox & Generator Laporan"])

    with tab_reg:
        df = get_hr_dataset()
        all_features = ["pengalaman_tahun", "skor_kinerja", "jam_pelatihan_per_tahun"]
        selected_feats = st.multiselect("Pilih Variabel Prediktor (X):", all_features, default=all_features)
        test_ratio = st.slider("Persentase Data Uji (Test Split)", 15, 40, 20, step=5) / 100.0

        if not selected_feats:
            st.warning("Pilih minimal 1 variabel prediktor.")
        else:
            rng = np.random.default_rng(42)
            idx = rng.permutation(len(df))
            split = int(len(df) * (1 - test_ratio))
            train_df = df.iloc[idx[:split]]
            test_df = df.iloc[idx[split:]]

            X_train = np.column_stack([np.ones(len(train_df)), train_df[selected_feats].values])
            y_train = train_df["gaji_bulanan_idr"].values
            X_test = np.column_stack([np.ones(len(test_df)), test_df[selected_feats].values])
            y_test = test_df["gaji_bulanan_idr"].values

            beta, *_ = np.linalg.lstsq(X_train, y_train, rcond=None)
            y_pred = X_test @ beta

            ss_res = np.sum((y_test - y_pred) ** 2)
            ss_tot = np.sum((y_test - y_test.mean()) ** 2)
            r2 = 1 - ss_res / ss_tot if ss_tot > 0 else 0.0
            mae = float(np.mean(np.abs(y_test - y_pred)))
            rmse = float(np.sqrt(np.mean((y_test - y_pred) ** 2)))

            m1, m2, m3 = st.columns(3)
            m1.metric("R² (Test Set)", f"{r2:.3f}")
            m2.metric("MAE", f"Rp {mae:,.0f}")
            m3.metric("RMSE", f"Rp {rmse:,.0f}")

            coef_df = pd.DataFrame(
                {
                    "Variabel": ["Intercept (Dasar)"] + selected_feats,
                    "Koefisien (Rp)": [round(b, 0) for b in beta],
                }
            )
            st.dataframe(coef_df, use_container_width=True, hide_index=True)

            fig_ap = px.scatter(
                x=y_test,
                y=y_pred,
                labels={"x": "Gaji Aktual (Rp)", "y": "Gaji Prediksi (Rp)"},
                title="Evaluasi Model: Gaji Aktual vs Prediksi (Test Set)",
            )
            lims = [min(y_test.min(), y_pred.min()), max(y_test.max(), y_pred.max())]
            fig_ap.add_trace(go.Scatter(x=lims, y=lims, mode="lines", name="Garis Ideal (y = x)", line=dict(dash="dash", color="#10b981")))
            st.plotly_chart(fig_ap, use_container_width=True)

            st.markdown("#### 🔮 Simulasi Prediksi (What-If Calculator)")
            sim_vals = [1.0]
            cols_sim = st.columns(len(selected_feats))
            for i, feat in enumerate(selected_feats):
                lo, hi = float(df[feat].min()), float(df[feat].max())
                med = float(df[feat].median())
                val = cols_sim[i].slider(feat, lo, hi, med)
                sim_vals.append(val)
            pred_gaji = float(np.dot(sim_vals, beta))
            st.success(f"Estimasi Gaji Bulanan: **Rp {max(0, pred_gaji):,.0f}**")

    with tab_cap:
        st.write("Unggah dataset `.csv` milik Anda sendiri atau pakai dataset bawaan untuk menyusun Laporan Portofolio Markdown!")
        uploaded = st.file_uploader("Unggah CSV Anda (opsional)", type=["csv"])
        if uploaded is not None:
            cap_df = pd.read_csv(uploaded)
            dataset_name = uploaded.name
        else:
            cap_df = get_ecommerce_dataset()
            dataset_name = "penjualan_ecommerce.csv (Bawaan)"

        st.caption(f"Dataset aktif: **{dataset_name}** — {len(cap_df):,} baris × {len(cap_df.columns)} kolom")
        st.dataframe(cap_df.head(10), use_container_width=True, hide_index=True)

        judul_proj = st.text_input("Judul Proyek Capstone:", "Analisis Performa Penjualan & Profitabilitas E-Commerce 2025")
        masalah = st.text_area(
            "1. Pertanyaan Bisnis / Latar Belakang:",
            "Manajemen ingin mengetahui kota, kategori, dan channel paling menguntungkan serta dampak diskon terhadap profit margin.",
        )
        temuan = st.text_area(
            "2. Temuan Kunci (Insight Kuantitatif):",
            "- Kategori Elektronik dan Fashion mendominasi kontribusi pendapatan.\n- Diskon terlalu besar menurunkan profit margin secara signifikan.",
        )
        rekomendasi = st.text_area(
            "3. Rekomendasi Aksi:",
            "- Fokuskan retensi pada Member Silver & Gold di Mobile App.\n- Terapkan batas diskon maksimal 15% dengan syarat minimum pembelian.",
        )

        report_md = f"""# {judul_proj}

**Dataset:** `{dataset_name}` ({len(cap_df):,} baris, {len(cap_df.columns)} kolom)  
**Kolom:** {", ".join(cap_df.columns.tolist())}

## 1. Latar Belakang & Pertanyaan Bisnis
{masalah}

## 2. Ringkasan Kualitas Data
- Jumlah baris: {len(cap_df):,}
- Total nilai kosong (missing values): {int(cap_df.isna().sum().sum())}
- Baris duplikat: {int(cap_df.duplicated().sum())}

## 3. Temuan Kunci (Key Insights)
{temuan}

## 4. Rekomendasi Bisnis
{rekomendasi}

---
*Disusun menggunakan DataLab LMS — Pembelajaran Mandiri Data Analisis Step-by-Step*
"""
        st.download_button(
            "⬇️ Unduh Laporan Portofolio (.md) Siap Push ke GitHub",
            data=report_md.encode("utf-8"),
            file_name="laporan_capstone_data_analisis.md",
            mime="text/markdown",
            type="primary",
        )

    _lab_done_button("modul-08")


LAB_REGISTRY = {
    "lab_m1": render_lab_m1,
    "lab_m2": render_lab_m2,
    "lab_m3": render_lab_m3,
    "lab_m4": render_lab_m4,
    "lab_m5": render_lab_m5,
    "lab_m6": render_lab_m6,
    "lab_m7": render_lab_m7,
    "lab_m8": render_lab_m8,
}
