def binarne (a):
        binarna=""
        while a > 0:
            reszta=a%2
            binarna=str(reszta)+binarna
            a=a//2
        return binarna
n=(int(input("podaj liczbe dziesietna: ")))
print(binarne(n))