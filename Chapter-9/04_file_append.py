string = "Yes I add this line after your line-1. Nice to meet you bro!\n"

file = open("Chapter-9/append.txt", "a") # a stand for append which will add line at the end 
file.write(string)

file = open("append.txt", "r")
# now we are going to print both line (one already have  and right now we added another line = 2 line )
text = file.read()
print(text)
file.close()

