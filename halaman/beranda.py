import streamlit as st

from komponen import tampil_hasil
from topik import TOPIK

st.markdown('<div class="lencana">1 portal • 4 modul pencarian</div>'
            '<div class="judul">Cari film, hukum, berita, dan bencana</div>'
            '<p class="sub">Tulis kata kunci atau ceritakan singkat apa yang kamu cari.</p>',
            unsafe_allow_html=True)

def isi_contoh(teks):
    st.session_state.kueri = teks


_, tengah, _ = st.columns([1, 4, 1])
with tengah:
    with st.form("cari", border=False):
        kiri, kanan = st.columns([6, 1], vertical_alignment="center", gap="small")
        kueri = kiri.text_input("Kueri", key="kueri", label_visibility="collapsed",
                                placeholder="Contoh: banjir bandang, pasal pidana...")
        kanan.form_submit_button("Cari", type="primary", width="stretch")

with st.container(horizontal_alignment="center"):
    pilihan = st.pills(
        "Topik", ["semua", *TOPIK], default="semua", label_visibility="collapsed", width="content",
        format_func=lambda k: TOPIK[k]["nama"] if k in TOPIK else "Semua",
    ) or "semua"

with st.container(horizontal=True, horizontal_alignment="center", vertical_alignment="center"):
    st.caption("Contoh cepat:", width="content")
    for teks in ("armor suit", "pasal UU", "banjir"):
        st.button(teks, type="tertiary", on_click=isi_contoh, args=(teks,))

if kueri.strip():
    for kunci, t in TOPIK.items():
        if pilihan in ("semua", kunci):
            st.markdown(f"#### {t['nama']}")
            tampil_hasil(t, kueri)
else:
    st.write("")
    for kolom, (kunci, t) in zip(st.columns(4), TOPIK.items()):
        with kolom.container(border=True, height="stretch", key=f"kartu_{kunci}"):
            st.markdown(f'<b style="color:{t["warna"]};font-size:.8rem;letter-spacing:.08em">{list(TOPIK).index(kunci) + 1:02d} • {t["nama"].upper()}</b>', unsafe_allow_html=True)
            st.subheader(t["judul"])
            st.write(t["info"])
            st.page_link(f"halaman/{kunci}.py", label="Buka modul →", width="stretch")
