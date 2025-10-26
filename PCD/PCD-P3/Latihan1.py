import math
def hitung_luas_persegi_panjang(p, l):
    luas = p * l
    return luas

def hitung_keliling_persegi_panjang(p, l):
    keliling = 2 * (p+l)
    return keliling

#input pengguna
panjang = float(input("Masukkan panjang : "))
lebar = float(input("Masukkan lebar : "))

#Hasil perhitungan
luas = hitung_luas_persegi_panjang(panjang, lebar) 
keliling = hitung_keliling_persegi_panjang(panjang, lebar) 
print("----------Hasil----------")
print(f"Luas Persegi Panjang : {luas:.2f}")
print(f"keliling Persegi Panjang : {keliling:.2f}")
