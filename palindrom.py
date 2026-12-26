def palindrom(tekst):
    if tekst == tekst[::-1]:
        return True
    else:
        return False

def run():
 tekst = input("podaj tekst: ")
 if palindrom(tekst):
    print("to jest palindrom")
 else:
    print("to nie jest palindrom")
if __name__ == "__main__":
    run()