import random

#komputer memilih angka secara acak antara 1 sampai 3
def pilihan_komputer():
    return random.randint(1, 3)

#Menentukan pemenang berdasarkan pilihan pemain dan komputer
def tentukan_pemenang(pemain, komputer):
    if pemain == komputer:
        return "seri"
    elif (pemain == 1 and komputer ==3) or (pemain == 2 and komputer == 1) or (pemain == 3 and komputer == 2):
        return "pemain"
    else:
        return "komputer" 

#Menentukan juara berdasarkan jumlah pemenang dari pemain dan komputer
def tentukan_juara(skor):
    if skor["pemain"] > skor["komputer"]:
        return "Selamat, Anda Juara!"
    elif skor["komputer"] > skor["pemain"]:
        return "Komputer Juara, coba lagi!"
    else:
        return "Permainan berakhir seri."
