# class personne :
#     pass

# p1 = personne()

# class Personne :
#     def __init__(self,nom,age):
#         self.nom = nom
#         self.age = age

# p1 =  Personne("paul",22)

# print(p1.nom)
# print(p1.age)

# Méthodes (fonctions dans une classe)

# class Personne:
#     def __init__(self,nom):
#          self.nom = nom

#     def saluer(self):
#          print("Bonjour je suis ",self.nom)

# p1 = Personne("paul")
# p1.saluer()

# Encapsulation (protection des données)
#
# class  Compte :
#     def __init__(self,solde):
#         self .__solde = solde

#     def afficher_solde(self):
#         return self .__solde
       
#Héritage (super puissant)

class Animal:
    def parler(self):
        print("Je fais un son")

class Chien(Animal):
    def parler(self):
        print("je aboie")

# Polymorphisme/

animaux = [Chien(),Animal()]
for a in animaux:
    a.parler()
