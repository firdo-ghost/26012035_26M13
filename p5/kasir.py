#kasir.py
#Memasukkan harga barang berkali-kali sampai pengguna memasukkan angka 0
total = 0
jumlah = 0

while True:
    harga = int(input("Harga barang (0 untuk selesai): "))

    if harga == 0:
        break

    total += harga
    jumlah += 1

print(f"Jumlah barang : {jumlah}")
print(f"Total belanja : Rp{total:,}".replace(",", "."))
