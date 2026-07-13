class point():
    def __init__(self, x, y):
        #in Python, you do not create instance variables like Java.
        #instead, you write "self." to specify that you are creating instance variables that apply to itself
        #what comes after the "self." is the name of the instance variables, it doesn't have to match the names of the parameters
        self.x_coord = x
        self.y_coord = y
    
    def getX(self):
        return self.x_coord
    
    def getY(self):
        return self.y_coord
    
    def setX(self, newX):
        self.x_coord = newX
    
    def setY(self, newY):
        self.y_coord = newY

    def scale(self, factor):
        self.x_coord *= factor
        self.y_coord *= factor

    def toString(self):
        return f"({self.x_coord}, {self.y_coord})"
    

p1 = point(5.0, 3.0)
print(p1.toString())