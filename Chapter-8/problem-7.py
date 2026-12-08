'''
        Write a python function to remove a given word from a list ad strip it at the same time.
'''

def remove(li, word):
    new = []

    for item in li:
        if not(item == word) :
            new.append(item.strip(word))
    return new
    
li = ["Hellow", "Hollow", "Vampire", "How", "Who", "Junaed"]

print(remove(li, "ow"))