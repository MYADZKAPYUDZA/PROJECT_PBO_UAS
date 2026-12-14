import random

def pilihan_komputer():
    return random.randint(1, 3)

def tentukan_pemenang(pemain, komputer):
    if pemain == komputer:
        return "seri"
    elif (pemain == 1 and komputer ==3) or (pemain == 2 and komputer == 1) or (pemain == 3 and komputer == 2):
        return "pemain"
    else:
        return "komputer" 

def tentukan_juara(skor):
    if skor["pemain"] > skor["komputer"]:
        return "Selamat, Anda Juara!"
    elif skor["komputer"] > skor["pemain"]:
        return "Komputer Juara, coba lagi!"
    else:
        return "Permainan berakhir seri."