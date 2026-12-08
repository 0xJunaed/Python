
# There attributes are two type on is class attributes and other is instance attribute 

class Worker:
    # These are class attributes because they belong directly to the class definition
    language = "C & Python" 
    salary = 200000 

# Creating an instance of the Worker class
junaed = Worker()
# 'name' is an object/instance attribute because it is defined specifically for this instance (Worker)
junaed.name = "Junaed" 
print(junaed.name, ":", junaed.language, junaed.salary)

# Creating another instance of the Worker class
rayven = Worker()
# 'name' is an instance attribute unique to the 'rayven' object
rayven.name = "Rayven" 
print(rayven.name, ":", rayven.salary, rayven.language)

# Summary: 'name' is an instance attribute, while 'salary' and 'language' 
# are class attributes because they belong directly to the class itself.


