def suma(*numbers):
    result = 0

    for number in numbers:
        result += number

    print(result)


suma(2, 6)
suma(1, 8, 10)
suma(1, 2, 7, 5, 12)
