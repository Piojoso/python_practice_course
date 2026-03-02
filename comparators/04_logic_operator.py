# and, or, not

gas = True
turned_on = True

if gas and turned_on:
    print("both are true")


if gas or turned_on:
    print("at least one is true")

if not gas and turned_on:
    print(
        "We don't have gas, but, somehow the car is turn on. It doens't have so much sense, but who cares."
    )


# short circuit operator
