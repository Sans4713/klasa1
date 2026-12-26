def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

def run():
    ile = int(input("ile wyrazow w ciagu: "))

    for i in range(ile):
        print(fibonacci(i), end=" ")
    print()

if __name__ == "__main__":
    run()