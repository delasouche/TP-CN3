import json
from pathlib import Path

def charger_taches(chemin):
    f = Path(chemin)
    if not f.exists():
        return []
    return json.loads(f.read_text(encoding='utf-8'))

def sauvegarder_taches(chemin, taches):
    Path(chemin).write_text(json.dumps(taches, indent=2, ensure_ascii=False), encoding='utf-8')

def ajouter_tache(taches, titre):
    titre = titre.strip()
    if not titre:
        return False
    taches.append({'id': len(taches) + 1, 'titre': titre, 'fait': False})
    return True
