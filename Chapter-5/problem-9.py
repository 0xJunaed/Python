'''
Q : Can you change the values inside a
     list which is contained in set S ? 
A : NOPE ! not possible . First reseaon 
    Sets indexing kore hissab kore hoiy na
    So that's why we cannot change  the value
    inside a list which is contained in set 

    " YOU CANNOT EVEN HAVE A LIST AS AN ELEMENT IN A SET
    BECAUSE SETS IN PYHTON REQUIRE ALL THEIR ELEMENTS
    TO BE IMMUTABLE AND HASHABLE. LIST ARE MUTABLE AND NOT
    HASHABLE, LIST THEY CANNOT BE ADDEDTO A SET.."
'''
s = {8, 7, 12, "Harry", [1,2]} 
# Even if we try we will get error
s[4][0] = 9 # error
print(s)