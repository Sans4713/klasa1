def silnia(n):
    wynik = 1
    for i in range(1, n + 1):
        wynik = wynik * i
    return wynik

def run():
    n = int(input("podaj liczbe: "))
    print(silnia(n))

if __name__ == "__main__":
    run()