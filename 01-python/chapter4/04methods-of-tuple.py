
# Creating a tuple
numbers = (10, 20, 30, 20, 40, 20, 50)

print("Original Tuple:", numbers)

# 1. count() - Counts occurrences of an element
print("Count of 20:", numbers.count(20))

# 2. index() - Finds the first index of an element
print("Index of 30:", numbers.index(30))

# Finding the first occurrence of 20
print("First index of 20:", numbers.index(20))

# Finding index within a specific range
print("Index of 20 from position 2:", numbers.index(20, 2))





# --------------------------------SOME ADDITIONAL --------------------------------




# Creating a tuple
t = (10, 20, 30, 20, 40, 50)

print("Original Tuple:", t)

# 1. count() - Counts occurrences
print("Count:", t.count(20))

# 2. index() - Finds element position
print("Index:", t.index(30))

# 3. len() - Returns length
print("Length:", len(t))

# 4. max() - Returns maximum value
print("Maximum:", max(t))

# 5. min() - Returns minimum value
print("Minimum:", min(t))

# 6. sum() - Returns sum
print("Sum:", sum(t))

# 7. sorted() - Sorts elements
print("Sorted:", sorted(t))

# 8. tuple() - Converts into tuple
print("Tuple:", tuple([1, 2, 3]))

# 9. any() - Checks if any element is True
print("Any:", any(t))

# 10. all() - Checks if all elements are True
print("All:", all(t))

# 11. reversed() - Reverses tuple
print("Reversed:", tuple(reversed(t)))

# 12. enumerate() - Returns index and value
print("Enumerate:")
for index, value in enumerate(t):
    print(index, value)

# 13. sorted() - Descending order
print("Descending:", sorted(t, reverse=True))

# 14. Membership (in)
print("20 in tuple:", 20 in t)

# 15. Membership (not in)
print("60 not in tuple:", 60 not in t)

# 16. Concatenation (+)
a = (1, 2, 3)
b = (4, 5, 6)
print("Concatenation:", a + b)

# 17. Repetition (*)
print("Repetition:", a * 2)

# 18. Slicing
print("Slicing:", t[1:4])

# 19. Reverse indexing
print("Last element:", t[-1])

# 20. Unpacking
x, y, z = (100, 200, 300)
print("Unpacking:", x, y, z)
