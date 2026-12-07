"""Pairs et impairs

Comptez les nombres pairs et impairs de `nombres = (1, 2, 3, 4, 5, 6, 7, 8, 9)`."""

nombres = (1, 2, 3, 4, 5, 6, 7, 8, 9)

pairs = 0
impairs = 0

for n in nombres:
    if n % 2 == 0:
        pairs += 1
    else:
        impairs += 1

print("Nombre de chiffres pairs: ", pairs)
print("Nombre de chiffres impaires: " , impairs)
