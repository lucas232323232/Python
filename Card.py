class Card():
    def __init__(self, value, suit):
        self.value = value
        self.suit = suit

    def getCardValue(self):
        return self.value
    
    def getWarValue(self):
        if (self.value == 1):
            #ace
            return 14 #(higher than king = 13)
        else:
            return self.value
    
    def getSuit(self):
        return self.suit
    
    def setValue(self, newValue):
        self.value = newValue

    def setSuit(self, newSuit):
        self.suit = newSuit
    
    def __str__(self):
        if self.getCardValue() == 1:
            strValue = "Ace"
        elif self.getCardValue() == 11:
            strValue = "Jack"
        elif self.getCardValue() == 12:
            strValue = "Queen"
        elif self.getCardValue() == 13:
            strValue = "King"
        else:
            strValue = "" + str(self.getCardValue())
        return strValue + " of " + self.getSuit()