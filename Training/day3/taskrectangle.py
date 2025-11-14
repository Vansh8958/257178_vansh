# CREATE CLASS NAMED AS RECTANGLE
#THERE IS ATTRIBUTES IN IT LENGTH AND WIDTH
#THERE IS METHOD NAMED AS AREA WHICH RETURN AREA OF RECTANGLE
#GET INPUT FROM USER FOR A AND B

class rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length*self.width

        #get input from user
a = float(input("enter th length of the rectangle: "))
b = float(input("enter the width of the rectangle: "))
#create object of rectangle class
rect = rectangle(a, b)
#display the area 
print("Area of the rectangle is: ", rect.area())