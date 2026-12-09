#Implement a Python program that divides two numbers with try-except-else-finally and always prints Program finished


try:
    # Read two numbers
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    # Divide two numbers
    result = a / b

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except ValueError:
    print("Error: Please enter valid numbers.")

else:
    print("Division Result:", result)

finally:
    print("Program finished.") 
