# Un programme qui généres des exos de maths
import random
#Niveau primaire
# Niveau facile
print("**************************************************************************************************************")
print("Début du programme:")
print("")

while True:
    print("Choisissez un niveau ?\n 1) Niveau Facile:\n 2) Niveau Intermédiaire:\n 3) Niveau Difficile:\n")
    choice_niveau = int(input("Votre choix: "))
    if choice_niveau == 1:
        NB_MAXf = 100
        NB_MINf = 0
        break
    elif choice_niveau == 2:
        NB_MAXf = 100000
        NB_MINf = 0
        break
    elif choice_niveau == 3:
        NB_MAXf = 10000000
        NB_MINf = 0
        break
    else:
        print("❌Erreur de saisie! niveau non valide")

def niveau_Facile():
    score = 0
    exit = 1
    while exit == 1:
        operator = ""
        while operator != 1 or operator != 4 or operator != 3 or operator != 2:
            print("Choisissez un operateur: \n1) pour l'addition (+)\n 2) pour la soustraction(-)\n 3) pour la multiplication(*)\n 4) pour la division entière")
            operator = int(input("votre choix : "))
            if operator == 1 or operator == 4 or operator == 3 or operator == 2:
                break
            else:
                print("❌Erreur de saisie! opérateur incorrect non valide")

        fisrt_NUM = random.randint(NB_MINf, NB_MAXf)
        second_NUM = random.randint(NB_MINf, NB_MAXf)
        if operator == 1:
            reponse = int(input(f"Donnez le résultat de la somme suivante: {fisrt_NUM} + {second_NUM} = "))
            if reponse == fisrt_NUM + second_NUM:
                score = score + 1
                print("✅Bravo! la somme est bien: ", fisrt_NUM + second_NUM)
                print("Votre score est: ", score)
            else:
                print("❌Réponse incorrecte")
                print("Votre score est: ", score)
        elif operator == 2:
            reponse = int(input(f"Donnez le résultat de la diffrence suivante: {fisrt_NUM} - {second_NUM} = "))
            if reponse == fisrt_NUM - second_NUM:
                score = score + 1
                print("✅Bravo! la différence est bien: ", fisrt_NUM - second_NUM)
                print("Votre score est: ", score)
            else:
                print("❌Réponse incorrecte")
                print("Votre score est: ", score)
        elif operator == 3:
            reponse = int(input(f"Donnez le résultat du produit suivante: {fisrt_NUM} x {second_NUM} = "))
            if reponse == fisrt_NUM * second_NUM:
                score = score + 1
                print("✅Bravo! le produit est bien: ", fisrt_NUM * second_NUM)
                print("Votre score est: ", score)
            else:
                print("❌Réponse incorrecte")
                print("Votre score est: ", score)

        elif operator == 4:
            reponse = int(input(f"Donnez le résultat du quotient (Donnez juste la partie entière) suivante: {fisrt_NUM} : {second_NUM} = "))
            if reponse == fisrt_NUM // second_NUM:
                score = score + 1
                print("✅Bravo! le quotient est bien: ", fisrt_NUM // second_NUM)
                print("Votre score est: ", score)
            else:
                print("❌Réponse incorrecte")
                print("Votre score est: ", score)
        else:
            print("Error de saisie! L'opération invalide")
        exit = int(input("Voulez-vous continuer: (1 pour oui , 2 pou quitter) Votre choix : "))
        if exit == 1:
            continue

        else:
            break
    print("Votre score final est: ", score)
    print("Au revoir !")

niveau_Facile()

#Niveau facile niveau intermédaire

#Niveau difficule