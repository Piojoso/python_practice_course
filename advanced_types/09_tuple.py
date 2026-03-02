numbers = (1, 2, 3) + (4, 5, 6)
print(numbers)

point = tuple([1, 2])
print(point)

less_numbers = numbers[2:4]
print(less_numbers)

first, second, *left, last = numbers
print(first, second, left, last)  # Notice that "left" is a list, not a tuple

for n in numbers:
    print(n)
