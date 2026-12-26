
def sito(a):
    if a < 2:
        return[]
    sito = [True] * (a + 1)
    sito[0],sito[1] = False, False
    wynik = []
    for i in range(2, a + 1):
     if sito[i]:
        j = i + i
        while j <= a:
           sito[j] = False
           j += i
    for i in range(len(sito)):   # len ile jest elementow w tej liczbie
       if sito[i]:
          wynik.append(i)
       else:
          continue
    return wynik 

def run():
 n = int(input("podaj zakres: "))
 print(sito(n))
if __name__ == "__main__":
    run()
        
