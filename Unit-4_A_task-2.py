#Implement a Python program that uses keys, values, items, get, update and pop on a sample dictionary


# Create a sample dictionary
student = {
    "name": "Ilyaz",
    "age": 18,
    "course": "B.Tech CSE"
}

# Display all keys
print("Keys:", student.keys())

# Display all values
print("Values:", student.values())

# Display all key-value pairs
print("Items:", student.items())

# Get a value using get()
print("Student Name:", student.get("name"))

# Update dictionary
student.update({"age": 19})
print("After Update:", student)

# Remove an item using pop()
student.pop("course")
print("After Pop:", student)
