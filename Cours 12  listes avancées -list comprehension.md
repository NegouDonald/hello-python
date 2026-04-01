Parfait 😄🔥
Là on entre dans un truc **très puissant et très utilisé par les pros** :
👉 **les listes avancées + list comprehension**

---

# 🧠 COURS 12 — LISTES AVANCÉES & LIST COMPREHENSION

## 1️⃣ Rappel rapide

Une liste :

```python
nombres = [1, 2, 3, 4, 5]
```

---

# 🔥 2️⃣ List Comprehension (très important)

👉 Permet de créer une liste **en une seule ligne**

---

## 🔹 Exemple simple

### ❌ Version classique

```python
carres = []

for i in range(5):
    carres.append(i * i)
```

### ✅ Version pro

```python
carres = [i * i for i in range(5)]
```

---

## 🔹 Avec condition

```python
pairs = [i for i in range(10) if i % 2 == 0]
```

👉 Résultat :

```
[0, 2, 4, 6, 8]
```

---

## 🔹 Avec transformation

```python
noms = ["paul", "marie", "jean"]

majuscules = [nom.upper() for nom in noms]
```

---

## 🔹 Avec filtre + transformation

```python
noms = ["paul", "marie", "jean", "al"]

longs = [nom.upper() for nom in noms if len(nom) > 3]
```

---

# 🔁 3️⃣ Parcours avancé (index + valeur)

```python
noms = ["paul", "marie", "jean"]

for i, nom in enumerate(noms):
    print(i, nom)
```

---

# 🔄 4️⃣ Fonctions utiles sur les listes

## 🔹 `sorted()`

```python
nombres = [5, 2, 9, 1]
print(sorted(nombres))
```

---

## 🔹 `reverse()`

```python
nombres.reverse()
```

---

## 🔹 `min()`, `max()`

```python
print(min(nombres))
print(max(nombres))
```

---

## 🔹 `sum()`

```python
print(sum(nombres))
```

---

# 🔥 5️⃣ Cas réel (niveau dev)

```python
etudiants = [
    {"nom": "Paul", "note": 15},
    {"nom": "Marie", "note": 9},
    {"nom": "Jean", "note": 18}
]

admis = [e["nom"] for e in etudiants if e["note"] >= 10]

print(admis)
```

👉 Résultat :

```
['Paul', 'Jean']
```

---

# ⚠️ 6️⃣ Erreurs classiques

❌ oublier la condition
❌ mauvaise syntaxe
❌ rendre le code illisible (trop complexe)

---

# 🧠 7️⃣ Quand utiliser ?

✔️ pour filtrer
✔️ pour transformer
✔️ pour simplifier le code

❌ éviter si trop compliqué

---

# 💪 EXERCICES (très important)

## 🔹 Exercice 1

Créer une liste des carrés des nombres de 1 à 10 avec list comprehension

---

## 🔹 Exercice 2

Créer une liste contenant seulement les nombres pairs entre 1 et 20

---

## 🔹 Exercice 3 🔥

À partir d’une liste :

```python
notes = [12, 8, 15, 9, 17]
```

👉 créer une liste :

* "Admis" si >=10
* "Échoué" sinon

---

## 🔹 Exercice 4 🔥🔥

À partir de :

```python
noms = ["paul", "marie", "jean"]
```

👉 créer une liste avec :

* noms en MAJUSCULES
* seulement ceux avec longueur > 4

---

# 🏆 OBJECTIF

👉 Après ce cours :

* tu écris du code **court, propre, puissant**
* tu penses comme un **développeur Python**

---

## ⏭️ Prochaine étape

👉 **Cours 13 : fonctions avancées (lambda, *args, **kwargs)**

---

Envoie-moi tes exercices, je corrige avec note 👨‍🏫🔥
Là tu passes clairement un cap 💪🐍
