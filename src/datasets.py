"""Synthetic realistic datasets for hands-on Data Analysis LMS exercises.

All datasets are deterministically generated in-memory (no external URLs needed)
so the LMS works 100% reliably on Streamlit Community Cloud and offline.
"""

from __future__ import annotations

import io
import numpy as np
import pandas as pd
import streamlit as st


@st.cache_data(show_spinner=False)
def get_ecommerce_dataset(n_rows: int = 360) -> pd.DataFrame:
    """Dataset transaksi e-commerce Indonesia untuk latihan Pandas, EDA, Visualisasi, dan SQL."""
    rng = np.random.default_rng(42)

    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    order_dates = rng.choice(dates, size=n_rows)

    cities = ["Jakarta", "Surabaya", "Bandung", "Medan", "Semarang", "Makassar"]
    city_probs = [0.34, 0.20, 0.18, 0.11, 0.09, 0.08]
    city_col = rng.choice(cities, size=n_rows, p=city_probs)

    categories = {
        "Elektronik": (850_000, 3_500_000, 0.18),
        "Fashion": (120_000, 650_000, 0.35),
        "Rumah Tangga": (150_000, 1_100_000, 0.28),
        "Kesehatan": (85_000, 480_000, 0.32),
        "Buku & Edukasi": (65_000, 290_000, 0.40),
    }
    cat_names = list(categories.keys())
    cat_col = rng.choice(cat_names, size=n_rows, p=[0.24, 0.28, 0.20, 0.16, 0.12])

    channels = ["Mobile App", "Website", "Marketplace", "Social Commerce"]
    channel_col = rng.choice(channels, size=n_rows, p=[0.42, 0.22, 0.24, 0.12])

    segments = ["Reguler", "Member Silver", "Member Gold"]
    segment_col = rng.choice(segments, size=n_rows, p=[0.55, 0.30, 0.15])

    qty = rng.integers(1, 6, size=n_rows)
    unit_prices = np.zeros(n_rows, dtype=int)
    margins = np.zeros(n_rows, dtype=float)

    for i, cat in enumerate(cat_col):
        low, high, margin = categories[cat]
        unit_prices[i] = int(round(rng.uniform(low, high), -3))
        margins[i] = margin + rng.normal(0, 0.03)

    discount_pct = rng.choice([0.0, 0.05, 0.10, 0.15, 0.20], size=n_rows, p=[0.40, 0.20, 0.20, 0.12, 0.08])
    gross_sales = qty * unit_prices
    net_revenue = np.round(gross_sales * (1 - discount_pct)).astype(int)
    profit = np.round(net_revenue * np.clip(margins - discount_pct * 0.45, 0.04, 0.50)).astype(int)

    rating = np.clip(
        np.round(rng.normal(4.35, 0.48, size=n_rows) - (discount_pct == 0) * 0.05, 1),
        1.5,
        5.0,
    )
    shipping_days = np.clip(
        rng.poisson(2.4, size=n_rows) + np.where(np.isin(city_col, ["Medan", "Makassar"]), 2, 0),
        1,
        10,
    )

    df = pd.DataFrame(
        {
            "order_id": [f"ORD-{20250001 + i}" for i in range(n_rows)],
            "tanggal": pd.to_datetime(order_dates),
            "kota": city_col,
            "kategori": cat_col,
            "channel": channel_col,
            "segmen_pelanggan": segment_col,
            "jumlah_item": qty,
            "harga_satuan": unit_prices,
            "diskon_persen": (discount_pct * 100).astype(int),
            "pendapatan": net_revenue,
            "profit": profit,
            "rating_pelanggan": rating,
            "lama_kirim_hari": shipping_days,
        }
    )
    df = df.sort_values("tanggal").reset_index(drop=True)
    df["bulan"] = df["tanggal"].dt.strftime("%Y-%m")
    return df


@st.cache_data(show_spinner=False)
def get_dirty_dataset() -> pd.DataFrame:
    """Dataset sengaja 'kotor' (missing values, duplikat, typo kapitalisasi, outlier) untuk Modul 3 Data Cleaning."""
    rng = np.random.default_rng(101)
    n = 120
    cities_messy = [
        "Jakarta", "jakarta", "JAKARTA ", "Bandung", "bandung",
        "Surabaya", "Surabaya ", "Medan", "medan",
    ]
    categories = ["Elektronik", "Fashion", "Rumah Tangga", "Kesehatan"]

    df = pd.DataFrame(
        {
            "transaksi_id": [f"TRX-{1001 + i}" for i in range(n)],
            "kota": rng.choice(cities_messy, size=n),
            "kategori": rng.choice(categories, size=n),
            "usia_pelanggan": rng.integers(19, 58, size=n).astype(float),
            "total_belanja": np.round(rng.normal(650_000, 220_000, size=n), -3),
            "skor_kepuasan": np.round(rng.uniform(3.0, 5.0, size=n), 1),
        }
    )

    # Inject negative/unrealistic & extreme outlier values
    df.loc[[5, 22, 67], "total_belanja"] = [9_500_000, 12_000_000, -150_000]
    df.loc[[14, 88], "usia_pelanggan"] = [135.0, 5.0]

    # Inject missing values
    df.loc[[3, 18, 33, 49, 72, 95, 110], "usia_pelanggan"] = np.nan
    df.loc[[7, 29, 55, 81, 102], "total_belanja"] = np.nan
    df.loc[[11, 44, 63, 90], "skor_kepuasan"] = np.nan
    df.loc[[20, 60], "kota"] = np.nan

    # Inject exact duplicates
    dups = df.iloc[[0, 4, 12, 25, 40, 58]].copy()
    df = pd.concat([df, dups], ignore_index=True)
    return df


@st.cache_data(show_spinner=False)
def get_hr_dataset(n_rows: int = 240) -> pd.DataFrame:
    """Dataset HR Analytics untuk latihan korelasi, regresi, dan SQL JOIN."""
    rng = np.random.default_rng(77)

    departments = ["Data & Analytics", "Engineering", "Marketing", "Sales", "Operasional", "HR & Finance"]
    dept_base = {
        "Data & Analytics": 11_500_000,
        "Engineering": 12_000_000,
        "Marketing": 8_500_000,
        "Sales": 8_000_000,
        "Operasional": 7_200_000,
        "HR & Finance": 8_800_000,
    }
    dept_col = rng.choice(departments, size=n_rows, p=[0.16, 0.22, 0.16, 0.18, 0.16, 0.12])
    pengalaman_tahun = np.round(rng.uniform(0.5, 14.0, size=n_rows), 1)
    jam_pelatihan = rng.integers(8, 85, size=n_rows)
    skor_kinerja = np.clip(
        np.round(3.1 + 0.015 * jam_pelatihan + 0.03 * pengalaman_tahun + rng.normal(0, 0.35, size=n_rows), 2),
        1.5,
        5.0,
    )

    gaji = np.zeros(n_rows, dtype=int)
    for i, dept in enumerate(dept_col):
        base = dept_base[dept]
        sal = (
            base
            + pengalaman_tahun[i] * 1_150_000
            + (skor_kinerja[i] - 3.0) * 1_800_000
            + jam_pelatihan[i] * 25_000
            + rng.normal(0, 950_000)
        )
        gaji[i] = int(max(4_500_000, round(sal, -5)))

    resign_prob = np.clip(0.28 - 0.015 * pengalaman_tahun - 0.04 * (skor_kinerja - 3.0), 0.04, 0.45)
    status_aktif = np.where(rng.random(n_rows) < resign_prob, "Resign", "Aktif")

    return pd.DataFrame(
        {
            "karyawan_id": [f"EMP-{3001 + i}" for i in range(n_rows)],
            "departemen": dept_col,
            "pengalaman_tahun": pengalaman_tahun,
            "jam_pelatihan_per_tahun": jam_pelatihan,
            "skor_kinerja": skor_kinerja,
            "gaji_bulanan_idr": gaji,
            "status": status_aktif,
        }
    )


@st.cache_data(show_spinner=False)
def get_ab_test_dataset(n_per_group: int = 500) -> pd.DataFrame:
    """Dataset A/B Testing halaman checkout e-commerce (Desain Lama vs Desain Baru)."""
    rng = np.random.default_rng(2026)

    conv_a = rng.binomial(1, 0.118, size=n_per_group)
    conv_b = rng.binomial(1, 0.156, size=n_per_group)

    spend_a = np.where(conv_a == 1, np.round(rng.normal(285_000, 65_000, size=n_per_group), -3), 0)
    spend_b = np.where(conv_b == 1, np.round(rng.normal(312_000, 72_000, size=n_per_group), -3), 0)

    df_a = pd.DataFrame(
        {
            "user_id": [f"USR-A-{i+1:04d}" for i in range(n_per_group)],
            "grup": "A (Kontrol - Checkout Lama)",
            "konversi": conv_a,
            "nilai_transaksi": np.maximum(0, spend_a).astype(int),
            "durasi_detik": np.round(rng.normal(92, 24, size=n_per_group), 1).clip(15, 240),
        }
    )
    df_b = pd.DataFrame(
        {
            "user_id": [f"USR-B-{i+1:04d}" for i in range(n_per_group)],
            "grup": "B (Eksperimen - Checkout Baru)",
            "konversi": conv_b,
            "nilai_transaksi": np.maximum(0, spend_b).astype(int),
            "durasi_detik": np.round(rng.normal(76, 21, size=n_per_group), 1).clip(15, 240),
        }
    )
    return pd.concat([df_a, df_b], ignore_index=True)


@st.cache_data(show_spinner=False)
def get_sql_customers_table() -> pd.DataFrame:
    """Tabel dimensi pelanggan untuk latihan SQL JOIN bersama tabel transaksi."""
    return pd.DataFrame(
        {
            "segmen_pelanggan": ["Reguler", "Member Silver", "Member Gold"],
            "biaya_langganan_tahunan": [0, 149_000, 399_000],
            "cashback_persen": [0, 3, 7],
            "prioritas_layanan": ["Standar", "Cepat", "VIP 24/7"],
        }
    )


def dataframe_to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Konversi DataFrame ke bytes CSV UTF-8 untuk tombol download."""
    return df.to_csv(index=False).encode("utf-8")


def dataframe_to_excel_bytes(df: pd.DataFrame) -> bytes:
    """Konversi DataFrame ke bytes Excel (.xlsx) untuk tombol download."""
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Data")
    return buffer.getvalue()
