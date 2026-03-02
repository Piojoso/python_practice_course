"""Let's play :)"""

print('Holaaa! Vamos a hacer unas cuentas.\nPara salir puedes usar "salir".')

done_counter = 0
old_value = None

while True:
    # Messages
    if done_counter == 5:
        print('No olvides que puedes salir con "Salir".')

    if done_counter == 0:
        print(
            "Las opreraciones disponibles son: suma (+), resta (-), multi (*) o div (/)."
        )

    # First Value
    if not old_value:
        old_value = input("ingrese un número: ")

        if old_value.strip().lower() == "salir":
            break

        while True:
            try:
                old_value = int(old_value)

                break
            except ValueError:
                print("Valor invalido.")
                old_value = input("Ingrese un número valido: ")

    # Operator
    operator = input("Ingrese un operador: ").strip().lower()

    if operator.strip().lower() == "salir":
        break

    while operator not in ["suma", "+", "resta", "-", "multi", "*", "div", "/"]:
        operator = (
            input("Operador invalido, por favor ingrese uno nuevamente: ")
            .strip()
            .lower()
        )

    # Second Value
    second_value = input("Ingrese el siguiente número: ")

    if second_value.strip().lower() == "salir":
        break

    while True:
        try:
            second_value = int(second_value)

            if operator in ["div", "/"] and second_value == 0:
                print("No es posible dividir por 0")
            else:
                break
        except ValueError:
            print("Valor invalido.")
            second_value = input("Ingrese un número valido: ")

    # Operation
    result = 0

    if operator in ["suma", "+"]:
        result = old_value + second_value
    elif operator in ["resta", "-"]:
        result = old_value - second_value
    elif operator in ["multi", "*"]:
        result = old_value * second_value
    elif operator in ["div", "/"]:
        result = old_value / second_value

    # Showing results
    print(f"El resultado de la operación es: {result}")
    print("------------------")

    # Final iteration preparation
    old_value = result
    done_counter += 1
