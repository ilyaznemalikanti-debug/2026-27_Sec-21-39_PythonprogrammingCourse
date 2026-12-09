#Implement a Python program that catches ZeroDivisionError when dividing 10 by 0


# Program to handle ZeroDivisionError

try:
    a = 10
    b = 0

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide a number by zero.")
