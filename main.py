from fonctions import charger_taches, sauvegarder_taches, ajouter_tache
fichier = 'tasks.json'
taches = charger_taches(fichier)
titre = input('Nouvelle tache (ou Entree): ')
if ajouter_tache(taches, titre):
    sauvegarder_taches(fichier, taches)
for t in taches:
    etat = 'x' if t['fait'] else ' '
    print(t['id'], '[' + etat + ']', t['titre'])
