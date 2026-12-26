def silnia(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * silnia(n-1)

def run():
 n = int(input("podaj liczbe: "))
 print(silnia(n))
if __name__ == "__main__":
    run()