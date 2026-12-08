letter = '''  
Dear <|Name|>, 
You are selected! 
<|Date|> '''

#Important thing to know that when we are making changes 
# on word '<|Name|>', '<|Date|>'ther will be no effect
# one the main string bcz all the change are happening on the
#  copy string (bcz what we are printing on the display 
# all was copy from the main string )

#                       programe 1
'''
letter2 = letter.replace("<|Name|>", 
                         "Junaed").replace("<|Date|>", "31/12/2024")

print(f"{letter2}")
'''
#                       programe 2

print(letter.replace("<|Name|>", "Junaed").replace("<|Date|>", "31/12/2024 "))