# def binarne (a):
#         binarna=""
#         while a > 0:
#             reszta=a%2
#             binarna=str(reszta)+binarna
#             a=a//2
#         return binarna
# print(binarne(11111))

def dziesietne (a):
      for i in a:
        if i not in "01":
         raise ValueError ("to nie jest system dwojkowy")
      potega = 0
      dziesietna = 0
      for i in (a[::-1]):
            dziesietna+=int(i)*(2 ** potega)
            potega+=1
      return dziesietna
def run():
 n=(input("podaj liczbe binarna: "))
 print(dziesietne(n))
if __name__ == "__main__":
    run()
      
# def dz_sz (a):
#     slownik = {
#     "a":10,
#     "b":11,
#     "c":12,
#     "d":13,
#     "e":14,
#     "f":15,
#     }
#     binarna=""
#     while a > 0:
#      reszta=a%16
#      if reszta > 9:
#         binarna =str(slownik(reszta)) + binarna
#      else 
#        binarna=str(reszta)+binarna
#      a=a//16 
#     return binarna
# print(dz_sz(123))