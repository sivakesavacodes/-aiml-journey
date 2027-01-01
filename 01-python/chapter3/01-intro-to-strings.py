

name = "siva" # OR 'siva' OR '''siva'''

# n is the length of the given string no of charcter where starts from 1 
# x = "siva" 
# the length is 4   
# indexing starts from 0 to (n-1) if we from left to right
# indexing starts from '-n' to '-1' if we take negative slicing



slicing = name[0:3] 

# it will take 0,1 and 2 but not 3rd index val ='siv'

print(slicing)

charcter1 = name[1]
print(charcter1)  # out put is 'i' 

print(name[0:3])    # siv
print(name[1:3])     # iv
print(name[-3:-1])    #  iv

# here [0:3] = [0:] = [:3]  
    


# SLICING WITH THE SKIP VALUES 

c = "amazing"   # length = 7, index 0 to 6



