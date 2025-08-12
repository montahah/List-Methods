#List Methods:
fruits = ["banana", "orange"]

# Adding items
fruits.append("grape")
fruits.insert(1, "apple")
print(fruits)

# Other useful methods
fruits.reverse()
print(fruits)
fruits.sort()
print(fruits)

# Removing items
fruits.remove("banana")
fruits.pop()
print(fruits)
del fruits[0]
print(fruits)

#Result:
# ['banana', 'apple', 'orange', 'grape']
# ['grape', 'orange', 'apple', 'banana']
# ['apple', 'banana', 'grape', 'orange']
# ['apple', 'grape']
# ['grape']
