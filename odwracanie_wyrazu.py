def odwroc(tekst):
    return tekst[::-1]

def run():
    tekst = input("podaj wyraz: ")
    print(odwroc(tekst))
if __name__ == "__main__":
    run()
