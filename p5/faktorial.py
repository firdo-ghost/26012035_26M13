#faktorial.py
#Menghitung faktorial dari angka yang dimasukkan pengguna
n = int(input("n: "))

if n < 0:
    print("Faktorial bilangan negatif tidak ada")
elif n == 0:
    print("0! = 1")
else:
    total = 1

    for i in range(n, 0, -1):
        total *= i

    proses = " x ".join(str(i) for i in range(n, 0, -1))

    print(f"{n}! = {proses} = {total}")
