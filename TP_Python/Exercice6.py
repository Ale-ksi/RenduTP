"""Exercice 6 · Températures

Convertissez une température saisie en Celsius vers Fahrenheit, ou l'inverse. La dernière lettre indique l'unité."""

saisie = input("Température à convertir: ")

valeur = float(saisie[:-1])

if saisie[-1] == "F" or saisie[-1] == "f":
    celsius = round((valeur - 32) * 5 / 9)
    print("La température en Celsius est de ", celsius, " degrés.")
elif saisie[-1] == "C" or saisie[-1] == "c":
    fahrenheit = round((valeur * 9 / 5) + 32)
    print("La température en Fahrenheit est de ", fahrenheit ," degrés.")
