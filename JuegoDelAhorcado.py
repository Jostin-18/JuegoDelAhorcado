import random
print("=================================")
print("      JUEGO DEL AHORCADO")
print("=================================")

def obtener_palabra():
    palabras = ["sol", "quito", "programacion", "computadora", "raptor"]
    return random.choice(palabras)

palabra = obtener_palabra()

oculta = ["_"] * len(palabra)

errores = 0

while errores < 6 and "_" in oculta:

    print(" ".join(oculta))

    letra = input("Introduce una letra: ").lower()

    if letra in palabra:

        for i in range(len(palabra)):

            if palabra[i] == letra:

                oculta[i] = letra

    else:

        errores += 1

        print(" Letra incorrecta")

if "_" not in oculta:

    print("\n ¡Ganaste!")

    print("La palabra era:", palabra)

else:

    print("\n Perdiste")

    print("La palabra era:", palabra)
