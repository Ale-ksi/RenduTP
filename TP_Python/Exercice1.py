"""Exercice 1 · Fibonacci

Affichez la suite de Fibonacci jusqu'à 50 (exclu).
Chaque nombre est la somme des deux précédents : 0, 1, 1, 2, 3, 5, 8… """

suite = [0, 1]

while suite[-1] + suite[-2] < 50:
    suite.append(suite[-1] + suite[-2])

print(suite)
