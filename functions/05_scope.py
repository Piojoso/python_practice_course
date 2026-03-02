saludo = "Hola Mundo"


def greetings():
    saludo = "Hello World"
    print(saludo)


def salve():
    saludo = "Ciao Mondo"
    print(saludo)


def go_aisatsu():
    global saludo
    saludo = "Kon'nichiwa sekai"
    print(saludo)


print(saludo)
greetings()
salve()
go_aisatsu()
print(saludo)
