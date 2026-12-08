# def binarne (a):
#         binarna=""
#         while a > 0:
#             reszta=a%2
#             binarna=str(reszta)+binarna
#             a=a//2
#         return binarna
# print(binarne(11111))

# def dziesietne (a):
#       if a not "01":
#        raise ValueError ("to nie jest system dwojkowy😭")
#       potega = 0
#       dziesietna = 0
#       for i in (a[::-1]):
#             dziesietna+=int(i)*(2 ** potega)
#             potega+=1
#       return dziesietna
# print(dziesietne("1101"))
      
def dz_sz (a):
    slownik = {
    "a":10,
    "b":11,
    "c":12,
    "d":13,
    "e":14,
    "f":15,
    }
    binarna=""
    while a > 0:
     reszta=a%16
     if reszta > 9:
        binarna =str(slownik(reszta)) + binarna
     else 
       binarna=str(reszta)+binarna
     a=a//16 
    return binarna
print(dz_sz(123))