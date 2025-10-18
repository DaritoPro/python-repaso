import random

numero = random.randint(1, 100000)

print("Intenta adivinar el número correcto")

while True:
    numero_usuario = int(input("Elige un número del 1 al 100000 >"))
    if numero_usuario == numero:
        print("¡Ganaste!")
        break
    elif numero_usuario < 1:
        print("El número no puede ser 0 ni ser negativo")
    elif numero_usuario > 100000:
        print("El número no puede ser mayor a 100000")
    elif numero_usuario > numero:
        print("El número es menor")
    elif numero_usuario < numero:
        print("El número es mayor")
    else:
        print("No puedes poner caracteres especiales")