"""Exercice 5 · Médiane

Demandez trois nombres à l'utilisateur et affichez leur médiane."""

a = int(input("Premier nombre : "))
b = int(input("Deuxième nombre : "))
c = int(input("Droisième nombre : "))

if (a <= b <= c) or (c <= b <= a):
    print("La médiane est :", b)
elif (b <= a <= c) or (c <= a <= b):
    print("La médiane est :", a)
else:
    print("La médiane est :", c)
