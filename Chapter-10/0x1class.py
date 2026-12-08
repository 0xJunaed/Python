class Worker:  # A simple class. Class name is written in PascalCase.
    # Methods & Variables  
    name = "Junaed"         # Class Attributes
    language = "C & Python"  # Class Attributes
    salary = 200000         # Class Attributes

junaed = Worker()  # A simple object
# Here, junaed is an object

print(junaed.name, junaed.language, junaed.salary)

'''
When we define a class, we create a template or blueprint that describes how an object should
look and what information it can store. However, defining a class does not allocate memory for an individual object.
When we create an object from that class (called instantiation), memory is allocated to 
store that object's data.
'''

Rayven = Worker()
Rayven.name = "Rayven"  # Instance attribute
print(Rayven.name, Rayven.language, Rayven.salary)

'''
We identify the following in our problem: 
• Noun → Class → Employee 
• Adjective → Attributes → name, age, salary 
• Verbs → Methods → getSalary(), increment() 
'''


# Class attributes are defined inside the class and are shared by all objects by default.
# Here, 'language' and 'salary' are class attributes.

# Instance attributes belong to a specific object and can have different values for each object.
# Here, 'name' is an instance attribute because Junaed and Rayven have their own names.

# In short:
# Class attribute = Common information shared by objects by default.
# Instance attribute = Specific information for an individual object.