def czynnik(liczba):
    czynniki = []
    dzielnik = 2
    while liczba != 1: 
        while liczba % dzielnik == 0:
            czynniki.append(dzielnik)  #append dodaje nowy element
            liczba = liczba / dzielnik
        dzielnik += 1
    return czynniki
def run():
 n = int(input("podaj liczbe:"))
 print(czynnik(n))
if __name__ == "__main__":
    run()