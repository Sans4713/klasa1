import nwd
import nww
import sito_eratostenesa
import fibonacci_iteracja
import fibonacci_rekurencja
import silnia_iteracja
import silnia_rekurencja
import czynniki
import dziesietna_na_binarna
import binarna_na_dziesietna
import naj_najw_lista
import palindrom
import odwracanie_wyrazu
import zliczanie_znaku

def main():
    while True:
        print()
        print("biblioteka algorytmow")
        print("1. nwd")
        print("2. nww")
        print("3. sito eratostenesa")
        print("4. fibonacci iteracyjnie")
        print("5. fibonacci rekurencyjnie")
        print("6. silnia iteracyjnie")
        print("7. silnia rekurencyjnie")
        print("8. rozklad na czynniki pierwsze")
        print("9. dziesietna na binarna")
        print("10. binarna na dziesietna")
        print("11. najmniejszy i najwiekszy element")
        print("12. palindrom")
        print("13. odwracanie wyrazu")
        print("14. zliczanie wystapien znaku")
        print("0. koniec")

        wybor = input("wybierz program: ")

        if wybor == "1":
            nwd.run()
        elif wybor == "2":
            nww.run()
        elif wybor == "3":
            sito_eratostenesa.run()
        elif wybor == "4":
            fibonacci_iteracja.run()
        elif wybor == "5":
            fibonacci_rekurencja.run()
        elif wybor == "6":
            silnia_iteracja.run()
        elif wybor == "7":
            silnia_rekurencja.run()
        elif wybor == "8":
            czynniki.run()
        elif wybor == "9":
            dziesietna_na_binarna.run()
        elif wybor == "10":
            binarna_na_dziesietna.run()
        elif wybor == "11":
            naj_najw_lista.run()
        elif wybor == "12":
            palindrom.run()
        elif wybor == "13":
            odwracanie_wyrazu.run()
        elif wybor == "14":
            zliczanie_znaku.run()
        elif wybor == "0":
            break
        else:
            print("nie ma takiej opcji")

if __name__ == "__main__":
    main()
