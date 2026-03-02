def es_palindromo(text):
    text = text.replace(" ", "").lower()

    i = 0
    j = len(text) - 1

    while i < j:
        i_char = text[i]
        j_char = text[j]

        if i_char != j_char:
            return False

        i += 1
        j -= 1

    return True


print("Abba", es_palindromo("Abba"))
print("Reconocer", es_palindromo("Reconocer"))
print("Amo la paloma", es_palindromo("Amo la paloma"))
print("Hola Mundo", es_palindromo("Hola Mundo"))
