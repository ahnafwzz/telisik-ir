import streamlit as st


def pasang_gaya():
    st.markdown("""<style>
    .block-container {max-width: 1150px; padding-top: 5rem}
    .stApp {background: radial-gradient(ellipse at 50% 0, #19203180, transparent 60%), #0b0e15}
    .lencana {width: fit-content; margin: 0 auto 1rem; padding: .35rem 1rem; border: 1px solid #2b3242;
              border-radius: 99px; font-size: .85rem; opacity: .7}
    .judul {text-align: center; font-size: clamp(2rem, 4vw, 3.1rem); font-weight: 800; line-height: 1.2;
            letter-spacing: -.02em; margin-bottom: .75rem}
    .sub {text-align: center; opacity: .6; margin-bottom: 1.5rem}
    .st-key-cari [data-baseweb="input"], .st-key-cari [data-baseweb="base-input"] {background: #141924; border-radius: 99px}
    .st-key-cari input {padding: .9rem 1.4rem}
    .st-key-cari button {border-radius: 99px; min-height: 3.2rem}
    [class*="st-key-kartu_"] h3 {font-size: 1.4rem; padding: .25rem 0}
    [class*="st-key-kartu_"] p {font-size: .95rem}
    [class*="st-key-kartu_"] [data-testid="stMarkdownContainer"] p {line-height: 1.6}
    .stAppDeployButton {display: none}
    [class*="st-key-kartu_"] {background: #121722; border-color: #252c3b; transition: transform .2s, border-color .2s}
    [class*="st-key-kartu_"]:hover {transform: translateY(-4px); border-color: #56607a}
    [class*="st-key-kartu_"] [data-testid="stPageLink"] {margin-top: auto}
    [class*="st-key-kartu_"] [data-testid="stPageLink"] a {width: 100%; justify-content: center; border: 1px solid #2b3242;
              border-radius: 10px; background: #1b2130}
    [data-testid="stBaseButton-primaryFormSubmit"] p {color: #0b0e15}
    </style>""", unsafe_allow_html=True)


def tampil_hasil(topik, kueri):
    hasil = topik["cari"](kueri)
    if not hasil:
        st.info(f"Belum ada hasil. Modul {topik['nama'].lower()} belum diisi atau kueri tidak cocok.")
    for h in hasil:
        with st.container(border=True):
            st.subheader(h["judul"])
            st.write(h["cuplikan"])
            st.caption(f"Skor {h['skor']:.3f}")


def halaman_modul(kunci):
    from topik import TOPIK

    t = TOPIK[kunci]
    st.title(t["judul"])
    st.caption(t["info"])
    kueri = st.text_input("Kueri", placeholder=f"Contoh: {t['contoh']}", key=f"q_{kunci}")
    if kueri.strip():
        tampil_hasil(t, kueri)
