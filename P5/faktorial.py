

n = int(input("n: "))

if n < 0:
    print("Faktorial bilangan negatif tidak ada")
elif n == 0:
    print("0! = 1")
else:
    total = 1
    proses = ""

    for i in range(n, 0, -1):
        total *= i
        proses += str(i)
        if i > 1:
            proses += " x "

    print(f"{n}! = {proses} = {total}")
  
