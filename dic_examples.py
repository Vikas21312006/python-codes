student = {"name": "Alice", "age": 25, "grade": "A"}
# Adding a new key-value pair
student["city"] = "New York"
# Updating an existing value
student["age"] = 26
# Removing an item
#student.pop("grade")
# Iterating over a dictionary
for key, value in student.items():
    print(key, ":", value)