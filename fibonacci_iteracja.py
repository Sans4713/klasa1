def run():
    ile = int(input("ile wyrazow w ciagu: "))
    a, b = 0, 1

    for i in range(ile):
        print(a, end=" ")
        a, b = b, a + b
    print()

if __name__ == "__main__":
    run()