#Implement a Python program that merges two dictionaries with update() without changing the original


# Create two dictionaries
dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}

# Create a copy of the first dictionary
merged_dict = dict1.copy()

# Merge the second dictionary using update()
merged_dict.update(dict2)

# Display the dictionaries
print("First Dictionary:", dict1)
print("Second Dictionary:", dict2)
print("Merged Dictionary:", merged_dict)
