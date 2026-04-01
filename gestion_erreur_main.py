# COURS 10 — GESTION DES ERREURS (try / except)
# ici on affiche une erreur car on s'attend a  un nombre
# age = int(input("Quel est votre Nom : "))

# Solution : try / except
# Fonctionnement

# try → code à tester

# except → exécuté si erreur

# try :
#     age = int(input("Quel est votre Nom : "))

# except :
#     print(" Erreur :  Veuillez entrer un nombre ")


# Gérer des erreurs spécifiques (niveau pro)

# try :
#     age = int(input("Quel est votre Nom : "))
# except ValueError :
#     print(" Entree invalide")

# Plusieurs erreurs
# try :
#     a = int(input("a : "))
#     b = int(input("b  : "))
#     print (a / b )
# except ValueError:
#     print(" entrer un nombre : ")

# except ZeroDivisionError :
#     print(" division par zero interdite ")


#  else (si tout va bien)
# try :
#     x = int(input("x : "))
# except ValueError:
#     print("Erreur")
# else:
#     print("Bravo, tu as entre : ",x)

    # finally (toujours exécuté)

# try :
#     x = int(input("x : "))
# except ValueError:
#     print("Erreur")
# else:
#     print("Bravo, tu as entre : ",x)
# finally :
#     print("Fin du programme ")

# Exercice  (niveau développeur)

import gestion_erreur as ge

print(ge.saisir_age())


