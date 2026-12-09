#Implement a Python program that sorts a list of student dictionaries by marks (ascending and descending)


# Create a list of student dictionaries
students = [
    {"name": "Ilyaz", "marks": 85},
    {"name": "Rahul", "marks": 95},
    {"name": "Arun", "marks": 75},
    {"name": "Kiran", "marks": 90}
]

# Sort in ascending order
ascending = sorted(students, key=lambda x: x["marks"])

print("Ascending Order:")
for student in ascending:
    print(student)

# Sort in descending order
descending = sorted(students, key=lambda x: x["marks"], reverse=True)

print("\nDescending Order:")
for student in descending:
    print(student)
