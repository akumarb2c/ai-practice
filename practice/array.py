
menus = [["Pizza", "Burger", "Fries", "Salad"], ["Sushi", "Taco"], ["Pasta", "Salad", "Soup", "Steak"]]

print(menus[1][0])  # Output: Burger
print(len(menus))  # Output: 3
print(len(menus[0]))  # Output: 4
print(len(menus))  # Output: 3

person = {"name": "John Doe", 
    "city": "New York",
      "age": 30,
        "is_student": False}
print(person["name"])  # Output: John Doe
print(person["city"])  # Output: New York

Resort = {"Breakfast": ["Pancakes", "Waffles", "Omelette"],
            "Lunch": ["Burger", "Salad", "Sandwich"],
            "Dinner": ["Steak", "Pasta", "Seafood"]}
print(Resort["Breakfast"][2])  # Output: Omelette
print(Resort.get("Lunch"))

print(Resort.get("Lunch")[1])