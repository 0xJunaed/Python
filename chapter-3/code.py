
string =  "junaed"

print(string)
print(len(string))

print(string.endswith("ed"))
print(string.endswith("ad"))

print(string.count("J")) #unexitable
print(string.count("a"))
print(string.count("b"))# ""

print(string.replace("u","o"))
print(string) # but it's not going to replace the main data inside the veriable 
# simply thinks it's working like return, it will return the modification
# data we wanted !

# print(string.capitalize("j", "J"))
print(string.capitalize())
print(string)

print(string.find("a"))
print(string.find("b"))


word = "amazing"
word[1: 6: 2] # "mzn"

"""
🚶 Step-by-Step Execution
1. Start at index 1: This gives you 'm'.
2. Step forward 2 slots (1 + 2 = 3): Index 3 gives you 'z'.
3. Step forward 2 slots (3 + 2 = 5): Index 5 gives you 'n'.
4. Stop before index 6: The slice ends, giving you the final result: "mzn".

"""