'''

Write a class “Calculator” capable of finding square, cube and square root of a 
number. 
'''

class calculator:
    
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"The Square Is : {self.n*self.n} ")

    def cube(self):
        print(f"The Cube Is : {self.n*self.n*self.n} ")

    def squareroot(self):
        print(f"The SquareRoot Is : {self.n**1/2} ")
# To calculate squaroot in python we have to use value**1/2
        


number  = calculator(5)

number.square()
number.cube()
number.squareroot()