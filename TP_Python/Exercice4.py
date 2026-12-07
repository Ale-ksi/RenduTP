"""Exercice 4 · FizzBuzz

Affichez les entiers de 1 à 50. Pour les multiples de 3, affichez `Fizz` ; pour les multiples de 5, `Buzz` ; pour les multiples de 3 et de 5, `FizzBuzz`."""

for i in range(1, 50):
    if(i%3==0 and i%5==0):
        print("FizzBuzz")
    elif(i%3==0):
        print("Fizz")
    elif(i%5==0):
        print("Buzz")
    
