from Deck import Deck
from Card import Card

cards = Deck(True)
cards.shuffle()

playerMainPile = Deck(False)
opponentMainPile = Deck(False)
for i in range(0, 26):
    playerMainPile.add(cards.discard())

for i in range(0, 26):
    opponentMainPile.add(cards.discard())

playerWinPile = Deck(False)
opponentWinPile = Deck(False)
    
playerWin = False
opponentWin = False

while True:
    
    if (opponentMainPile.getLength() > 0):
        print("The opponent draws a card from their main pile, it is: ", end = "")
        opponentDiscarded = opponentMainPile.discard()
        print(opponentDiscarded)
    else:
        print("The opponent has no cards left in their main pile.")
        if (opponentWinPile.getLength() == 0):
            print("The opponent has no cards in their win pile either.")
            print("You win!")
            playerWin = True
            break
        else:
            print("They shuffle their win pile and shift it over to their main pile.")
            opponentWinPile.shuffle()
            opponentMainPile = opponentWinPile
            opponentWinPile = Deck(False)
            opponentDiscarded = opponentMainPile.discard()
            print(opponentDiscarded)
    
    if (playerMainPile.getLength() > 0):
        print("You draw a card from your main pile, it is: ", end = "")
        playerDiscarded = playerMainPile.discard()
        print(playerDiscarded)
    else:
        print("You have no cards left in your main pile.")
        if (playerWinPile.getLength() == 0):
            print("You have no cards in your win pile either.")
            print("You lose.")
            opponentWin = True
            break
        else:
            print("You shuffle your win pile and shift it over to your main pile.")
            playerWinPile.shuffle()
            playerMainPile = playerWinPile
            playerWinPile = Deck(False)
            playerDiscarded = playerMainPile.discard()
            print(playerDiscarded)
    
    #playerDiscarded and opponentDiscarded are the two cards
    if (playerDiscarded.getWarValue() > opponentDiscarded.getWarValue()):
        print("You win this round.")
        playerWinPile.add(playerDiscarded)
        playerWinPile.add(opponentDiscarded)

    elif (playerDiscarded.getWarValue() < opponentDiscarded.getWarValue()):
        print("The opponent wins this round.")
        opponentWinPile.add(playerDiscarded)
        opponentWinPile.add(opponentDiscarded)
    else:
        playerWarPile = Deck(False)
        opponentWarPile = Deck(False)
        playerWarPile.add(playerDiscarded)
        opponentWarPile.add(opponentDiscarded)
        while True:
            print("WAR!!!")

            #opponent war
            for i in range(4):
                if (opponentMainPile.getLength() > 0):
                    if (i < 3):
                        opponentWarPile.add(opponentMainPile.discard())
                    else:
                        print("The opponent places their 3 cards.")
                        print("Now it's time to reveal their final one!")
                        opponentFinalCard = opponentMainPile.discard()
                        opponentWarPile.add(opponentFinalCard)
                        print("They reveal their final card to be a: " + str(opponentFinalCard))
                else:
                    if (opponentWinPile.getLength() > 0):
                        opponentWinPile.shuffle()
                        opponentMainPile = opponentWinPile
                        opponentWinPile = Deck(False)
                        i-=1
                    else:
                        print("The opponent has no cards remaining for war, so you win!")
                        playerWin = True
                        break
            
            #player war
            for i in range(4):
                if (playerMainPile.getLength() > 0):
                    if (i < 3):
                        playerWarPile.add(playerMainPile.discard())
                    else:
                        print("You place 3 cards.")
                        print("Now it's time to reveal your final one!")
                        playerFinalCard = playerMainPile.discard()
                        playerWarPile.add(playerFinalCard)
                        print("You reveal your final card to be a: " + str(playerFinalCard))
                else:
                    if (playerWinPile.getLength() > 0):
                        playerWinPile.shuffle()
                        playerMainPile = playerWinPile
                        playerWinPile = Deck(False)
                        i-=1
                    else:
                        print("You have no cards remaining for war, so you lose.")
                        opponentWin = True
                        break

            if (playerWin or opponentWin):
                break
            else:
                #you have playerFinalCard and opponentFinalCard
                if playerFinalCard.getWarValue() > opponentFinalCard.getWarValue():
                    print("You WIN the WAR! You gain all of the cards from the war.")
                    for card in playerWarPile.getDeck():
                        playerWinPile.add(card)
                    for card in opponentWarPile.getDeck():
                        playerWinPile.add(card)
                    break
                elif playerFinalCard.getWarValue() < opponentFinalCard.getWarValue():
                    print("You LOSE the WAR. The opponent gains all of the cards from the war.")
                    for card in playerWarPile.getDeck():
                        opponentWinPile.add(card)
                    for card in opponentWarPile.getDeck():
                        opponentWinPile.add(card)
                    break
                #if they go to war AGAIN, then my code should account for it b/c of the while loop.

    #the end of a turn is reached here
    #for testing purposes a lot will be printed
    print()
    print("------------END OF TURN------------")
    print()
    print("Player's Main Pile: " + str(playerMainPile))
    print("Length = " + str(playerMainPile.getLength()))
    print()
    print("Player's Win Pile: " + str(playerWinPile))
    print("Length = " + str(playerWinPile.getLength()))

    print("------")
    print()
    print("Opponent's Main Pile: " + str(opponentMainPile))
    print("Length = " + str(opponentMainPile.getLength()))
    print()
    print("Opponent's Win Pile: " + str(opponentWinPile))
    print("Length = " + str(opponentWinPile.getLength()))

    confirm = input("Please press enter to move on, or 'end' to stop: | ")
    if confirm == "end":
        break

    print()
    print()
    print()
    print("------------START OF NEW TURN------------")
    print()
    print()
    print()

                
print("GGs")