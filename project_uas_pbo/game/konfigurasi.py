total_ronde = 5
nama_pilihan = {
1: "Gunting",
2: "Batu",
3: "Kertas",
}
pesan_hasil = {
"seri": "SERI",
"pemain": "ANDA MENANG",
"komputer": "KOMPUTER MENANG",
}
def buat_skor_awal():
# mengembalikan dictionary skor awal permainan.
return {"pemain": 0, "komputer": 0, "seri": 0}