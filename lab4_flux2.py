seuil = 10
notes = []

def saisir_notes(max_notes=10, seuil=10):
    notes = []
    compteur = 0

    while compteur < max_notes:
        entree = input("Entrez une note ou 'stop' : ").strip()
        if entree.lower() == "stop":
            break
        try:
            note = float(entree)
        except ValueError:
            print("Valeur incorrecte, merci d'entrer un nombre.")
            continue
        notes.append(note)
        compteur += 1
    else:
        print(f"Limite de {max_notes} notes atteinte.")

    return notes, seuil


notes, seuil = saisir_notes()

for index, note in enumerate(notes, start=1):
    statut = "Admis" if note >= seuil else "Refusé"
    print(f"Étudiant {index} : note {note} → {statut}")

if notes:
    moyenne = sum(notes) / len(notes)
    if moyenne >= 16:
        mention = "Très bien"
    elif moyenne >= 14:
        mention = "Bien"
    elif moyenne >= 12:
        mention = "Assez bien"
    elif moyenne >= seuil:
        mention = "Passable"
    else:
        mention = "Ajourné"
    print(f"Moyenne : {moyenne:.2f} → {mention}")