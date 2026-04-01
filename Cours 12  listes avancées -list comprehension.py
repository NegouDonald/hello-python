# nombres = [1, 2, 3, 4, 5]
# Version classique
# carres = []

# for i in range(5):
#     carres.append(i * i)
# print(carres)

# Version pro
# carres = [i * i for i in range(5)]
# print(carres)

# pairs = [i for i in range(10) if i % 2 == 0]
# print(pairs)

noms = ["paul", "marie", "jean"]

majuscules = [nom.upper() for nom in noms]

print(noms)