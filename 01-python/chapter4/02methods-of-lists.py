# PYTHON LIST METHODS

numbers = [10, 20, 30, 40, 50]


# HERE WE DO EVERY OPERATION ON THE number LIST ONLY 
# WE DO NOT CREATE THE NEW ONE IN LIKE THE STRING
# BECAUCE THE LISTS ARE MUTTABLE 


# 1. append() - Adds element at the end
numbers.append(60)
print("append:", numbers)

# 2. insert() - Adds element at a specific index
numbers.insert(1, 15)
print("insert:", numbers)

# 3. extend() - Adds multiple elements
numbers.extend([70, 80])
print("extend:", numbers)

# 4. remove() - Removes a specific element
numbers.remove(30)
print("remove:", numbers)

# 5. pop() - Removes element using index
numbers.pop(2)
print("pop:", numbers)

# 6. index() - Returns index of an element
print("index:", numbers.index(40))

# 7. count() - Counts occurrences
a = [10, 20, 10, 30, 10]
print("count:", a.count(10))

# 8. sort() - Sorts in ascending order
a.sort()
print("sort:", a)

# 9. reverse() - Reverses the list
a.reverse()
print("reverse:", a)

# 10. copy() - Creates a copy of the list
b = a.copy()
print("copy:", b)

# 11. clear() - Removes all elements
b.clear()
print("clear:", b)

# 12. len() - Returns number of elements
print("length:", len(numbers))

# 13. min() - Returns smallest element
print("minimum:", min(numbers))

# 14. max() - Returns largest element
print("maximum:", max(numbers))

# 15. sum() - Returns sum of elements
print("sum:", sum(numbers))

# 16. sorted() - Returns a sorted list
print("sorted:", sorted(numbers))

# 17. Accessing elements
print("first element:", numbers[0])
print("last element:", numbers[-1])

# 18. Slicing
print("slicing:", numbers[1:4])

# 19. Reverse using slicing
print("reverse slicing:", numbers[::-1])

# 20. Checking element
print("membership:", 20 in numbers)

# 21. Concatenation
x = [1, 2, 3]
y = [4, 5, 6]
print("concatenation:", x + y)

# 22. Repetition
print("repetition:", x * 2)
