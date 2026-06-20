def addition(a, b):
    return a + b
def soustraction(a, b):
    return a - b
def multiplication(a, b):
    return a * b
def division(a, b):
    return a / b

print("==Calculatrice==")
print("1. Addition")
print("2. Soustraction")
print("3. Multiplication")
print("4. Division")
print("5. Quitter")

choix = int(input("Séléctione un numéro: "))

if choix == 5:
    print("à bientôt")
else:
    nombre = float(input("Choisissez un nombre:  "))
    nombres = float(input("Choisissez un autre nombre: "))

    if choix == 1:
        print(addition(nombre, nombres))
    elif choix == 2:
        print(soustraction(nombre, nombres))
    elif choix == 3:
        print(multiplication(nombre, nombres))
    elif choix == 4:
        print(division(nombre, nombres))
    else:
        print("Choix invalide")


