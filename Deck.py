from Card import Card
from random import randint

class Deck():
    def __init__(self, fill):
        self.deck = []
        if fill == True:
            for suit in range(0,4):
                for i in range(1, 14):
                    if suit == 0:
                        strSuit = "Hearts"
                    elif suit == 1:
                        strSuit = "Spades"
                    elif suit == 2:
                        strSuit = "Diamonds"
                    else:
                        strSuit = "Clubs"
                    #NOTE: For Python you must either import the class you're trying to create an object of
                    #OR define the Card class in the same file.
                    addedCard = Card(i, strSuit)
                    self.deck.append(addedCard)
    def __str__(self):
        output = ""
        for i in range(0, len(self.deck)):
            output += str(self.deck[i]) + ", "
        return output
    
    def getLength(self):
        return len(self.deck)
    
    def getDeck(self):
        return self.deck
    
    def discard(self):
        #IMPORTANT!!! .remove() in Python expects the thing inside the () to be an item of the list
        #so if you said list.remove(0), it's looking for the first incidence of the value 0 in list
        #the one similar to .remove() in Java is .pop(int i) which takes an index or if you just say .pop()
        #then it automatically removes the last item in a list
        removed = self.deck.pop()
        return removed
    
    def add(self, card):
        self.deck.append(card)

    def shuffle(self):
        for x in range(5):
            for i in range(self.getLength()):
                #print("swaps two cards")
                j = randint(0, self.getLength()-1)
                temp = self.deck[i]
                self.deck[i] = self.deck[j]
                self.deck[j] = temp
