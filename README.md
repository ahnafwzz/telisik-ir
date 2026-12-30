# Telisik

Telisik adalah portal pencarian untuk empat jenis informasi: film, undang-undang, berita, dan kejadian bencana. Proyek ini dikembangkan dalam bidang Sistem Temu Kembali Informasi (STKI) dengan antarmuka Streamlit.

Pengguna menulis kata kunci atau deskripsi singkat, lalu memilih satu topik atau semuanya. Hasil ditampilkan per topik karena tiap modul memakai data dan metode pencariannya sendiri, sehingga skornya tidak dibandingkan antar topik.

## Status pengembangan

Kerangka aplikasi dan antarmuka sudah tersedia. **Mesin pencari di keempat modul belum diintegrasikan**, sehingga pencarian belum mengembalikan hasil.

| Modul | Cakupan | Status |
|---|---|---|
| CineMatch | Judul film dari alur cerita | Belum diintegrasikan |
| Legal Search | Pasal dan ayat undang-undang | Belum diintegrasikan |
| News Retrieval | Topik dan peristiwa di arsip berita | Belum diintegrasikan |
| DisasterInfo | Kejadian bencana, lokasi, dan waktu | Belum diintegrasikan |

## Menjalankan aplikasi

Dibutuhkan Python dan pip.

```bash
git clone https://github.com/ahnafwzz/telisik-ir.git
cd telisik-ir
pip install -r requirements.txt
streamlit run app.py
```

## Struktur proyek

```text
app.py          titik masuk dan navigasi
topik.py        daftar modul
komponen.py     gaya dan tampilan hasil
halaman/        beranda dan halaman tiap modul
modul/          mesin pencari tiap topik
.streamlit/     pengaturan tema
```

## Menambahkan mesin pencari

Setiap modul menyediakan fungsi `cari()` di `modul/<topik>/search.py`:

```python
def cari(kueri: str, top_k: int = 5) -> list[dict]:
    ...
```

Tiap hasil berisi `judul` (str), `cuplikan` (str), dan `skor` (float). Data dan model disimpan di folder modul yang sama.

## Deploy

Aplikasi dapat di-deploy di Streamlit Community Cloud dengan memilih repositori ini dan `app.py` sebagai file utama.
