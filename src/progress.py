"""Manajemen progres belajar, XP, lencana, catatan pribadi, export/import JSON, & sertifikat.

Dirancang khusus agar 100% kompatibel dengan Streamlit Community Cloud (free tier):
- Progres disimpan di `st.session_state` selama sesi aktif.
- Opsional sinkronisasi ke file lokal JSON saat berjalan secara lokal.
- Tersedia tombol Export & Import file `.json` agar pelajar tidak pernah kehilangan progres
  ketika container Streamlit Cloud restart/sleep.
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any, Dict, List

import streamlit as st

from src.curriculum import CURRICULUM, get_total_possible_xp

LOCAL_PROGRESS_PATH = Path("data") / "learner_progress.json"
PASSING_SCORE = 70


def _default_state() -> Dict[str, Any]:
    return {
        "learner_name": "Pelajar Data",
        "started_at": dt.date.today().isoformat(),
        "completed_modules": [],       # list of module_id
        "quiz_scores": {},             # module_id -> best score (0-100)
        "labs_completed": [],          # list of module_id
        "notes": {},                   # module_id -> markdown string
        "xp": 0,
    }


def _try_load_local() -> Dict[str, Any] | None:
    try:
        if LOCAL_PROGRESS_PATH.exists():
            data = json.loads(LOCAL_PROGRESS_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "completed_modules" in data:
                return data
    except Exception:
        pass
    return None


def _try_save_local(state: Dict[str, Any]) -> None:
    try:
        LOCAL_PROGRESS_PATH.parent.mkdir(parents=True, exist_ok=True)
        LOCAL_PROGRESS_PATH.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        # Di lingkungan read-only cloud tertentu, kegagalan tulis lokal diabaikan dengan aman
        pass


def init_progress() -> Dict[str, Any]:
    if "lms_progress" not in st.session_state:
        loaded = _try_load_local()
        st.session_state["lms_progress"] = loaded if loaded else _default_state()
    return st.session_state["lms_progress"]


def recalculate_xp(state: Dict[str, Any]) -> int:
    xp = 0
    for mod in CURRICULUM:
        if mod.id in state["completed_modules"]:
            xp += mod.xp_reward
        if mod.id in state["labs_completed"]:
            xp += 30
    state["xp"] = xp
    return xp


def record_quiz_result(module_id: str, score_pct: int) -> bool:
    """Catat skor kuis terbaik; tandai modul selesai jika lulus (>= 70%)."""
    state = init_progress()
    prev = state["quiz_scores"].get(module_id, 0)
    state["quiz_scores"][module_id] = max(prev, int(score_pct))
    passed = score_pct >= PASSING_SCORE
    if passed and module_id not in state["completed_modules"]:
        state["completed_modules"].append(module_id)
    recalculate_xp(state)
    _try_save_local(state)
    return passed


def mark_lab_completed(module_id: str) -> None:
    state = init_progress()
    if module_id not in state["labs_completed"]:
        state["labs_completed"].append(module_id)
        recalculate_xp(state)
        _try_save_local(state)


def toggle_module_manual_complete(module_id: str, completed: bool) -> None:
    state = init_progress()
    if completed and module_id not in state["completed_modules"]:
        state["completed_modules"].append(module_id)
    elif not completed and module_id in state["completed_modules"]:
        state["completed_modules"].remove(module_id)
    recalculate_xp(state)
    _try_save_local(state)


def save_note(module_id: str, text: str) -> None:
    state = init_progress()
    state["notes"][module_id] = text
    _try_save_local(state)


def set_learner_name(name: str) -> None:
    state = init_progress()
    cleaned = name.strip() or "Pelajar Data"
    state["learner_name"] = cleaned
    _try_save_local(state)


def export_progress_json() -> bytes:
    state = init_progress()
    return json.dumps(state, indent=2, ensure_ascii=False).encode("utf-8")


def import_progress_json(raw_bytes: bytes) -> bool:
    try:
        data = json.loads(raw_bytes.decode("utf-8"))
        required = {"learner_name", "completed_modules", "quiz_scores", "notes"}
        if not isinstance(data, dict) or not required.issubset(data.keys()):
            return False
        data.setdefault("labs_completed", [])
        data.setdefault("started_at", dt.date.today().isoformat())
        recalculate_xp(data)
        st.session_state["lms_progress"] = data
        _try_save_local(data)
        return True
    except Exception:
        return False


def reset_progress() -> None:
    st.session_state["lms_progress"] = _default_state()
    _try_save_local(st.session_state["lms_progress"])


def get_completion_stats() -> Dict[str, Any]:
    state = init_progress()
    total_modules = len(CURRICULUM)
    done_modules = len(set(state["completed_modules"]))
    pct = int(round((done_modules / total_modules) * 100)) if total_modules else 0
    avg_quiz = (
        round(sum(state["quiz_scores"].values()) / len(state["quiz_scores"]), 1)
        if state["quiz_scores"]
        else 0.0
    )
    max_xp = get_total_possible_xp() + total_modules * 30
    return {
        "done_modules": done_modules,
        "total_modules": total_modules,
        "completion_pct": pct,
        "labs_done": len(set(state["labs_completed"])),
        "avg_quiz": avg_quiz,
        "xp": state["xp"],
        "max_xp": max_xp,
    }


def get_earned_badges() -> List[Dict[str, str]]:
    state = init_progress()
    done = set(state["completed_modules"])
    labs = set(state["labs_completed"])
    badges: List[Dict[str, str]] = []

    if len(done) >= 1:
        badges.append({"icon": "🌱", "name": "Langkah Pertama", "desc": "Menyelesaikan modul pertama"})
    if {"modul-01", "modul-02", "modul-03"}.issubset(done):
        badges.append({"icon": "🧹", "name": "Data Wrangler", "desc": "Menguasai fondasi, Pandas, & Data Cleaning"})
    if {"modul-04", "modul-05"}.issubset(done):
        badges.append({"icon": "📊", "name": "Visual Storyteller", "desc": "Lulus EDA & Visualisasi Data"})
    if "modul-06" in done:
        badges.append({"icon": "🗄️", "name": "SQL Explorer", "desc": "Lulus modul SQL untuk Data Analisis"})
    if {"modul-07", "modul-08"}.issubset(done):
        badges.append({"icon": "🧪", "name": "Data Scientist Junior", "desc": "Lulus Uji Hipotesis & Analisis Prediktif"})
    if len(labs) >= 4:
        badges.append({"icon": "💻", "name": "Hands-On Practitioner", "desc": "Menyelesaikan minimal 4 Lab Interaktif"})
    if len(done) == len(CURRICULUM):
        badges.append({"icon": "🏆", "name": "Data Analyst Graduate", "desc": "Menuntaskan seluruh 8 modul kurikulum!"})

    return badges


def generate_certificate_html() -> str:
    """Membuat sertifikat penyelesaian bergaya profesional yang bisa dicetak/disimpan sebagai PDF."""
    state = init_progress()
    stats = get_completion_stats()
    today_str = dt.date.today().strftime("%d %B %Y")
    learner = state.get("learner_name", "Pelajar Data")
    cert_id = f"DA-LMS-{dt.date.today().strftime('%Y%m')}-{abs(hash(learner)) % 9000 + 1000}"

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <title>Sertifikat Penyelesaian - {learner}</title>
  <style>
    body {{
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background: #f1f5f9;
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
      margin: 0;
      padding: 24px;
    }}
    .cert {{
      width: 900px;
      background: #ffffff;
      border: 12px solid #0f172a;
      outline: 4px solid #0ea5e9;
      outline-offset: -22px;
      padding: 56px 64px;
      text-align: center;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.15);
    }}
    .badge {{
      display: inline-block;
      background: #e0f2fe;
      color: #0369a1;
      font-weight: 700;
      letter-spacing: 2px;
      font-size: 12px;
      padding: 6px 16px;
      border-radius: 999px;
      text-transform: uppercase;
    }}
    h1 {{
      font-size: 40px;
      color: #0f172a;
      margin: 18px 0 8px 0;
      letter-spacing: 1px;
    }}
    .subtitle {{
      color: #475569;
      font-size: 16px;
      margin-bottom: 28px;
    }}
    .name {{
      font-size: 36px;
      font-weight: 800;
      color: #0284c7;
      border-bottom: 2px solid #cbd5e1;
      display: inline-block;
      padding: 6px 36px;
      margin: 10px 0 22px 0;
    }}
    .desc {{
      font-size: 16px;
      color: #334155;
      line-height: 1.7;
      max-width: 720px;
      margin: 0 auto 32px auto;
    }}
    .stats {{
      display: flex;
      justify-content: center;
      gap: 32px;
      margin-bottom: 36px;
    }}
    .stat-box {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 10px;
      padding: 12px 22px;
    }}
    .stat-val {{
      font-size: 20px;
      font-weight: 700;
      color: #0f172a;
    }}
    .stat-lbl {{
      font-size: 12px;
      color: #64748b;
    }}
    .footer {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      margin-top: 32px;
      padding-top: 20px;
      border-top: 1px solid #e2e8f0;
      font-size: 13px;
      color: #64748b;
    }}
    @media print {{
      body {{ background: white; padding: 0; }}
      .cert {{ box-shadow: none; }}
    }}
  </style>
</head>
<body>
  <div class="cert">
    <div class="badge">Self-Paced Learning Management System</div>
    <h1>SERTIFIKAT PENYELESAIAN</h1>
    <div class="subtitle">Diberikan dengan bangga kepada</div>
    <div class="name">{learner}</div>
    <div class="desc">
      Atas keberhasilannya menyelesaikan program pembelajaran mandiri
      <strong>Data Analisis Step-by-Step</strong> yang mencakup Pola Pikir Analis,
      Python &amp; Pandas, Data Cleaning, Exploratory Data Analysis, Visualisasi &amp; Storytelling,
      SQL untuk Data Analisis, Statistik Inferensial &amp; A/B Testing, serta Analisis Prediktif &amp; Capstone.
    </div>
    <div class="stats">
      <div class="stat-box">
        <div class="stat-val">{stats['done_modules']} / {stats['total_modules']}</div>
        <div class="stat-lbl">Modul Selesai</div>
      </div>
      <div class="stat-box">
        <div class="stat-val">{stats['avg_quiz']}%</div>
        <div class="stat-lbl">Rata-rata Kuis</div>
      </div>
      <div class="stat-box">
        <div class="stat-val">{stats['xp']} XP</div>
        <div class="stat-lbl">Total Poin</div>
      </div>
    </div>
    <div class="footer">
      <div>Tanggal Terbit: <strong>{today_str}</strong></div>
      <div>ID Sertifikat: <strong>{cert_id}</strong></div>
      <div>Platform: <strong>DataLab LMS (Open &amp; Free)</strong></div>
    </div>
  </div>
</body>
</html>
"""
