"""Komponen antarmuka & styling custom untuk DataLab LMS."""

from __future__ import annotations

import streamlit as st


def inject_custom_css() -> None:
    st.markdown(
        """
        <style>
        .hero-card {
            background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #0284c7 100%);
            color: #ffffff;
            padding: 1.75rem 2rem;
            border-radius: 16px;
            margin-bottom: 1.25rem;
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.16);
        }
        .hero-card h1 {
            margin: 0 0 0.4rem 0;
            font-size: 1.95rem;
            font-weight: 800;
            color: #ffffff;
        }
        .hero-card p {
            margin: 0;
            font-size: 1rem;
            color: #e0f2fe;
            line-height: 1.55;
        }
        .pill-badge {
            display: inline-block;
            padding: 0.22rem 0.7rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            margin-right: 0.4rem;
        }
        .pill-pemula { background: #dcfce7; color: #166534; }
        .pill-menengah { background: #fef3c7; color: #92400e; }
        .pill-lanjutan { background: #ede9fe; color: #5b21b6; }
        .pill-done { background: #dbeafe; color: #1d4ed8; }
        .module-card {
            border: 1px solid rgba(148, 163, 184, 0.35);
            border-radius: 14px;
            padding: 1.1rem 1.25rem;
            margin-bottom: 0.85rem;
            background: rgba(248, 250, 252, 0.04);
        }
        .tip-box {
            border-left: 4px solid #0ea5e9;
            background: rgba(14, 165, 233, 0.09);
            padding: 0.85rem 1rem;
            border-radius: 0 10px 10px 0;
            margin: 0.75rem 0 1rem 0;
        }
        .badge-card {
            border: 1px solid rgba(14, 165, 233, 0.35);
            border-radius: 12px;
            padding: 0.9rem;
            text-align: center;
            background: rgba(14, 165, 233, 0.07);
            height: 100%;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def level_badge_html(level: str) -> str:
    cls_map = {
        "Pemula": "pill-pemula",
        "Menengah": "pill-menengah",
        "Lanjutan": "pill-lanjutan",
    }
    cls = cls_map.get(level, "pill-pemula")
    return f'<span class="pill-badge {cls}">{level}</span>'


def render_tip_box(text: str) -> None:
    st.markdown(f'<div class="tip-box">💡 <strong>Tips Praktisi:</strong> {text}</div>', unsafe_allow_html=True)
