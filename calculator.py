# Create calculator

def calculator():
    result = 0
    num1 = int(input("Entrer le premier nombre: "))
    num2 = int(input("Entrer le second nombre : "))
    print("Quelle opération vous souhaitez ?")
    operator = int(input("Votre choix ? (1 pour +, 2 pour -, 3 pour *, 4 pour / : "))
    if operator == 1:
        result= num1 + num2
        print("Le resultat de l'addition est: ", result)
    elif operator == 2:
        result= num1 - num2
        print("Le resultat de la soustraction est: ", result)
    elif operator == 3:
        result= num1 * num2
        print("Le resultat de la multiplication est: ", result)
    elif operator == 4:
        if num2 != 0:
            result= num2 / num1
            print("Le resultat de la division est: ", result)
        else:
            print("Erreur syntax!")
    else:
        print("Opérateur inconnue!")




print("Début du programme:")
calculator()
print("Fin du programme")

