"""Exercice 2 · Divisibles

Affichez, séparés par des virgules, les nombres entre 1500 et 2700 (inclus) divisibles par 7 et multiples de 5."""

resultat = ""

for i in range(1500, 2701):
    if(i%7==0 and i%5==0 ):
        resultat = resultat + str(i) + ", "

print(resultat)
