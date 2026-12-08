"""Entry for make.fun competition u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-f1a97c01.

Writes one short story (Indonesian) to /output/entry.txt.
Deterministic: fixed text, no randomness, no network, no clock.
"""

import os

STORY = (
    "Setiap subuh, Pak Wiryo menyapu Alun-alun Kota Tua dengan sapu lidi "
    "yang gagangnya sudah mengilap seperti kaca. Di gerobaknya: sepatu merah "
    "sebelah, jam tangan retak, dan payung kuning yang tak pernah diambil "
    "siapa pun.\n"
    "\n"
    "Ia bukan pemulung. Ia pengumpul barang hilang. Setiap sore ia "
    "mengembalikan satu barang kepada pemiliknya \u2014 sepatu itu kepada anak "
    "yang menangis di halte, jam itu kepada kakek yang setiap pagi menunggu "
    "seseorang yang tak pernah datang.\n"
    "\n"
    "Pagi ini, di dalam radio rusak yang ia pungut dari got, ada surat. "
    "Amplopnya lusuh. Namanya ditulis tangan: Untuk Wiryo.\n"
    "\n"
    "Tiga puluh tahun lalu, istrinya menulis surat itu sebelum merantau dan "
    "tak pernah kembali. \u201cKalau kau membaca ini,\u201d tulisnya, "
    "\u201cberarti kau masih menyapu alun-alun yang sama. Berhentilah mencari "
    "yang hilang.\u201d\n"
    "\n"
    "Pak Wiryo menatap gerobaknya yang penuh. Lalu, untuk pertama kali dalam "
    "tiga puluh tahun, ia meninggalkan gerobak itu di tengah alun-alun "
    "\u2014 dan berjalan pulang dengan tangan kosong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
