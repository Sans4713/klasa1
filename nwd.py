def nwd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

a = int(input("podaj pierwsza liczbe: "))
b = int(input("podaj druga liczbe: "))
print("nwd =", nwd(a, b))