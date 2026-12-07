"""Exercice 7 · Lettres et chiffres

Demandez une chaîne et comptez ses lettres et ses chiffres."""

texte = input("Entrez une chaîne de caractères : ")

lettres = 0
chiffres = 0

for i in texte:
    if i.isalpha():
        lettres += 1
    elif i.isdigit():
        chiffres += 1

print("Lettres :", lettres)
print("Chiffres :", chiffres)
