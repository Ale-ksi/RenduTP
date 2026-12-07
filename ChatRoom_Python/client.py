import socket
import sys
 
HOTE = "127.0.0.1"
PORT = 6000

try:
    with socket.create_connection((HOTE, PORT)) as client:
        with client.makefile("r", encoding="utf-8") as lignes:
            while True:
                for ligne in lignes:
                    texte = ligne.rstrip()
                    if texte.endswith(" >"):
                        print(texte + " ", end="")
                        break
                    else:
                        print(texte)
                else:
                    break

                reponse = input()
                client.sendall((reponse + "\n").encode("utf-8"))

## Erreur de co
except (ConnectionResetError, BrokenPipeError):
    print("\nDéconnecté du serveur.")
except (KeyboardInterrupt, EOFError):
    print("\nFermeture du client.")