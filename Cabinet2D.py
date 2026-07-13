Cabinet = [
    ["Spoon", "-", "-", "Fork"],
    ["Six Seven", "-", "-", "-"],
    ["Spork", "Plates", "-", "-"]
]

for row in range(len(Cabinet)):
    for col in range(len(Cabinet[0])):
        print(Cabinet[row][col] + " ", end = "")
    print()