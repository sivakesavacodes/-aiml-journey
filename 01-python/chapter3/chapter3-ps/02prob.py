letter = '''      Dear <|name|>,
        You are selected !
         <|date|>
           '''

print(letter)


print(letter.replace("<|name|>","siva"))
print(letter.replace("<|date|>", "17 march 2027"))
# in the above line it prints two of them with 
# one cahges the name and the other changes the date but not the both at sane time

print(letter.replace("<|name|>","siva").replace("<|date|>", "17 march 2027"))

# now here it replaces the both at the same time 
