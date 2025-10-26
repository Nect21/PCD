# Input jumlah data
total = int(input("Masukkan banyak angka yang ingin dimasukkan? "))

#list kosong untuk menyimpan angka
list = []

# Input angka satu per satu
for i in range(total):
    angka = float(input(f"Masukkan angka ke-{i+1}: "))
    list.append(angka)

# Menentukan nilai maksimum
nilai_maksimum = max(list)

# hasil
print("===============================")
print("Nilai maksimum dari data yang dimasukkan adalah:", nilai_maksimum)