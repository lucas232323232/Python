word = input("Enter a word. | ")
#word = word.replace(r"[^a-z]","") --> doesn't work for some reason
reversedWord = ""

# for i in range(len(word)-1, -1, -1):
#     reversedWord += word[i]

for i in range(len(word)):
    reversedWord += word[len(word)-i-1]

if (reversedWord == word):
    print("It's a palindrome!")
else:
    print("It's not a palindrome.")