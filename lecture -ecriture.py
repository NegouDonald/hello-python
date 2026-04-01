f = open("test.txt", "r") # Ouvrir un fichier
  
  # Lire tout
# contenu = f.read() 
# print(contenu)
# f.close()

# # Lire ligne par ligne
# f = open("test.txt", "r")
# for ligne in f:
#     print(ligne)

# f.close()

# Écrire dans un fichier

# f = open("test.txt", "w")
# f.write("Bonjour Python\n")
# f.write("Deuxième ligne")
# f.close()

# Ajouter dans un fichier
# f = open("test.txt", "a")
# f.write("\nNouvelle ligne")
# f.close()

# Bonne pratique (TRÈS IMPORTANT)

# with open("test.txt", "r") as f:
#     contenu = f.read()
    # print(contenu)

# nom = input("Nom : ")

# with open("users.txt", "a") as f:
#     f.write(nom + "\n")

# print("Nom enregistré !")

# Lire et traiter les données
with open("users.txt", "r") as f:
    for ligne in f:
        print(ligne.strip())

 
# Vérifier si un fichier existe (bonus)

import os

if os.path.exists("test.txt"):
    print("Le fichier existe")
