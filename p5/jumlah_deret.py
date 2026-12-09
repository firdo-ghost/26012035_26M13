#jumlah_deret.py
#Tugas 5: 
#Memasukkan angka, menampilkan deret dari 1 sampai angka tersebut, lalu menghitung jumlahnya.
n = int(input("Sampai angka berapa: "))

total = 0

for i in range(1, n + 1):
    print(i, end=" ")
    total += i

print()
print(f"Jumlah 1 sampai {n} = {total}")
