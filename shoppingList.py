repeat = True
list = []


nums = [1, 2, 3]
print(nums)
#nums.remove(nums[0])
nums.pop(0)
print(nums)

print("You want to make a shopping list.")
while repeat:
    print("This is your list so far:")
    #print(list)
    if (len(list) == 0):
        print("Nothing!")
    for i in range(0, len(list)):
        if (i < len(list)-2):
            print(list[i] + ", ", end = "")
        elif (i == len(list)-2):
            print(list[i] + " and ", end = "")
        else:
            print(list[i], end = "")
    print()
    action = input("Would you like to add ('a') or remove ('r') from your shopping list, or are you done ('d')? | ")
    if action == "a":
        add = input("What would you like to add? | ")
        list.append(add)
    elif action == "r":
        remove = input("What would you like to remove? | ")
        if (remove in list):
            list.remove(remove)
        else:
            print("That's not an item in your list.")
    elif action == "d":
        repeat = False
    else:
        print("That's not a valid command.")

print("\nThis is your shopping list:")
if (len(list) == 0):
        print("Nothing!")
for i in range(0, len(list)):
    if (i < len(list)-2):
        print(list[i] + ", ", end = "")
    elif (i == len(list)-2):
        print(list[i] + " and ", end = "")
    else:
        print(list[i], end = "")