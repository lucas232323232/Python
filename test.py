repeat = True

while repeat == True:
    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number: "))
    show = False
    op = input("Enter the operation you would like to perform: ")
    if op.lower() in ("+", "add", "addition", "combine", "plus"):
        print("here")
        answer = num1+num2
        opStr = "+"
        show = True
    elif op == "-":
        answer = num1-num2;
        opStr = "-"
        show = True
    elif op == "/":
        answer = num1/num2
        opStr = "/"
        show = True
    elif op == "*":
        answer = num1*num2
        opStr = "*"
        show = True
    else:
        print("That is not a valid operation. Please try again.")
    if show:
        #print(str(num1) + " " + opStr + " " + str(num2) + " = " + str(answer))
        print(f"{num1} {opStr} {num2} = {answer}")

    again = input("Do you want to use the calculator again? Please enter 'y' or 'n': ")
    if again == "n":
        repeat = False
    print("")

print("Thank you for using the calculator!")