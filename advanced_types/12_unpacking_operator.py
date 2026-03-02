my_list = [1, 2, 3, 4]
print(*my_list)

my_tuple = (1, 2, 3, 4)
print(*my_tuple)

my_list_2 = [5, 6]

combinated = [*my_list, *my_list_2]
print(combinated)

# -----------
# Unpacking Operator
# -----------
point_x = {"x": 19}
point_y = {"y": 15}

combinated = {**point_x, **point_y}
print(combinated)
