def cek_kabisat(th):
    kabisat = False
    
    if th % 400 == 0:
        kabisat = True
    elif th % 4 == 0 and th % 100 != 0:
        kabisat = True
        
    return kabisat


tahun_input = int(input("Masukkan tahun yang ingin dicek: "))

hasil = cek_kabisat(tahun_input)

if hasil:
    print("Tahun", tahun_input, "termasuk tahun kabisat")
else:
    print("Tahun", tahun_input, "bukan tahun kabisat")