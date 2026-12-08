class Worker:
    # ---------- CLASS ATTRIBUTES ----------
    # Written directly in the class body (outside any method).
    # Created ONCE when Python reads the class.
    # They belong to the class and are shared by all objects.
    # They act as default values if an object has no attribute of the same name.
    language = "C & python"   # class attribute
    salary = 20000            # class attribute


    # __init__ is a dunder method. Python calls it automatically
    # right after a new object is created.
    # self     -> the new object being created (junaed)
    # name     -> "Junaed"
    # salary   -> 13000   
    # language -> "C++"

    def __init__(self, name, salary, language):
        # ---------- INSTANCE ATTRIBUTES ----------
        # Written as self.something = ... inside a method.
        # Created EVERY TIME a new object is made.
        # Stored on that one object only (check with junaed.__dict__).
        self.name = name          # instance attribute
        self.salary = salary      # instance attribute (hides class salary)
        self.language = language  # instance attribute (hides class language)

        print("__init__ was called automatically when the object was created")

    @staticmethod
    def greet():
        # Uses neither self nor the class, so it is a static method.
        print("Hello! Sir")



# Python creates the object, passes it as `self` automatically,
# then assigns it to the name `junaed`.
# Same as: __init__(self=<new object>, name="Junaed", salary=13000, language="C++")
junaed = Worker("Junaed", 13000, "C++")

# ---------- ATTRIBUTE LOOKUP ORDER ----------
# When you write junaed.salary, Python looks:
#   1. in the object (instance attributes)  -> found 13000, stop
#   2. if not found, in the class (class attributes)
# So the instance attribute wins and hides the class attribute.

print(junaed.name, junaed.language, junaed.salary)  # Junaed C++ 13000
print(Worker.language, Worker.salary)               # C & python 20000 (class attrs unchanged)




# ---------- HOW TO PROVE WHICH IS WHICH ----------
print(junaed.__dict__)         # {'name': 'Junaed', 'salary': 13000, 'language': 'C++'}  <- instance attrs
print(Worker.__dict__['salary'])  # 20000  <- class attr

# print(Worker.__dict__) # run this by commenting all command will get a better idea ! 


# ---------- WHEN THE CLASS ATTRIBUTE IS ACTUALLY USED ----------
# If __init__ does NOT set self.salary, then junaed.salary has no
# instance attribute, so Python falls back to the class one (20000).


class Workers:
    language = "C & python"   
    salary = 20000          
    def __init__(self, name, language):
        self.name = name              
        self.language = language 
        print("__init__ was called automatically when the object was created")


rayven = Workers("rayven", "JS & GO") # you can see there i haven't pass any salary 
print(rayven.name, rayven.salary, rayven.language) # but calling there, so which will print there ?
# it will fatch the salra from class attribute !

junaed.greet()

# ---------- ERROR CASE ----------
# shorif = Worker()
# TypeError: __init__() missing 3 required positional arguments:
# 'name', 'salary', 'language'
# Because __init__ needs 3 values, you must pass them when creating an object.