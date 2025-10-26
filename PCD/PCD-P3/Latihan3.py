# input pengguna
angka1 = int(input("Masukkan angka pertama: "))
angka2 = int(input("Masukkan angka kedua: "))

# menyimpan angka
data = [angka1, angka2]

# fungsi max   
hasil_max = max(data)
print("-----------------------------------")
print(f"Nilai maksimum antara {angka1} dan {angka2} adalah {hasil_max}.")
print("-----------------------------------")

# fungsi min   
hasil_min = min(data)
print("-----------------------------------")
print(f"Nilai minimum antara {angka1} dan {angka2} adalah {hasil_min}.")
print("-----------------------------------")

# fungsi ganjil genap
def odd_even(angka):
    if angka % 2 == 0:
        return "Genap"
    else:
        return "Ganjil"
    
hasil_odd_even1 = odd_even(int(angka1))
hasil_odd_even2 = odd_even(int(angka2))

print(f"Angka {angka1} adalah {hasil_odd_even1}.")
print(f"Angka {angka2} adalah {hasil_odd_even2}.")
print("----------------------------------")