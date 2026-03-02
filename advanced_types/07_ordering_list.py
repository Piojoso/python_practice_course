numbers = [1, 5, 19, 28, 37, 57, 92, 54, 32, 16, 74, 82, 35]

# numbers.sort() # modify the list ordering
# print(numbers)

# numbers.sort(reverse=True)  # reverse but still modifies the list
print(numbers)

ordered = sorted(numbers)  # create a new list ordered
reverse_ordererd = sorted(numbers, reverse=True)
print(ordered, reverse_ordererd)

users = [[3, "Neron"], [1, "Lucia"], [2, "Ciro"]]
users.sort()
reversed_users = sorted(users, reverse=True)
print(users, reversed_users)  # We get the list of list ordered.


users_2 = [["Neron", 3], ["Lucia", 1], ["Ciro", 2]]

users_2.sort(key=lambda el: el[1])
print(users_2)
