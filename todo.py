# todo.py - Gestionnaire de tâches simple

taches = []

def menu():
    print("\n--- Gestionnaire de tâches ---")
    print("1. Ajouter une tâche")
    print("2. Lister les tâches")
    print("3. Supprimer une tâche")
    print("4. Quitter")
    return input("Choisissez une option: ")

def ajouter_tache():
    tache = input("Entrez une tâche: ")
    taches.append(tache)
    print(f"Tâche '{tache}' ajoutée !")

def lister_taches():
    if not taches:
        print("Aucune tâche dans la liste.")
    else:
        print("Liste des tâches :")
        for i, t in enumerate(taches, 1):
            print(f"{i}. {t}")

def supprimer_tache():
    lister_taches()
    if taches:
        index = int(input("Entrez le numéro de la tâche à supprimer: "))
        if 1 <= index <= len(taches):
            tache = taches.pop(index-1)
            print(f"Tâche '{tache}' supprimée !")
        else:
            print("Numéro invalide.")
    print("Fonction supprimer_tache prête")

while True:
    choix = menu()
    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        lister_taches()
    elif choix == "3":
        supprimer_tache()
    elif choix == "4":
        print("Au revoir !")
        break
    else:
        print("Option invalide.")

taches.append("Test affichage")
lister_taches()
print("Nouvelle fonctionnalité test")
print("Conflit sur master")
print("Changement depuis master")




