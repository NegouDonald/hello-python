# print("je suis le monstre en python") 

# nom = "Negou donald"
# age2 = 23   
# print(type(nom))
# print(type(age2))
# age3 = age2+5
# print(age3)
# print(f" je m'appelle {nom} et j'ai {age2}")

# l'utilisateur entre un mot

# nom =input("entrer votre nom ")
# print(" votre nom est : ",nom)
# age = int(input("entrer votre age"))
# print("votre age est : ", age)

# taille = float( input("entrer votre taille :"))
# print(f" votre nom est {nom} vous avez une taille de {taille} a l'age de {age}")

# les conditions

# age = int(input(" Entre votre age :  "))
# if age >= 18 :
#     print(" Vous etes Majeur")
# else :
#     print(" vous est mineur")


# age = int(input(" Entre votre age :  "))
# if age == 18 :
#     print(f" Vous avez {age}")
# else :
#     print(f" vous n'avez pas {age}")


# age = int(input(" Entre votre age :  "))
# if age <= 7  :
#     print(f" vous etes bebe vous n'avez que {age}")
# elif age >= 8 and age < 18 :
#     print(f" vous etes mineur vous avez {age}")
# elif age >= 18: # else sans mettre la condition
#     print("vous etes grand")

# mot_de_pass = input(" entrer votre mot de passe")s
# if mot_de_pass != "python31234":
#     print(" mot de passe incorrecte")
# else :
#     print("connexion ressite")


# boucle for 

# for i in range(5):
#     print(i)
# print("Termine")

# for i in range(1,6 ):
#     print(i)

# nom = ['negou','Donald','Tamegue']
# for i in nom:
#     print(i)


    # boucle while

# i= 0 
# while i < 4:
#     print (i)
#     i+=1


# mot_de_ppass = ""
# while mot_de_ppass !="1234":
#     mot_de_ppass = input("Entrez votre mot de passe : ")
# print(" Acces autorise ")



# 5️⃣ break (arrêter la boucle)

# for i in range(7):
#     if i ==2 :
#         break
#     print(i)


# 6️⃣ continue (sauter une itération)

# for i in range(7):
#     if i == 2:
#         continue
#     print(i)

# # Exercice  table de multiplication
# nombre =int(input(print (" entrez un nombre dont on donnera sa table de multiplicattion ")))

# for i in range(12):
#     print(f"{i} *{nombre} = {i*nombre}")


# COURS 6 — LISTES (list)
# nombre = [1,2,3,5,6]
# for i in nombre:
#     print(i)


# infos = ["Donald",22,1.75,True]
# print(f"je suis {infos[0]} j'ai une taille de {infos[2]} a l'age de {infos[1]} je suis {infos[3]}")

# infos.append("ananas") # pour ajouter un element a la liste info
# print(infos[4])

# infos.insert(1, "citron") # pour ajouter un element a la liste info en specifiant la position   
# print(infos)  # ['Donald', 'citron', 'citron', 22, 1.75, True, 'ananas']
# print(infos[1])

# infos.remove("citron")
# infos.pop() # retirer le dernier element
# infos.pop(0) # retirer le premier element 
# print(infos) 
# print(len(infos))  # taille de la liste 

# for info in infos: # parcourie la liste 
#     print( f"la liste dans ce cas {infos}")

# infos.append("ananas")
# print( f"la liste dans ce cas  apres l'ajout de l'ananas {infos}")
# if  "ananas" in infos:
#     position =  infos.index("ananas") 
#     print(f" l'ananas est dans info  sa position est : {position}")
#     # somme des nombre de la liste
# else :
#     print(" l'ananas n'est pas dans info")

# infos = ["Donald","s"]
# for info in infos:
#     if len(info) > 2:
#         print(info)


## DICTIONNAIRES (dict)  cle valeur
# personne =  {
#     "nom" : "Donald",
#     "age": 21,
#     "taille": 1.75
# }

# print(personne["nom"]) # affiche le nom 
# print(personne["age"])

# # modifier la valeur
# personne["age"] = 22

# # ajouter un element
# personne["Ville"] = "Douala"
# print(personne["Ville"])

# # supprimer un element
# del personne["age"]

# #parcourir les le dictionnaire 

# # par les cles
# for cle in personne:
#     print(cle)
# # par les valeurs
# for valeur in personne.values():
#     print(valeur)

# #par  Clé + valeur (très important)
# for cle ,valeur in personne.items():
#     print (cle, ":", valeur)
# # 7️Vérifier si une clé existe
# if "nom" in personne:
#     print("le Nom exite")

# print(personne.get("nom"))

# Exemple concret (style appli)

# user = {
#     "username": "admin",
#     "password" : "1234"
# }

# login = input("Username : "  )
# password = input ("Password : ")

# if login == user["username"] and password == user["password"]:
#     print("Connexion reussie")
# else :
#     print("Erreur, verifier votre mot de pass ou votre username")

# Dictionnaire + liste (puissance )

# etudiants = [
#     {"nom": "paul","note":15},
#     {"nom": "paul","note": 9},
#     {"nom":"jean","note":18}
# ]

# for etudiant in etudiants:
#     if etudiant["note"] >= 10:
#         print(etudiant["nom"],"Admis")


# infos = {
#     "nom": "negou",
#     "age": 22,
#     "ville": "Yaounde"
# }

# print(f"Je m'appelle {infos['nom']}, j'ai {infos['age']} ans, je vis à {infos['ville']}")



# etudiants = [
#     {"nom": "paul","note":15},
#     {"nom": "paul","note": 9},
#     {"nom":"jean","note":18}
# ]
# for etudiant in etudiants:
#     if etudiant["note"] >= 10:
#         print(f"{etudiant['nom']} vous êtes admis")
#     else:
#         print(f"{etudiant['nom']} vous avez échoué")

# for etudiant in etudiants:
#     statut = "admis" if etudiant["note"] >= 10 else "échoué"
#     print(f"{etudiant['nom']} est {statut}")


# COURS 8 — FONCTIONS (def)
# def dir_bonjour():
#     print("Bonjour")

# def dire_bonjour(nom):
#     print(f"Bonjour {nom}")
# dire_bonjour("Donald")

# def addition(a,b):
#     return a+b

# resultat = addition(3,5)
# print(resultat)

# def est_majeur(age):
#     if age >= 18:
#         return True
#     else:
#         return False
    
# print(est_majeur(30)) 

# def est_majeur(age):
#     return age >= 18
# print(est_majeur(30)) 

# def presentation(nom, age):
#     print(f"Je m'appelle {nom} et j'ai {age} ans")

# presentation("Donald",12)

# def saluer(nom="Utilisateur"):
#     print(f"Bonjour {nom}")
# saluer()    
# saluer("Donald")

# Créer une fonction carre(nombre) qui retourne le carré d’un nombre.
# def carre(nombre):
#     return nombre*nombre
# print(carre(2))

# Créer une fonction est_pair(nombre) :
# def est_pair(nombre):
#     if nombre % 2 == 0:
#         print("le nombre est pair")
#         return True
#     else :
#         print("Le nombre est impair")
#         return False
    
# print(est_pair(3))

# Créer une fonction moyenne(liste) qui retourne la moyenne des nombres d’une liste.

# def moyenne(liste):
#     return sum(liste) / len(liste)

# nombres = [1, 2, 3, 4, 5]
# print(moyenne(nombres))


