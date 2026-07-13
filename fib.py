length = int(input("How many numbers of the Fibonacci sequence would you like? | "))
#we're gonna use the {1, 1, 2, 3, ...} version
sequence = []
for i in range(length):
    if (i == 0 or i == 1):
        sequence.append(1)
    else:
        sequence.append(sequence[i-2] + sequence[i-1])

print("This is your sequence:")
print(sequence)