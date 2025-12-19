def luhn(numero):
    total = 0
    numero = numero.replace(" ", "")  # enlever les espaces
    numero_inverse = numero[::-1]

    for i, chiffre in enumerate(numero_inverse):
        n = int(chiffre)

        if i % 2 == 1:  # doubler un chiffre sur deux
            n *= 2
            if n > 9:
                n -= 9

        total += n

    return total % 10 == 0


# ===== Programme principal =====
numero_carte = input("Entrez le numéro de carte : ")

if numero_carte.isdigit() and luhn(numero_carte):
    print("✅ Numéro VALIDE")
else:
    print("❌ Numéro INVALIDE")
