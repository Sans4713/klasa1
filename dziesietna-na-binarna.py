def binarne (a):
        binarna=""
        while a > 0:
            reszta=a%2
            binarna=str(reszta)+binarna
            a=a//2
        return binarna
def run():
 n=(int(input("podaj liczbe dziesietna: ")))
 print(binarne(n))
if __name__ == "__main__":
    run()