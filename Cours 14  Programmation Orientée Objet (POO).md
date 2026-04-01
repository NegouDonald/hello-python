Parfait 😄🔥
Là on entre dans **LE cœur du développement logiciel** :
👉 **la Programmation Orientée Objet (POO)**

C’est ce que tu vas utiliser dans **Django, Java, APIs, apps… partout**.

---

# 🧠 COURS 14 — PROGRAMMATION ORIENTÉE OBJET (POO)

---

# 🔥 1️⃣ C’est quoi la POO ?

👉 La POO permet de modéliser le monde réel avec du code

Exemple :

* 👤 Personne
* 🚗 Voiture
* 🏦 Compte bancaire

👉 Chaque élément = **objet**

---

# 🧱 2️⃣ Classe et Objet

## 🔹 Classe

👉 modèle / plan

```python
class Personne:
    pass
```

---

## 🔹 Objet

👉 instance de la classe

```python
p1 = Personne()
```

---

# 🔥 3️⃣ Attributs (variables)

```python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

p1 = Personne("Paul", 20)

print(p1.nom)
print(p1.age)
```

👉 `__init__` = constructeur

---

# 🔥 4️⃣ Méthodes (fonctions dans une classe)

```python
class Personne:
    def __init__(self, nom):
        self.nom = nom

    def saluer(self):
        print("Bonjour, je suis", self.nom)

p1 = Personne("Paul")
p1.saluer()
```

---

# 🧠 5️⃣ `self` (TRÈS IMPORTANT)

👉 représente l’objet lui-même

```python
self.nom
```

---

# 🔥 6️⃣ Encapsulation (protection des données)

```python
class Compte:
    def __init__(self, solde):
        self.__solde = solde  # privé

    def afficher_solde(self):
        return self.__solde
```

👉 `__solde` = privé

---

# 🔥 7️⃣ Héritage (super puissant)

👉 une classe peut hériter d’une autre

```python
class Animal:
    def parler(self):
        print("Je fais un son")

class Chien(Animal):
    def parler(self):
        print("Je aboie")
```

---

# 🔥 8️⃣ Polymorphisme

👉 même méthode, comportement différent

```python
animaux = [Chien(), Animal()]

for a in animaux:
    a.parler()
```

---

# 🔥 9️⃣ Cas réel (niveau dev)

```python
class Etudiant:
    def __init__(self, nom, note):
        self.nom = nom
        self.note = note

    def est_admis(self):
        return self.note >= 10

e1 = Etudiant("Paul", 12)
print(e1.est_admis())
```

---

# ⚠️ 10️⃣ Erreurs classiques

❌ oublier `self`
❌ mal utiliser `__init__`
❌ confondre classe et objet
❌ accès direct aux variables privées

---

# 🧠 11️⃣ Pourquoi c’est important ?

✔️ organiser le code
✔️ réutiliser facilement
✔️ base de Django / Java / API

---

# 💪 EXERCICES

## 🔹 Exercice 1

Créer une classe `Voiture` avec :

* marque
* vitesse

👉 méthode afficher()

---

## 🔹 Exercice 2

Créer une classe `CompteBancaire` :

* solde privé
* méthode déposer
* méthode retirer

---

## 🔹 Exercice 3 🔥

Créer une classe `Animal`
👉 puis `Chat` et `Chien` qui héritent

---

## 🔹 Exercice 4 🔥🔥

Créer une classe `Etudiant` :

* nom, note
* méthode admis()

👉 afficher les admis d’une liste

---

# 🏆 OBJECTIF

👉 Après ce cours :

* tu comprends **la vraie programmation**
* tu peux créer des projets solides
* tu es prêt pour **Django et projets pro**

---

## ⏭️ Prochaine étape

👉 **Cours 15 : fichiers + POO (mini projet réel)** 🔥

---

Envoie-moi tes exercices, je corrige comme un vrai prof 👨‍🏫🔥
Là tu viens de passer **niveau développeur** 💪🚀
