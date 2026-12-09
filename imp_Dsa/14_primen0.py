n = int(input("e"))

if (n<=1):
    print(f"{n} is not a prime")

for i in range(2,n):
    if n % i == 0:
        print(f"{n} is not a prime")
        break
    else:
        print(f"{n} is a prime")
