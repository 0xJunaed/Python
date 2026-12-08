'''
A class method is a method which is bound to the class and not the object of the class. 
@classmethod decorator is used to create a class method.
'''


class Employee:
    a = 1
    def show(self):
        print(f"The insatnce attribute is : {self.a}")
 

e = Employee()
e.a = 45 #Instance attribute
e.show() # what will be print ?

'''
but we want to print class attribute : how can we do ? so for this we use classmethod to print class
attribute . by using @classmethod even if any mistake we give any insatnce attribute there will be no 
effect, because of using @classmethod we will see only class attribute example 
'''


class Employee:
    a = 1
    @classmethod
    def show(cls): # there will be no effect even we use 'self' or any other name
        # just for right understaning purpose we used 'cls'
        print(f"The class attribute is : {cls.a}")
 

e = Employee()
e.a = 45 # trying to change the attribute value but it will not work at all 
e.show() # what will be print ?