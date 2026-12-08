''''
        Multiple Inheritance occurs when the child class inherits from more than one parent 
           classes.
'''


class Employee: # Parent class 1
    company = "Mega IT" # Property 
    name = "Junaed"
    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")


class Coder: # Parent class 2
    language = "Python"
    def printlanguage(self):
        print(f"Out of all the language here is your language : {self.language}")

class Programmer(Employee,Coder): # Child class 1 // Because we inherited more than one parent class
    # All properties from both classes will exist in the child class; we can print 
    # all of these properties directly from the child class if we want.
    company = "Mega Infotech-IT" 
    # The language will come from the 'Coder' class, so we don't need to define it here    
    def showlanguage(self): 
        print(f"The name is {self.company} and he is good with {self.language} language")


a = Employee()
b = Programmer()

b.show()
print("")
b.printlanguage()
print("")
b.showlanguage()