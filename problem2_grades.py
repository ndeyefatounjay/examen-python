students = [
    ("Ali", 12),
    ("Fatou", 17),
    ("Moussa", 9),
    ("Awa", 14),
    ("Ibrahima", 7)
]

def calculer_statistiques(liste_eleves):
    notes = [eleve[1] for eleve in liste_eleves]
    
    moyenne = sum(notes) / len(notes)
    note_max = max(notes)
    note_min = min(notes)
    
    admis = [eleve for eleve in liste_eleves if eleve[1] >= 10]
    ajournes = [eleve for eleve in liste_eleves if eleve[1] < 10]
    
    # Liste des noms admis triée par ordre alphabétique
    noms_admis_tries = sorted([eleve[0] for eleve in admis])
    
    return moyenne, note_max, note_min, admis, ajournes, noms_admis_tries

# Exécution et affichage
moy, maxi, mini, list_admis, list_ajournes, noms_tries = calculer_statistiques(students)

print("Liste des étudiants et leurs notes :", students)
print(f"Moyenne de la classe : {moy}")
print(f"Note maximale : {maxi}")
print(f"Note minimale : {mini}")
print(f"Étudiants admis : {list_admis}")
print(f"Étudiants ajournés : {list_ajournes}")
print(f"Noms des admis (triés) : {noms_tries}")


students = [
    ("Ali", 12),
    ("Fatou", 17),
    ("Moussa", 9),
    ("Awa", 14),
    ("Ibrahima", 7),
]

def calculer_stats(liste) :
    notes =[s [1] for s in liste]

    moyenne = sum(notes) / len(notes)
    note_max = max(notes)
    note_min = min(notes)
    return moyenne, note_max, note_min

def filtrer_et_afficher (liste):
    moy, maxi, mini = calculer_stats(liste)

    admis = [s for s in liste if s[1] >= 10]
    ajournes = [s for s in liste if s[1] < 10]


    nom_admis_tries = sorted ([s [0] for s in admis])

    print("--- Liste de tous les étudiants ---")
    for nom, note in liste:
        print(f"Étudiant: {nom}, Note: {note}")
        
    print(f"\nMoyenne de la classe : {moy}")
    print(f"Note maximale : {maxi}")
    print(f"Note minimale : {mini}")
    
    print(f"\nÉtudiants admis : {admis}")
    print(f"Étudiants ajournés : {ajournes}")
    print(f"Noms des admis (triés par alphabet) : {nom_admis_tries}")

filtrer_et_afficher(students)




