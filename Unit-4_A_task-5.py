#Implement a Python program that prints keys, values and items of a subject-marks dictionary using loops


# Create a subject-marks dictionary
subjects = {
    "Python": 90,
    "Java": 85,
    "HTML": 95,
    "CSS": 88
}

# Print keys using loop
print("Subject Names:")
for key in subjects.keys():
    print(key)

# Print values using loop
print("\nSubject Marks:")
for value in subjects.values():
    print(value)

# Print items using loop
print("\nSubject and Marks:")
for key, value in subjects.items():
    print(key, ":", value)
