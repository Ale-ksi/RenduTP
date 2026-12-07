import socket
import threading
from datetime import datetime

HOTE = "127.0.0.1"
PORT = 6000

conversation = []
connectes = []

## Envoye message au serveur
def envoyer(conn, texte):
    conn.sendall((texte + "\n").encode("utf-8"))

## Ajout du message à l'affichage de la cnv
def ajouter_conversation(texte):
    conversation.append(texte)
    print(texte)

def gerer_client(conn):
    with conn, conn.makefile("r", encoding="utf-8") as lignes:
        ##Pseudo
        envoyer(conn, "Choisissez un pseudo >")
        while True:
            ligne = lignes.readline()
            if not ligne:
                return
            pseudo = ligne.strip()
            if pseudo != "":
                break
            envoyer(conn, "Pseudo invalide.")
            envoyer(conn, "Choisissez un pseudo >")

        ## Conection
        connectes.append(pseudo)
        ajouter_conversation(f"(+) {pseudo} s'est connecté(e)")
        envoyer(conn, f"Bienvenue {pseudo} !")

        ##Messages
        try:
            envoyer(conn, "1 : écrire un message   2 : voir la conversation >")
            while True:
                ligne = lignes.readline()
                if not ligne:
                    break
                choix = ligne.strip()

                if choix == "1":
                    envoyer(conn, "Votre message >")
                    msg_ligne = lignes.readline()
                    if not msg_ligne:
                        break
                    msg = msg_ligne.rstrip(" >\r\n")
                    if msg.strip() == "":
                        envoyer(conn, "Message vide.")
                    else:
                        heure = datetime.now().strftime("%H:%M")
                        ajouter_conversation(f"[{heure}] {pseudo} : {msg}")
                        envoyer(conn, "Message envoyé.")

                elif choix == "2":
                    envoyer(conn, r"// Chat Room \\".upper())
                    if len(conversation) == 0:
                        envoyer(conn, "(vide)")
                    else:
                        for item in conversation:
                            envoyer(conn, item)
                    envoyer(conn, "------")
                
                elif choix == "3":
                    envoyer(conn, "> connectés <".upper())
                    for nom in connectes:
                        envoyer(conn, nom)
                    envoyer(conn, "------")

                else:
                    envoyer(conn, "Choix invalide.")

                envoyer(conn, "1 : écrire un message   2 : voir la conversation   3 : voir qui est là >")
        except ConnectionResetError:
            pass

        ## Deconnexion
        connectes.remove(pseudo)
        ajouter_conversation(f"(-) {pseudo} s'est déconnecté(e)")

##Creation serv
serveur = socket.create_server((HOTE, PORT))
print(f"Serveur en écoute sur {HOTE}:{PORT}")

numero = 0
while True:
    conn, adresse = serveur.accept()
    numero += 1
    fil = threading.Thread(target=gerer_client, args=(conn, numero, adresse), daemon=True)
    fil.start()
