first_set = {1, 1, 2, 2, 3, 4}
print(first_set)

first_set.add(5)
first_set.remove(1)
print(first_set)

second_set = [1, 3, 4, 5, 8]
second_set = set(second_set)
print(second_set)

print(first_set | second_set)  # Union
print(first_set & second_set)  # Intersection
print(first_set - second_set)  # Difference
print(first_set ^ second_set)  # Symetric Difference

if 4 in second_set:
    print("4 is in second_set")
