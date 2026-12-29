"""Écrit des sondes : une copie de chaque modèle dont les specs sont des réponses d'élèves plausibles, toutes attendues « juste ».

Un ❌ n'est pas une erreur : il montre le verdict rendu, à relire. Usage : python3 sondes.py <dossier du lot> <sortie> <cas.json>
`cas.json` : [[fichier, variation, {variables}, [réponses]], …]
"""
import json
import os
import sys

lot, sortie, cas = sys.argv[1:4]
os.makedirs(sortie, exist_ok=True)
for f in os.listdir(sortie):
    if f.endswith(('.json', '.log')):
        os.remove(os.path.join(sortie, f))
for f, v, jeu, reponses in json.load(open(cas, encoding='utf-8')):
    m = json.load(open(os.path.join(lot, f + '.json'), encoding='utf-8'))
    m['testSpecs'] = [{'description': ' | '.join(r) if isinstance(r, list) else r, 'variationIndex': v, 'variables': {k: str(x) for k, x in jeu.items()},
                       'answers': r if isinstance(r, list) else [r], 'expected': {'status': 'correct'}} for r in reponses]
    json.dump(m, open(os.path.join(sortie, f'{f}-v{v}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
