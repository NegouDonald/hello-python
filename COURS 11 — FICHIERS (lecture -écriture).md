Parfait 😄🔥
Là tu entres dans un domaine **très utilisé en vrai dev** : travailler avec des fichiers.

---


# 🧠 COURS 11 — FICHIERS (lecture / écriture)

## 1️⃣ Pourquoi utiliser des fichiers ?

👉 Pour :

* sauvegarder des données
* lire des informations
* faire des logs
* stocker des résultats

---

## 2️⃣ Ouvrir un fichier

```python
f = open("test.txt", "r")
```

👉 Modes principaux :

* `"r"` → lire
* `"w"` → écrire (écrase tout ⚠️)
* `"a"` → ajouter
* `"r+"` → lire + écrire

---

## 3️⃣ Lire un fichier

### 📖 Lire tout

```python
f = open("test.txt", "r")
contenu = f.read()
print(contenu)
f.close()
```

---

### 📖 Lire ligne par ligne

```python
f = open("test.txt", "r")

for ligne in f:
    print(ligne)

f.close()
```

---

## 4️⃣ Écrire dans un fichier

```python
f = open("test.txt", "w")
f.write("Bonjour Python\n")
f.write("Deuxième ligne")
f.close()
```

⚠️ `"w"` efface le contenu existant

---

## 5️⃣ Ajouter dans un fichier

```python
f = open("test.txt", "a")
f.write("\nNouvelle ligne")
f.close()
```

---

## 6️⃣ ⚠️ Bonne pratique (TRÈS IMPORTANT)

👉 Toujours utiliser `with` :

```python
with open("test.txt", "r") as f:
    contenu = f.read()
    print(contenu)
```

👉 Le fichier se ferme automatiquement ✅

---

## 7️⃣ Exemple complet (niveau réel)

```python
nom = input("Nom : ")

with open("users.txt", "a") as f:
    f.write(nom + "\n")

print("Nom enregistré !")
```

---

## 8️⃣ Lire et traiter les données

```python
with open("users.txt", "r") as f:
    for ligne in f:
        print(ligne.strip())
```

👉 `.strip()` enlève les retours à la ligne

---

## 9️⃣ Vérifier si un fichier existe (bonus)

```python
import os

if os.path.exists("test.txt"):
    print("Le fichier existe")
```

---

## 🔟 Erreurs classiques ❌

❌ oublier de fermer le fichier
❌ utiliser `"w"` sans faire attention
❌ oublier `.strip()`
❌ lire un fichier qui n’existe pas

---

## 1️⃣1️⃣ Exercice 💪 (niveau développeur)

### Exercice 1

Créer un programme qui :

* demande un nom
* l’enregistre dans `noms.txt`

---

### Exercice 2

Lire le fichier `noms.txt` et afficher tous les noms

---

### Exercice 3 (🔥)

Créer un système :

* ajouter des notes dans `notes.txt`
* lire et afficher la moyenne

---

## 🧠 Bonus ⭐

```python
with open("notes.txt", "r") as f:
    notes = [int(ligne.strip()) for ligne in f]
    print(sum(notes) / len(notes))
```

---

# 🏆 OBJECTIF

👉 Après ce cours :

* tu peux sauvegarder des données
* lire des fichiers
* créer des mini systèmes

---

## ⏭️ Prochaine étape

👉 **Cours 12 : listes avancées & list comprehension 🔥**

---

Envoie-moi tes exercices, je corrige avec une note 👨‍🏫🔥
Tu deviens vraiment un dev complet 💪🐍
