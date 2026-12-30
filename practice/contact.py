

contact = {"number": 4,
           "student":
             [ 
                 {"name": "John", "age": 20, "city": "New York"},
                  {"name": "Jane", "age": 22, "city": "Los Angeles"},
                  {"name": "Mike", "age": 21, "city": "Chicago"},
                  {"name": "Sarah", "age": 23, "city": "Houston"}
            ]
            }
print("Student name")  # Output: Mike
for student in contact["student"]:
    print(student["name"])  # Output: John, Jane, Mike, Sarah