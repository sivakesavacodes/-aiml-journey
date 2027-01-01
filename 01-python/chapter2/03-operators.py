
# ARTIMETIC OPERATORS

a = 30
b = 45
c = a+b
print(c)


# ASSINGMENT OPERATORS

a = 4-2 # assing 4-2 in the a
print(a)
b = 6
b += 5 # Increment the value of 'b' by 5 and then assing to the b
print(b)  # in the same way for the '-=' ,'*=' ,'/='  

# COMPARISON OPERATORS

d = 5>=4  
#same for '<=' ,==, .....
print(d)   # The comparission operators return the result in the form of boolean


# LOGICAL  OPERATORAS 

  # Once Refer The Truth Tables of the 'or','and', 'not'
e = True or False 
print(e)  # here by using an "or" operator 
f = True and False
print(f)    # here we are using an "AND" operator 
print(not(True)) # out put = False

m = 5/2
print(m)

n =5%2
print(n)
x = 5//2
print(x)

#Order of operations¶
"""The arithmetic we learned in primary school has conventions about the order in which operations are evaluated.
 Some remember these by a mnemonic such as PEMDAS - Parentheses, Exponents, Multiplication/Division, Addition/Subtraction.


8 - 3 + 2
OUTPUT :
7
"""
# IDENTITY OPERATOR 

# is return True if both variables point to the same object in the memory 
# is not , return True if both variable do not point to the  same object 
h = 10
j = 10
print(h is j)    # True


# MEMBERSHIP OPERATOR 

# in : return True if value present in the sequence
# not in : return True if value is not present in the sequence

#   == → Checks whether two values are equal.
#  is → Checks whether two variables refer to the same object in memory.
