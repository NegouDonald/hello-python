def saisir_age():
    while True: 
        try:
            age = int(input("Entrer Votre age : "))
            return age
        except ValueError :
            print("Erreur: Entrer Age : ")

