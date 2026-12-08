class Worker:
    # ---------- CLASS ATTRIBUTES ----------
    # Written in the class body. Shared by all objects, used as defaults.
    language = "C & python"
    salary = 200000

    # self = the object that called the method (junaed)
    # name = the extra value we pass ourselves ("Junaed")
    def getinfo(self, name):
        # Creates (or updates) an INSTANCE attribute on this object
        self.name = name
        # self.language -> looks in the object first, then the class
        # self.salary   -> not on the object, so it falls back to the class (200000)
        print(f"The language is {self.language}. The salary is {self.salary}. The name: {self.name}")

    # The first parameter can have any name (greet, self, x...),
    # "self" is just the convention. We don't use it here, but a first
    # parameter must exist because Python passes the object automatically.
    # (Without any parameter -> TypeError: takes 0 positional arguments but 1 was given)
    # Alternative: use @staticmethod and then no parameter is needed.
    def greet(self):
        print("Hello! Sir")


# junaed is an OBJECT (instance) of the Worker class
junaed = Worker()

junaed.name = "Junaed"         # instance attribute (created from outside the class)
junaed.language = "JavaScript" # instance attribute, hides the class attribute "C & python"
                               # (Worker.language is still "C & python")

junaed.getinfo("Junaed")
# Python converts this into: Worker.getinfo(junaed, "Junaed")
#   self = junaed, name = "Junaed"
# Output: The language is JavaScript. The salary is 200000. The name: Junaed

# junaed.getinfo()
# ERROR: TypeError: getinfo() missing 1 required positional argument: 'name'
# Why? junaed.getinfo() becomes Worker.getinfo(junaed). junaed fills "self",
# but "name" gets nothing. (The "1 was given" error only happens when the
# method has NO parameter to receive the object.)

# Calling through the class: we must pass the object ourselves.
# Both lines below give the SAME output:
junaed.getinfo("Junaed")           # Python passes junaed automatically
Worker.getinfo(junaed, "Junaed")   # we pass junaed manually as self

# Worker.getinfo("junaed")
# ERROR: "junaed" (a string) becomes self, and name is missing ->
# TypeError: missing 1 required positional argument: 'name'