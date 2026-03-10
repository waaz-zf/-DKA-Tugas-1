def fib_ke_n(n):
    x = 0
    y = 1
    
    for i in range(1, n + 1):
        hasil = x + y
        x = y
        y = hasil
        
    return x


def tampil_fibonacci(n):
    angka1 = 0
    angka2 = 1
    
    print("Barisan Fibonacci:")
    
    for i in range(n):
        print(angka1, end=" ")
        jumlah = angka1 + angka2
        angka1 = angka2
        angka2 = jumlah


n = int(input("Masukkan jumlah suku: "))

nilai = fib_ke_n(n)
print("Nilai Fibonacci ke", n, "adalah", nilai)

tampil_fibonacci(n)