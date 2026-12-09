#Implement a Python program that builds squares of 1–10 and even numbers using list comprehension


# Generate squares of numbers from 1 to 10
squares = [x**2 for x in range(1, 11)]

# Generate even numbers from 1 to 10
even_numbers = [x for x in range(1, 11) if x % 2 == 0]

# Display the results
print("Squares of numbers:", squares)
print("Even numbers:", even_numbers)
