#	Implement a Python program that reads a list index and handles ValueError and IndexError separately


# Create a list
numbers = [10, 20, 30, 40, 50]

try:
    # Read index from user
    index = int(input("Enter list index: "))

    # Access the list element
    print("Element:", numbers[index])

except ValueError:
    print("Error: Please enter a valid integer.")

except IndexError:
    print("Error: List index is out of range.")
