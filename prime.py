candidate = int(input("Enter the number to see if it is prime: "))
isPrime = True;

if (candidate > 2 and candidate%2 == 0):
    isPrime = False;
else:
    for factor in range(3, candidate, 2):
        print(f"factor = {factor}")
        if candidate%factor == 0:
            isPrime = False
            print("found a factor, will break")
            break

if isPrime:
    print("The number is prime!")
else:
    print("The number is not prime.")