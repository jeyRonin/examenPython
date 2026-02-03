
def compter_voyelles(phrase):
    voyelles = "aeiouy"
    compteur = 0
    for c in phrase:
        if c in voyelles:
            compteur += 1
    return compteur


def transformer_phrase(liste_mots):
    nouvelle = []

    for mot in liste_mots:
        if len(mot) % 2 == 0:
            nouvelle.append(mot.upper())
        else:
            nouvelle.append(mot)

    return " ".join(nouvelle)


phrase = input("Entrez une phrase : ")

phrase = phrase.lower()

mots = phrase.split()

print("Liste des mots :", mots)

nb_mots = len(mots)
print("Nombre total de mots :", nb_mots)

mot_long = mots[0]
for m in mots:
    if len(m) > len(mot_long):
        mot_long = m

print("Mot le plus long :", mot_long)

nb_voyelles = compter_voyelles(phrase)
print("Nombre total de voyelles :",nb_voyelles)

nouvelle_phrase = transformer_phrase(mots)
print("Nouvelle phrase :", nouvelle_phrase)

