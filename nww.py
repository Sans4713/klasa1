def nwd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def nww(a, b):
    return abs(a * b) // nwd(a, b)

a = int(input("podaj pierwsza liczbe: "))
b = int(input("podaj druga liczbe: "))
print("nww =", nww(a, b))