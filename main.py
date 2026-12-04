"""Cerita Pendek Terbaik untuk Animasi AI.

Program deterministik: menulis satu cerita pendek (Bahasa Indonesia)
ke /output/entry.txt. Teks yang sama ditulis setiap kali dijalankan.
"""

import os

STORY = (
    "Setiap malam, setelah KRL terakhir berhenti di Stasiun Bogor, Sari "
    "menyusuri gerbong kosong dan mengumpulkan payung yang tertinggal. "
    "Dua puluh tiga payung ia gantung di dinding kontrakannya, "
    "masing-masing dengan kertas kecil: tanggal, jam, dan stasiun tempat "
    "ia menemukannya. Ia tidak pernah membukanya. Payung yang dibuka "
    "akan basah lagi, katanya, jadi ia menggantungnya tertutup, seperti "
    "surat yang tak pernah dibaca. Suatu Jumat hujan deras, seorang kakek "
    "duduk di seberangnya, menatap payung lipat bermotif bunga di "
    "tangannya. \"Itu payung istri saya,\" bisiknya. \"Tertinggal tiga "
    "tahun lalu, hari ia pulang terakhir kali.\" Sari mengembalikan "
    "payung itu tanpa bertanya. Kakek itu membukanya di peron, berdiri "
    "di bawah hujan, dan untuk pertama kalinya dalam tiga tahun, ia "
    "tidak berlari mencari tempat berteduh."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
