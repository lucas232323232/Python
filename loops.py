# fruits = ["apple", "banana", "six seven"]
# for fruit in fruits:
#     print(fruit)

# numbers = [1,2,3,4,5]
# for i in numbers:
#     print(i)

#3 main ways to write for loops

#1: for i in range(stop):
#will get you a number in the range [0, stop) or [0, stop-1]
for i in range(4):
    print(i)
print()

#2: for i in range(start, stop):
#will get you a number in the range [start, stop) or [start, stop-1]
for i in range(2, 6):
    print(i)
#will print 2, 3, 4, 5 but NOT 6
print()

#3: for i in range(start, stop, step):
#most similar to java
#will get you a number in the range [start, stop) while changing the counter variable
#by step (any value of step, even negatives)

for i in range(2, 11, 2):
    print(i)
#will print 2, 4, 6, 8, 10, but NOT 12
#will NOT print any numbers in between
print()

for i in range(5, -1, -1):
    print(i)
#might be an error? Start at 5, end at -1 (0 inclusive), go down by 1 each time
#so should be 5, 4, 3, 2, 1, 0