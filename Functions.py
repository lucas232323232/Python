#in python, methods could return something, but they don't have to.
def add (a, b):
    return a+b

ans = add(5,3)
print(ans)

def printsum (a, b):
    print(a+b)
#notice for printsum, there is nothing to return

def getFirstLetter(str):
    output = str[0]
    return output

print(getFirstLetter("brain"))