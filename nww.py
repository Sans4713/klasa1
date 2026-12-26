def nwd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def nww(a, b):
    return abs(a * b) // nwd(a, b)

def run():
 a = int(input("podaj pierwsza liczbe: "))
 b = int(input("podaj druga liczbe: "))
 print("nww =", nww(a, b))
if __name__ == "__main__":
    run()