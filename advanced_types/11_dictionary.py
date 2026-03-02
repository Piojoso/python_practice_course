point = {"x": 10, "y": 25}

print(point)
print(point["x"])  # Get a specific value

point["z"] = 50  # Add a new Key
print(point)

if "lala" in point:
    print(point["lala"])  # It won't exist

print(point.get("lala"))  # It returns none
print(point.get("lala", 69))  # This define a default value if "lala" is not found

del point["x"]
print(point)

point["x"] = 25

for value in point:
    print(value, point[value])

for value in point.items():
    print(value)

for key, value in point.items():
    print(key, value)

pets = [
    {"id": 1, "name": "Neron"},
    {"id": 2, "name": "Lucia"},
    {"id": 3, "name": "Ciro"},
]

for pet in pets:
    print(pet["name"])
