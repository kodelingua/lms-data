"""DataLab LMS — Sistem Pembelajaran Mandiri Data Analisis Step-by-Step (Gratis & Open Source).

Siap di-push ke GitHub dan dideploy langsung di Streamlit Community Cloud.
"""

from __future__ import annotations

import streamlit as st

from src.curriculum import CURRICULUM, ModuleSpec, get_module_by_id
from src.datasets import (
    dataframe_to_csv_bytes,
    dataframe_to_excel_bytes,
    get_ab_test_dataset,
    get_dirty_dataset,
    get_ecommerce_dataset,
    get_hr_dataset,
)
from src.labs import LAB_REGISTRY
from src.progress import (
    PASSING_SCORE,
    export_progress_json,
    generate_certificate_html,
    get_completion_stats,
    get_earned_badges,
    import_progress_json,
    init_progress,
    record_quiz_result,
    reset_progress,
    save_note,
    set_learner_name,
    toggle_module_manual_complete,
)
from src.ui_components import inject_custom_css, level_badge_html, render_tip_box

st.set_page_config(
    page_title="DataLab LMS — Belajar Data Analisis Step-by-Step",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_custom_css()
state = init_progress()

if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "🏠 Beranda & Peta Belajar"
if "active_module_id" not in st.session_state:
    st.session_state["active_module_id"] = CURRICULUM[0].id


def open_module(module_id: str) -> None:
    st.session_state["active_module_id"] = module_id
    st.session_state["nav_page"] = "📚 Ruang Belajar (Modul 1–8)"


# ===========================================================================
# SIDEBAR
# ===========================================================================
with st.sidebar:
    st.markdown("## 📊 DataLab LMS")
    st.caption("Belajar Data Analisis Mandiri — Gratis & Interaktif")

    name_input = st.text_input("Nama Pelajar", value=state["learner_name"], key="sidebar_name_input")
    if name_input != state["learner_name"]:
        set_learner_name(name_input)

    stats = get_completion_stats()
    st.progress(stats["completion_pct"] / 100.0)
    st.caption(
        f"Progres: **{stats['done_modules']}/{stats['total_modules']} Modul ({stats['completion_pct']}%)** • "
        f"⚡ **{stats['xp']} XP**"
    )

    st.divider()
    nav_options = [
        "🏠 Beranda & Peta Belajar",
        "📚 Ruang Belajar (Modul 1–8)",
        "📂 Bank Dataset & Cheat Sheet",
        "🏆 Sertifikat & Progres",
    ]
    current_idx = nav_options.index(st.session_state["nav_page"])
    chosen_nav = st.radio("Navigasi Utama", nav_options, index=current_idx, label_visibility="collapsed")
    st.session_state["nav_page"] = chosen_nav

    if chosen_nav == "📚 Ruang Belajar (Modul 1–8)":
        st.divider()
        st.markdown("**Daftar Modul Step-by-Step**")
        for mod in CURRICULUM:
            is_done = mod.id in state["completed_modules"]
            prefix = "✅" if is_done else f"{mod.icon}"
            btn_type = "primary" if mod.id == st.session_state["active_module_id"] else "secondary"
            if st.button(
                f"{prefix} {mod.short_title}",
                key=f"side_mod_{mod.id}",
                use_container_width=True,
                type=btn_type,
            ):
                st.session_state["active_module_id"] = mod.id
                st.rerun()

    st.divider()
    st.caption("💡 Simpan file progres `.json` di menu *Sertifikat & Progres* agar progres aman antar sesi cloud.")


# ===========================================================================
# PAGE 1: BERANDA & PETA BELAJAR
# ===========================================================================
def render_home_page() -> None:
    st.markdown(
        f"""
        <div class="hero-card">
            <h1>Halo, {state['learner_name']}! Selamat Datang di DataLab LMS 🚀</h1>
            <p>
                Sistem Pembelajaran Mandiri (<em>Self-Paced LMS</em>) gratis untuk menguasai
                <strong>Data Analisis dari Nol hingga Portofolio</strong> — dilengkapi materi terstruktur,
                lab Python/Pandas, Data Cleaning, Visualisasi, <strong>Live SQL Sandbox</strong>,
                A/B Testing, Regresi, kuis otomatis, dan sertifikat penyelesaian.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Modul Selesai", f"{stats['done_modules']} / {stats['total_modules']}")
    c2.metric("Lab Interaktif Selesai", f"{stats['labs_done']} / {stats['total_modules']}")
    c3.metric("Rata-rata Skor Kuis", f"{stats['avg_quiz']}%")
    c4.metric("Total Poin Belajar", f"{stats['xp']} XP")

    # Rekomendasi langkah berikutnya
    next_mod = next((m for m in CURRICULUM if m.id not in state["completed_modules"]), None)
    st.markdown("### 🎯 Langkah Berikutnya untuk Anda")
    if next_mod:
        col_a, col_b = st.columns([4, 1])
        col_a.info(
            f"**{next_mod.icon} {next_mod.title}** ({next_mod.level} • ~{next_mod.duration_min} menit)  \n"
            f"{next_mod.summary}"
        )
        if col_b.button("Mulai Modul Ini ➡️", type="primary", use_container_width=True):
            open_module(next_mod.id)
            st.rerun()
    else:
        st.success(
            "🎉 **Selamat!** Anda telah menuntaskan seluruh 8 modul kurikulum Data Analisis! "
            "Kunjungi menu **🏆 Sertifikat & Progres** untuk mengunduh sertifikat Anda."
        )

    st.markdown("### 🗺️ Peta Kurikulum Step-by-Step (8 Modul)")
    for row_start in range(0, len(CURRICULUM), 2):
        cols = st.columns(2)
        for col, mod in zip(cols, CURRICULUM[row_start : row_start + 2]):
            is_done = mod.id in state["completed_modules"]
            best_score = state["quiz_scores"].get(mod.id)
            done_badge = '<span class="pill-badge pill-done">✓ Selesai</span>' if is_done else ""
            score_text = f"Skor kuis terbaik: **{best_score}%**" if best_score is not None else "Belum mengerjakan kuis"

            with col:
                st.markdown(
                    f"""
                    <div class="module-card">
                        <div>{level_badge_html(mod.level)}{done_badge}</div>
                        <h4 style="margin: 0.45rem 0 0.35rem 0;">{mod.icon} {mod.title}</h4>
                        <p style="font-size: 0.9rem; opacity: 0.88; margin-bottom: 0.5rem;">{mod.summary}</p>
                        <small>⏱️ {mod.duration_min} menit • ⚡ +{mod.xp_reward} XP • {score_text}</small>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(f"Buka Modul {mod.number}", key=f"home_open_{mod.id}", use_container_width=True):
                    open_module(mod.id)
                    st.rerun()


# ===========================================================================
# PAGE 2: RUANG BELAJAR (MODUL 1–8)
# ===========================================================================
def render_module_page() -> None:
    mod: ModuleSpec = get_module_by_id(st.session_state["active_module_id"])
    is_done = mod.id in state["completed_modules"]
    best_score = state["quiz_scores"].get(mod.id)

    # Header modul
    done_badge = '<span class="pill-badge pill-done">✓ Modul Selesai</span>' if is_done else ""
    st.markdown(
        f"{level_badge_html(mod.level)} {done_badge} "
        f"<span style='font-size:0.88rem; opacity:0.8;'>⏱️ Estimasi {mod.duration_min} menit • ⚡ {mod.xp_reward} XP</span>",
        unsafe_allow_html=True,
    )
    st.title(f"{mod.icon} {mod.title}")
    st.write(mod.summary)

    with st.expander("🎯 Tujuan Pembelajaran Modul Ini", expanded=True):
        for obj in mod.objectives:
            st.markdown(f"- {obj}")

    tab_materi, tab_lab, tab_tantangan, tab_kuis = st.tabs(
        ["📖 Materi & Contoh Kode", "🧪 Lab Interaktif", "🎯 Tantangan Praktik", "✅ Kuis Evaluasi & Catatan"]
    )

    # --- TAB 1: MATERI ---
    with tab_materi:
        for sec in mod.sections:
            st.markdown(f"### {sec.title}")
            st.markdown(sec.body)
            if sec.code_example:
                st.code(sec.code_example, language=sec.code_lang)
            if sec.tip:
                render_tip_box(sec.tip)
            st.divider()

        st.info("👉 Lanjutkan ke tab **🧪 Lab Interaktif** untuk langsung mempraktikkan materi ini pada dataset nyata!")

    # --- TAB 2: LAB INTERAKTIF ---
    with tab_lab:
        lab_fn = LAB_REGISTRY.get(mod.lab_key)
        if lab_fn:
            lab_fn()
        else:
            st.warning("Lab belum tersedia untuk modul ini.")

    # --- TAB 3: TANTANGAN PRAKTIK ---
    with tab_tantangan:
        st.subheader(f"🎯 {mod.challenge_title}")
        st.write(mod.challenge_prompt)

        user_ans = st.text_area(
            "Tuliskan jawaban / analisis / kode solusi Anda di sini:",
            value=state["notes"].get(f"{mod.id}_challenge", ""),
            height=140,
            key=f"chal_input_{mod.id}",
        )
        if st.button("💾 Simpan Jawaban Tantangan", key=f"save_chal_{mod.id}"):
            save_note(f"{mod.id}_challenge", user_ans)
            st.success("Jawaban tantangan tersimpan di catatan sesi Anda.")

        with st.expander("💡 Butuh Petunjuk (Hint)?"):
            st.write(mod.challenge_hint)
        with st.expander("🔑 Lihat Contoh Solusi Referensi"):
            st.markdown(mod.challenge_solution)

    # --- TAB 4: KUIS EVALUASI & CATATAN ---
    with tab_kuis:
        st.subheader(f"✅ Kuis Evaluasi {mod.short_title}")
        st.caption(f"Nilai minimal lulus: **{PASSING_SCORE}%**. Lulus kuis otomatis menandai modul selesai dan menambah +{mod.xp_reward} XP.")
        if best_score is not None:
            st.info(f"Skor terbaik Anda pada modul ini: **{best_score}%**")

        with st.form(key=f"quiz_form_{mod.id}"):
            answers = []
            for idx, q in enumerate(mod.quiz, start=1):
                st.markdown(f"**Soal {idx}. {q.question}**")
                choice = st.radio(
                    f"Pilih jawaban soal {idx}",
                    options=list(range(len(q.options))),
                    format_func=lambda i, opts=q.options: opts[i],
                    key=f"q_{mod.id}_{idx}",
                    label_visibility="collapsed",
                )
                answers.append(choice)
                st.write("")
            submitted = st.form_submit_button("📝 Kumpulkan & Nilai Jawaban", type="primary")

        if submitted:
            correct_count = 0
            for idx, (q, ans) in enumerate(zip(mod.quiz, answers), start=1):
                if ans == q.correct_index:
                    correct_count += 1
                    st.success(f"**Soal {idx} Benar!** {q.explanation}")
                else:
                    st.error(
                        f"**Soal {idx} Kurang Tepat.** Jawaban benar: *{q.options[q.correct_index]}*.  \n"
                        f"Penjelasan: {q.explanation}"
                    )
            score_pct = int(round((correct_count / len(mod.quiz)) * 100))
            passed = record_quiz_result(mod.id, score_pct)
            if passed:
                st.balloons()
                st.success(f"🎉 Lulus! Skor Anda: **{score_pct}%** ({correct_count}/{len(mod.quiz)} benar). Modul ditandai selesai!")
            else:
                st.warning(f"Skor Anda: **{score_pct}%** ({correct_count}/{len(mod.quiz)} benar). Pelajari ulang materi lalu coba lagi ya!")

        st.divider()
        manual_done = st.checkbox(
            "Tandai modul ini selesai secara manual (jika belajar mandiri tanpa kuis)",
            value=(mod.id in state["completed_modules"]),
            key=f"manual_done_{mod.id}",
        )
        if manual_done != (mod.id in state["completed_modules"]):
            toggle_module_manual_complete(mod.id, manual_done)
            st.rerun()

        st.markdown("#### 📓 Catatan Belajar Pribadi")
        note_text = st.text_area(
            "Tulis ringkasan atau pertanyaan pribadi untuk modul ini:",
            value=state["notes"].get(mod.id, ""),
            height=130,
            key=f"note_area_{mod.id}",
        )
        if st.button("💾 Simpan Catatan", key=f"save_note_{mod.id}"):
            save_note(mod.id, note_text)
            st.success("Catatan belajar berhasil disimpan!")

    # Navigasi Sebelumnya / Selanjutnya
    st.divider()
    nav_l, _, nav_r = st.columns([1.2, 2, 1.2])
    idx_now = mod.number - 1
    if idx_now > 0:
        prev_mod = CURRICULUM[idx_now - 1]
        if nav_l.button(f"⬅️ Modul {prev_mod.number}: {prev_mod.short_title}", use_container_width=True):
            open_module(prev_mod.id)
            st.rerun()
    if idx_now < len(CURRICULUM) - 1:
        nxt_mod = CURRICULUM[idx_now + 1]
        if nav_r.button(f"Modul {nxt_mod.number}: {nxt_mod.short_title} ➡️", type="primary", use_container_width=True):
            open_module(nxt_mod.id)
            st.rerun()


# ===========================================================================
# PAGE 3: BANK DATASET & CHEAT SHEET
# ===========================================================================
def render_resources_page() -> None:
    st.title("📂 Bank Dataset Latihan & Cheat Sheet")
    st.write("Unduh seluruh dataset latihan (CSV/Excel) untuk dipraktikkan di Jupyter Notebook, Google Colab, Excel, atau Power BI.")

    tab_ds, tab_cs = st.tabs(["📊 Dataset Siap Unduh", "⚡ Cheat Sheet Data Analyst"])

    with tab_ds:
        datasets = [
            ("1. E-Commerce Indonesia (`penjualan_ecommerce`)", "360 transaksi e-commerce lintas 6 kota & 5 kategori.", get_ecommerce_dataset(), "penjualan_ecommerce"),
            ("2. Data Kotor (`data_kotor`)", "Dataset dengan duplikat, NaN, typo kapitalisasi, & outlier untuk latihan Data Cleaning.", get_dirty_dataset(), "data_kotor"),
            ("3. HR Analytics (`karyawan_hr`)", "240 data karyawan: departemen, pengalaman, jam pelatihan, kinerja, gaji, & attrition.", get_hr_dataset(), "karyawan_hr"),
            ("4. A/B Testing Checkout (`ab_test_checkout`)", "1.000 observasi eksperimen desain checkout lama vs baru.", get_ab_test_dataset(), "ab_test_checkout"),
        ]
        for title, desc, df, fname in datasets:
            with st.expander(title, expanded=False):
                st.write(desc)
                st.caption(f"Ukuran: {len(df):,} baris × {len(df.columns)} kolom")
                st.dataframe(df.head(8), use_container_width=True, hide_index=True)
                d1, d2 = st.columns(2)
                d1.download_button(
                    f"⬇️ Unduh {fname}.csv",
                    data=dataframe_to_csv_bytes(df),
                    file_name=f"{fname}.csv",
                    mime="text/csv",
                    key=f"dl_csv_{fname}",
                )
                d2.download_button(
                    f"⬇️ Unduh {fname}.xlsx",
                    data=dataframe_to_excel_bytes(df),
                    file_name=f"{fname}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    key=f"dl_xlsx_{fname}",
                )

    with tab_cs:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("#### 🐼 Pandas Cheat Sheet")
            st.code(
                "# Baca & inspeksi\n"
                "df = pd.read_csv('file.csv')\n"
                "df.info(); df.describe(); df.isna().sum()\n\n"
                "# Cleaning\n"
                "df = df.drop_duplicates()\n"
                "df['kota'] = df['kota'].str.strip().str.title()\n"
                "df['harga'] = df['harga'].fillna(df['harga'].median())\n\n"
                "# Filter & GroupBy\n"
                "df_f = df[(df['kota'] == 'Jakarta') & (df['profit'] > 0)]\n"
                "df_f.groupby('kategori', as_index=False)['pendapatan'].sum()",
                language="python",
            )
        with c2:
            st.markdown("#### 🗄️ SQL Cheat Sheet")
            st.code(
                "WITH ringkasan AS (\n"
                "    SELECT kota, COUNT(*) AS jml, SUM(pendapatan) AS rev\n"
                "    FROM penjualan\n"
                "    WHERE diskon_persen <= 15\n"
                "    GROUP BY kota\n"
                "    HAVING COUNT(*) >= 20\n"
                ")\n"
                "SELECT * FROM ringkasan\n"
                "ORDER BY rev DESC\n"
                "LIMIT 5;",
                language="sql",
            )
        st.markdown("#### 📐 Panduan Cepat Pemilihan Uji Statistik")
        st.markdown(
            "| Pertanyaan | Tipe Data | Uji Statistik |\n"
            "|---|---|---|\n"
            "| Beda rata-rata 2 grup (misal gaji pria vs wanita) | Numerik vs 2 Kategori | Welch's Two-Sample t-test |\n"
            "| Beda proporsi/konversi 2 grup (A/B Testing) | Biner (Ya/Tidak) vs 2 Kategori | Chi-Square / Two-Proportion Z-test |\n"
            "| Kekuatan hubungan linear 2 angka | Numerik vs Numerik | Korelasi Pearson (normal) / Spearman (monoton) |\n"
            "| Memprediksi angka target $Y$ dari fitur $X$ | Numerik vs Banyak Fitur | Regresi Linear (OLS) |"
        )


# ===========================================================================
# PAGE 4: SERTIFIKAT & KELOLA PROGRES
# ===========================================================================
def render_certificate_page() -> None:
    st.title("🏆 Sertifikat, Lencana & Kelola Progres")

    st.markdown("### 🏅 Lencana Pencapaian Anda")
    badges = get_earned_badges()
    if badges:
        cols = st.columns(min(4, len(badges)))
        for idx, b in enumerate(badges):
            with cols[idx % len(cols)]:
                st.markdown(
                    f"""
                    <div class="badge-card">
                        <div style="font-size:2rem;">{b['icon']}</div>
                        <div style="font-weight:700; margin:0.25rem 0;">{b['name']}</div>
                        <div style="font-size:0.8rem; opacity:0.85;">{b['desc']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
    else:
        st.info("Belum ada lencana. Selesaikan Modul 1 untuk membuka lencana pertama Anda! 🌱")

    st.divider()
    st.markdown("### 📜 Sertifikat Penyelesaian")
    min_for_cert = 6
    if stats["done_modules"] >= min_for_cert:
        st.success(
            f"Selamat, **{state['learner_name']}**! Anda telah menyelesaikan {stats['done_modules']}/{stats['total_modules']} modul "
            "dan berhak mengunduh Sertifikat Penyelesaian (buka file `.html` di browser lalu tekan `Ctrl+P` → *Save as PDF*)."
        )
        cert_html = generate_certificate_html()
        st.download_button(
            "⬇️ Unduh Sertifikat Penyelesaian (.html / Siap Cetak PDF)",
            data=cert_html.encode("utf-8"),
            file_name=f"sertifikat_data_analisis_{state['learner_name'].lower().replace(' ', '_')}.html",
            mime="text/html",
            type="primary",
        )
    else:
        st.warning(
            f"Selesaikan minimal **{min_for_cert} dari {stats['total_modules']} modul** untuk membuka Sertifikat Penyelesaian resmi. "
            f"Saat ini Anda baru menyelesaikan **{stats['done_modules']} modul**."
        )

    st.divider()
    st.markdown("### 💾 Backup & Pulihkan Progres (Penting untuk Streamlit Cloud)")
    st.write(
        "Karena Streamlit Community Cloud gratis mereset sesi setelah beberapa jam tidak aktif, "
        "unduh file progres `.json` Anda setelah belajar dan unggah kembali kapan saja untuk melanjutkan dari titik terakhir."
    )
    b1, b2 = st.columns(2)
    with b1:
        st.download_button(
            "⬇️ Ekspor Progres Belajar (.json)",
            data=export_progress_json(),
            file_name="progres_datalab_lms.json",
            mime="application/json",
            use_container_width=True,
        )
    with b2:
        uploaded_prog = st.file_uploader("⬆️ Impor File Progres (.json)", type=["json"], label_visibility="collapsed")
        if uploaded_prog is not None:
            ok = import_progress_json(uploaded_prog.read())
            if ok:
                st.success("Progres berhasil dipulihkan! Memuat ulang...")
                st.rerun()
            else:
                st.error("Format file JSON progres tidak valid.")

    with st.expander("⚠️ Zona Reset Progres"):
        st.write("Tindakan ini akan menghapus seluruh skor kuis, modul selesai, XP, dan catatan di sesi saat ini.")
        if st.button("🗑️ Reset Seluruh Progres", type="secondary"):
            reset_progress()
            st.success("Progres telah direset ke awal.")
            st.rerun()


# ===========================================================================
# ROUTER
# ===========================================================================
page = st.session_state["nav_page"]
if page == "🏠 Beranda & Peta Belajar":
    render_home_page()
elif page == "📚 Ruang Belajar (Modul 1–8)":
    render_module_page()
elif page == "📂 Bank Dataset & Cheat Sheet":
    render_resources_page()
else:
    render_certificate_page()
