#SQUARE
# size = int(input("Enter the size of the square: "))

# for i in range(size):
#     for k in range(size):
#         print("* ", end="")
#     print("", end = "\n")
#print("") is the same as print("", end = "\n") - Python does this for you.

#RECTANGLE
# height = int(input("Enter the height of the rectangle: "))
# width = int(input("Enter the width of the rectangle: "))
# for i in range(height):
#     for k in range(width):
#         print("* ", end = "")
#     print()

#RIGHT TRIANGLE
size = int(input("Enter size of right triangle: "))
for i in range(1, size+1):
    for k in range(i):
        print("* ", end="")
    print()