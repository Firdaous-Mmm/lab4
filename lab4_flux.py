seuil = 10  

try:
    note = float(input("Entrez la note de l'étudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)
if note <0 or note>20:
    print("note hors plage")
    exit(1)

if note >= seuil:
    print("Admis")
else:
    print("Refusé")



mot_cle = "stop"
message = ""

while message.lower() != mot_cle:
    message = input("Tapez un message (ou 'stop' pour quitter) : ")
    if message.lower() != mot_cle:
        print(f"Vous avez saisi : {message}")

print("Boucle terminée, mot-clé détecté.")


for i in range(1, 6):
    print(f"Nombre {i}")

for i in range(0, 10, 2):
    print(f"Pair : {i}")

for i in range(10, 0, -1):
    print(f"Compte à rebours : {i}")


fruits = ["pomme", "banane", "cerise"]

for index, fruit in enumerate(fruits):
    print(f"{index} → {fruit}")
for index,fruit in enumerate(fruits, start=1):
    print(f"{index} → {fruit}")