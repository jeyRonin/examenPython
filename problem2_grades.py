# problem2_grades.py

students = [
    ("Ali", 12),
    ("Fatou", 17),
    ("Moussa", 9),
    ("Awa", 14),
    ("Ibrahima", 7)
]


def moyenne(liste):
    somme = 0
    for nom, note in liste:
        somme += note
    return somme / len(liste)


def liste_admis(liste):
    admis = []
    for nom, note in liste:
        if note >= 10:
            admis.append(nom)
    admis.sort()
    return admis


# Affichage des étudiants

print("Étudiants et notes :")
for nom, note in students:
    print(nom, ":", note)

# Moyenne

moy = moyenne(students)
print("\nMoyenne de la classe :", moy)

# Note max / min

max_note = students[0][1]
min_note = students[0][1]

for nom, note in students:
    if note > max_note:
        max_note = note
    if note < min_note:
        min_note = note

print("Note maximale :", max_note)
print("Note minimale :", min_note)

# Listes admis / ajournés

admis = []
ajournes = []

for nom, note in students:
    if note >= 10:
        admis.append(nom)
    else:
        ajournes.append(nom)

print("\nEtudiant admis :", admis)
print("Etudiant ajournes :", ajournes)

#Nouvelles d'admis triee
liste_admis_triee = liste_admis(students)
print("\nNoms des admis par ordre alphabetique :", liste_admis_triee)
