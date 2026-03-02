users = [["Neron", 3], ["Lucia", 1], ["Ciro", 2]]

names = []
for user in users:
    names.append(user[0])

print(names)

# Transformation
comprehension = [user[0] for user in users]
print(comprehension)

# Filter
comprehension = [user for user in users if user[1] > 2]
print(comprehension)

# Both
comprehension = [user[0] for user in users if user[1] > 2]
print(comprehension)

# ---------
# Map and filter
# ---------
names = list(map(lambda u: u[0], users))
print(names)

less_users = list(filter(lambda u: u[1] > 2, users))
print(less_users)
