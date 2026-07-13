from random import randint

repeat = True
while repeat:
    #1 = rock, 2 = paper, 3 = scissors
    cpu = randint(1,3)
    user = input("What do you want to choose, rock, paper, or scissors? | ")

    if (user == "rock" and cpu == 1):
        print("It's a tie! You and the computer both chose rock.")
    elif (user == "rock" and cpu == 2):
        print("You lose! You chose rock and the computer chose paper.")
    elif (user == "rock" and cpu == 3):
        print("You win! You chose rock and the computer chose scissors.")

    elif (user == "paper" and cpu == 1):
        print("You win! You chose paper and the computer chose rock.")
    elif (user == "paper" and cpu == 2):
        print("It's a tie! You and the computer both chose paper.")
    elif (user == "paper" and cpu == 3):
        print("You lose! You chose paper and the computer chose scissors.")

    elif (user == "scissors" and cpu == 1):
        print("You lose! You chose scissors and the computer chose rock.")
    elif (user == "scissors" and cpu == 2):
        print("You win! You chose scissors and the computer chose paper!")
    elif (user == "scissors" and cpu == 3):
        print("It's a tie! Both you and the computer chose scissors.")

    else:
        print("You did not enter a valid choice.")

    again = input("Do you want to play again? | ")
    if (again == "no"):
        repeat = False
    else:
        print("")
print("\nThanks for playing!")