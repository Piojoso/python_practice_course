pets = ["Neron", "Lucia", "Ciro", "Lola", "Firu", "Chimuelo", "Gato"]

print(pets)  # Full list
print(pets[3])  # One item

pets[0] = "Bebe"  # Changing a specific item
print(pets)

print(pets[0:3])  # A portion of the items

print(pets[-1])  # Last one

print(pets[::2])  # Only even
print(pets[1::2])  # Only odd
# print(pets[from:until:jump])

# Little exercise:
# Get all multiples of 3 up to 100
numbers = list(range(100))

product = numbers[::3]
product[0] = 1

print(product)
