from modul import bencana, berita, film, hukum

TOPIK = {
    "film": {"nama": "Film", "judul": "CineMatch", "warna": "#f2b84b", "cari": film.cari,
             "info": "Temukan judul film dari alur cerita yang kamu ingat.",
             "contoh": "billionaire armor suit"},
    "hukum": {"nama": "Hukum", "judul": "Legal Search", "warna": "#5aa2ff", "cari": hukum.cari,
              "info": "Telusuri pasal dan ayat di undang-undang.",
              "contoh": "pasal pencemaran nama baik"},
    "berita": {"nama": "Berita", "judul": "News Retrieval", "warna": "#4fd1a5", "cari": berita.cari,
               "info": "Cari topik dan peristiwa di arsip berita.",
               "contoh": "harga beras"},
    "bencana": {"nama": "Bencana", "judul": "DisasterInfo", "warna": "#ff6f6f", "cari": bencana.cari,
                "info": "Lihat kejadian bencana, lokasi, dan waktunya.",
                "contoh": "banjir bandang"},
}
