import streamlit as st

from komponen import pasang_gaya

st.set_page_config(page_title="Telisik", page_icon="🔎", layout="wide")
pasang_gaya()
st.logo('<svg xmlns="http://www.w3.org/2000/svg" width="110" height="28"><text x="0" y="21" '
        'font-family="sans-serif" font-size="21" font-weight="800" fill="#eef1f6">Telisik</text></svg>',
        size="large")

halaman = [
    st.Page("halaman/beranda.py", title="Pencarian", default=True),
    st.Page("halaman/film.py", title="Film"),
    st.Page("halaman/hukum.py", title="Hukum"),
    st.Page("halaman/berita.py", title="Berita"),
    st.Page("halaman/bencana.py", title="Bencana"),
]
st.navigation(halaman, position="top").run()
