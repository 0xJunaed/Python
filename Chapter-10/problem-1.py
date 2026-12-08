'''
Create a class “Programmer” for storing information of few programmers 
working at Microsoft. 
'''

import random
class programmer:
    company = "Company Name : Microsoft"
    language = "Language : Python & C"
    salary = "Salary : Per Month 120000"

    def __init__(self, name, code,):
        self.name = name
        self.code = code
        print(f"Worker Name : {self.name} & Worker Code : {self.code}") 
        # Whenever we initialize the class into an object, 
        # it will automatically run this __init__ function.


# code = random.randint(1126, 66306)

Junaed = programmer("Junaed", random.randint(1126, 66306) )
print(Junaed.company, Junaed.language, Junaed.salary)

print("")
        
Shorif = programmer("Shorif", random.randint(1126, 66306))
print(Shorif.company, Shorif.language, Shorif.salary)