def countDown(start):
    if (start == 0):
        return
    print(start)
    countDown(start-1)

#countDown(8)

def countUp(start, end):
    if (start == end):
        print(start)
        return
    print(start)
    countUp(start+1, end)

#countUp(0,10)

#recursive fibonacci sequence
def fibonacci(index):
    if index == 0 or index == 1:
        return 1
    else:
        return fibonacci(index-2) + fibonacci(index-1)
    
#print(fibonacci(5))

#recursive factorial
def factorial(num):
    if (num == 1):
        return 1
    else:
        return num*factorial(num-1)
    
print(factorial(3))