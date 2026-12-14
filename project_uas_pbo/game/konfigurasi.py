total_ronde = 5  # jumlah ronde dalam satu permainan
nama_pilihan = {  # kamus untuk mengubah angka pilihan menjadi nama
    1: "Gunting",  # angka 1 berarti Gunting
    2: "Batu",  # angka 2 berarti Batu
    3: "Kertas",  # angka 3 berarti Kertas
} 

pesan_hasil = {  # kamus untuk mengubah hasil ronde menjadi teks tampilan
    "seri": "SERI",  # teks jika hasil ronde seri
    "pemain": "ANDA MENANG",  # teks jika pemain menang
    "komputer": "KOMPUTER MENANG",  # teks jika komputer menang
}

def buat_skor_awal():  # fungsi untuk membuat skor awal permainan
    # mengembalikan dictionary skor awal permainan.
    return {"pemain": 0, "komputer": 0, "seri": 0}  # semua skor dimulai dari 0