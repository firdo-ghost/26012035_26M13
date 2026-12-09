#tabel_perkalian.py
#Menampilkan tabel perkalian angka dari 1 sampai 10

angka = int(input("Tabel perkalian angka: "))

for i in range(1, 11):
    hasil = angka * i
    print(f"{angka} x {i} = {hasil}")
