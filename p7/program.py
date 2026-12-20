
print("=== PROGRAM PENYEWAAN LAPANGAN FUTSAL ===")

total_pendapatan = 0

while True:
    print("\nMasukkan Data Pelanggan")

    nama = input("Nama pelanggan: ")

    print("\nJenis Hari:")
    print("1. Hari Biasa - Rp50.000/jam")
    print("2. Akhir Pekan - Rp75.000/jam")

    pilihan = int(input("Pilih jenis hari (1/2): "))

    if pilihan == 1:
        harga = 50000
        jenis_hari = "Hari Biasa"

    elif pilihan == 2:
        harga = 75000
        jenis_hari = "Akhir Pekan"

    else:
        print("Pilihan hari tidak valid!")
        continue

    lama_sewa = int(input("Lama sewa (jam): "))

    if lama_sewa <= 0:
        print("Lama sewa harus lebih dari 0!")
        continue

    biaya = harga * lama_sewa

    total_pendapatan += biaya

    print("\n=== DETAIL PENYEWAAN ===")
    print("Nama pelanggan:", nama)
    print("Jenis hari:", jenis_hari)
    print("Lama sewa:", lama_sewa, "jam")
    print("Total biaya: Rp", biaya)

    ulang = input("\nTambah pelanggan? (y/n): ")

    if ulang.lower() != "y":
        break

print("\n==============================")
print("Total pendapatan: Rp", total_pendapatan)
print("Program selesai.")
