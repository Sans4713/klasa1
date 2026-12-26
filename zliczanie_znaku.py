def zlicz(tekst, znak):
    licznik = 0
    for litera in tekst:
        if litera == znak:
            licznik = licznik + 1
    return licznik

tekst = input("podaj tekst: ")
znak = input("podaj znak: ")
print("liczba wystapien:", zlicz(tekst, znak))