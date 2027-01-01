name = "siva"

print(len(name))
# print(len()) function is used to print the lenght of the given string

#-------------------------------------------------------------------------------
# this is the lower function converts in to the lower case 
s = "HELLO"
print(s.lower())      # hello


#--------------------------------------------------------------------------------
# uppper function converts in to the upper case 
s = "hello"
print(s.upper())             # HELLO


#---------------------------------------------------------------------------------
#  strip() fun 
# it removes the white space from the both sides
# here lstrip() fun removes the left space 
# and rstrip() fun removes the right side space
s = "  hello  "
print(s.strip())    # hello

#------------------------------------------------------------------------------------
# replace  fun
s = "I like Java"
print(s.replace("Java", "Python"))   # I like Python


#--------------------------------------------------------------------------------------
# start with and end with function 
# there work is to check true or false about the statement 
s = "Python"
print(s.startswith("Py"))  # True
print(s.endswith("on"))    # True
print(s.startswith("2"))   # False



#-------------------------------------------------------------------------------------------
# title function
# converts only the first one into capital one
s = "hello world"
print(s.title())         # Hello World


#----------------------------------------------------------------------------
# capitalize fun 
# only the first letter into capital of the complete string 
s = "hello world"
print(s.capitalize())

# isalpha()   ---------   checks wheter all are alphabets are not and states true or false
# is digit()  ---------   checks wheter all are numbers are not and states true or false 
# isalnum () ------- combo of the upper both and states t or f




#------------------------------------------------------------------------------
# count() fun 
s = "banana"
print(s.count("a"))   # 3

