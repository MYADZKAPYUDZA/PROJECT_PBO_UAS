import platform
from django.shortcuts import render, redirect
from .konfigurasi import total_ronde, nama_pilihan, pesan_hasil, buat_skor_awal
from .logika import pilihan_komputer, tentukan_pemenang, tentukan_juara

def mulai (request):
    request.session['skor'] = buat_skor_awal()
    request.session['putaran'] = 0
    request.session['terakhir'] = None
    return redirect('main')

def main(request):
    if 'skor' not in request.session:
        return redirect('mulai')

    skor = request.session['skor']
    putaran = request.session['putaran']

    if request.method == 'POST':
        pilihan = request.POST.get ('pilihan')
        if pilihan in ('1', '2', '3') and putaran < total_ronde:
            pemain = int(pilihan)
            komputer = pilihan_komputer()
            hasil = tentukan_pemenang(pemain, komputer)
            skor[hasil] +=1
            putaran += 1
            request.session['skor'] = skor
            request.session['putaran'] = putaran
            request.session['terakhir'] = {'pemain' : nama_pilihan[pemain], 'komputer' : nama_pilihan[komputer], 'hasil' : pesan_hasil[hasil]}
        return redirect('main')
    
    konteks = {
        'skor': skor,
        'putaran': putaran,
        'ronde_ke': putaran + 1,
        'total_ronde': total_ronde,
        'terakhir': request.session.get('terakhir'),
    }    

    if putaran >= total_ronde:
        konteks['juara'] = tentukan_juara(skor)
        konteks ['nama_komputer'] = platform.node()
        return render(request, 'game/hasil.html', konteks)

    return render(request, 'game/ronde.html', konteks)
