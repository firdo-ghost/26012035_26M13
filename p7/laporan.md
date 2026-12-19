Tujuan program:
Membantu pengelola lapangan futsal menghitung biaya penyewaan dan total pendapatan dari pelanggan.

1.Memahami masalah

A.Input (data yang dimasukkan)

1.Nama pelanggan.
2.Jenis hari penyewaan.
3.Lama penyewaan dalam jam.
4.Jumlah pelanggan yang ingin dicatat.

B.Proses (perhitungan)

Jenis hari      Harga per jam
Hari biasa        Rp50.000
Akhir pekan       Rp75.000
rumus : total biaya = lama sewa x harga per jam

2.Membuat Contoh Input dan Output.

A.Contoh input
aku mencoba menggunakan 2 pelanggan 

penggunaan pertama 
Nama   : Andi
Jenis  : hari Hari biasa
Lama   : sewa 2 jam
Harga  : per jam Rp50.000

penggunaan kedua 
Nama   : Budi
Jenis  : hari Akhir pekan
Lama   : sewa 3 jam
Harga  : per jam Rp75.000

B.Contoh output yang diharapkan

=== PENYEWAAN LAPANGAN FUTSAL ===

Nama pelanggan: Andi
Jenis hari: Hari biasa
Lama sewa: 2 jam
Total biaya: Rp100000

Nama pelanggan: Budi
Jenis hari: Akhir pekan
Lama sewa: 3 jam
Total biaya: Rp225000

===============================
Total pendapatan: Rp325000


3.Membuat Pseudocode

A.Rancangan pseudocode

berikut pseudocode program penyewaan lapangan futsal saya:

MULAI

Buat total_pendapatan = 0

ULANGI:
    Masukkan nama pelanggan
    Tampilkan pilihan jenis hari
    Masukkan pilihan jenis hari
    Masukkan lama penyewaan

    JIKA jenis hari = 1:
        harga = 50000
    JIKA TIDAK JIKA jenis hari = 2:
        harga = 75000
    JIKA TIDAK:
        Tampilkan "Pilihan tidak valid"

    JIKA pilihan valid:
        Hitung biaya = harga × lama_sewa
        Tampilkan biaya
        Tambahkan biaya ke total_pendapatan

    Tanyakan apakah ingin menambah pelanggan

SAMPAI pengguna menjawab tidak

Tampilkan total_pendapatan

SELESAI. 


