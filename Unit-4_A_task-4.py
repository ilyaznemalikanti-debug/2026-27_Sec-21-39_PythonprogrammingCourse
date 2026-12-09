#Implement a Python program that stores students in a nested dictionary and prints name and marks


# Create a nested dictionary
students = {
    1: {"name": "Ilyaz", "marks": 90},
    2: {"name": "Rahul", "marks": 85},
    3: {"name": "Arun", "marks": 95}
}

# Display student name and marks
print("Student Details:")

for roll_no, details in students.items():
    print("Name:", details["name"])
    print("Marks:", details["marks"])
    print()
