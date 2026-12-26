def nwd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def run():
 a = int(input("podaj pierwsza liczbe: "))
 b = int(input("podaj druga liczbe: "))
 print("nwd =", nwd(a, b))
if __name__ == "__main__":
    run()