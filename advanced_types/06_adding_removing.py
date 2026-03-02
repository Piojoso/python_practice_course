pets = ["Neron", "Lucia", "Ciro", "Lola", "Firu", "Chimuelo", "Gato"]

pets.insert(0, "Bebe")  # Add at a specific index
pets.append("Luna")  # Add at the end of the list

print(pets)

pets.remove("Bebe")  # Remove the first ocurrence of the given element
pets.pop()  # Remove the last one

pets.pop(4)  # Remove the element at index
del pets[3]  # Same functionability

print(pets)

pets.clear()  # Clear the list

print(pets)
