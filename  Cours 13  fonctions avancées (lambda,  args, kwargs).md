Parfait 😄🔥
Là on entre dans un **niveau avancé très utilisé par les devs Python**.
👉 Si tu maîtrises ça, ton code devient **propre, flexible et puissant**.

---

# 🧠 COURS 13 — FONCTIONS AVANCÉES

## 🔥 1️⃣ Fonctions `lambda` (fonctions anonymes)

👉 Petite fonction écrite en **une seule ligne**

---

### 🔹 Exemple simple

```python
carre = lambda x: x * x

print(carre(4))  # 16
```

👉 équivalent de :

```python
def carre(x):
    return x * x
```

---

### 🔹 Avec plusieurs paramètres

```python
addition = lambda a, b: a + b
```

---

## 🔹 Utilisation réelle (très important)

### avec `sorted()`

```python
etudiants = [
    {"nom": "Paul", "note": 15},
    {"nom": "Marie", "note": 9},
    {"nom": "Jean", "note": 18}
]

tri = sorted(etudiants, key=lambda e: e["note"])
print(tri)
```

---

# 🧠 2️⃣ `*args` (nombre variable d’arguments)

👉 Permet de passer **plusieurs valeurs**

```python
def somme(*args):
    return sum(args)

print(somme(1, 2, 3, 4))  # 10
```

👉 `args` est un **tuple**

---

## 🔹 Exemple

```python
def afficher(*noms):
    for nom in noms:
        print(nom)

afficher("Paul", "Marie", "Jean")
```

---

# 🧠 3️⃣ `**kwargs` (arguments nommés)

👉 Permet de passer des **données clé → valeur**

```python
def afficher_infos(**kwargs):
    for cle, valeur in kwargs.items():
        print(cle, ":", valeur)

afficher_infos(nom="Paul", age=20)
```

👉 `kwargs` est un **dictionnaire**

---

# 🔥 4️⃣ Mélanger tout

```python
def test(a, *args, **kwargs):
    print("a :", a)
    print("args :", args)
    print("kwargs :", kwargs)

test(1, 2, 3, nom="Paul", age=20)
```

---

# 🧠 5️⃣ Cas réel (niveau pro)

```python
def creer_utilisateur(**infos):
    return infos

user = creer_utilisateur(nom="Donald", age=22, ville="Douala")
print(user)
```

---

# ⚠️ 6️⃣ Erreurs classiques

❌ oublier `*` ou `**`
❌ confondre `args` et `kwargs`
❌ rendre le code illisible avec trop de lambda

---

# 🧠 7️⃣ Quand utiliser ?

| Outil    | Utilisation                |
| -------- | -------------------------- |
| lambda   | petite fonction rapide     |
| *args    | nombre d’arguments inconnu |
| **kwargs | données flexibles          |

---

# 💪 EXERCICES

## 🔹 Exercice 1

Créer une fonction avec `*args` qui retourne le produit des nombres

---

## 🔹 Exercice 2

Créer une fonction avec `**kwargs` qui affiche :

```text
nom : Paul
age : 20
```

---

## 🔹 Exercice 3 🔥

Créer une liste de dictionnaires étudiants
👉 trier par note avec `lambda`

---

## 🔹 Exercice 4 🔥🔥

Créer une fonction :

```python
def calcul(operation, a, b)
```

👉 utiliser `lambda` pour :

* addition
* multiplication

---

# 🏆 OBJECTIF

👉 Après ce cours :

* tu écris du code **flexible**
* tu comprends les bases des frameworks (Django, API…)

---

## ⏭️ Prochaine étape

👉 **Cours 14 : Programmation Orientée Objet (POO) 🔥**

---

Envoie-moi tes exercices, je corrige avec une note 👨‍🏫🔥
Là tu passes clairement **niveau intermédiaire avancé** 💪🐍
