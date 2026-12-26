def najmniejszy(lista):
    wynik = lista[0]
    for i in lista:
        if i < wynik:
            wynik = i
    return wynik

def najwiekszy(lista):
    wynik = lista[0]
    for i in lista:
        if i > wynik:
            wynik = i
    return wynik

def run():
    lista = input("podaj liczby oddzielone spacja: ").split()
    liczby = []
    for i in lista:
        liczby.append(int(i))
    print("najmniejszy:", najmniejszy(liczby))
    print("najwiekszy:", najwiekszy(liczby))
if __name__ == "__main__":
    run()