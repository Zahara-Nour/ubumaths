"""Ajoute des cartes de Cours de 5e à quatre Préparations de 2de et de Terminale (validé par David le 2026-12-23).

Usage : python3 docs/wip/questions/preparations-cours-5e.py $PWD   (relance sans effet)
"""
import json, sys

R = sys.argv[1] + '/scripts/series/chapitres/'
FREQ = ('Carte : effectif et fréquence', '4a53c856-ba33-4cce-bafd-16f1456385d0')
DROITE = ('Cours : la droite graduée et les nombres relatifs', 'cce7d1c9-81b2-4660-ab9d-fb11643e8f5c')
RELATIFS = ('Cours : comparer deux nombres relatifs', '9fa2af06-fc63-481c-94ed-e97ec715393c')
FRACTIONS = ('Cours : comparer deux fractions de dénominateurs quelconques', '77a921eb-6127-4743-96af-ed4f49a3f9e5')
TRIANGLE = ("Cours : l'aire d'un triangle", 'a7cd6a1a-29f9-4735-9746-5b2b750860e3')
# (fichier, texte du titre de la série, cartes, position)
A = [
    ('2-tableaux-croises', 'Fréquences et pourcentages', [FREQ], 1),
    ('2-nombres-reels', 'Droite graduée et comparaison', [DROITE, RELATIFS, FRACTIONS], 0),
    ('T_SPE-integrales', 'Aires des figures usuelles', [TRIANGLE], 0),
    ('T_COMP-integration', 'Aires des figures usuelles', [TRIANGLE], 0),
]
for f, titre, cartes, pos in A:
    p = f'{R}{f}.json'
    d = json.load(open(p))
    [s] = [s for s in d['series'] if s.get('section') and titre in s['title']]
    deja = {i['templateId'] for i in s['items']}
    neufs = [{'modele': m, 'templateId': i, 'quantity': 1, 'delay': 0} for m, i in cartes if i not in deja]
    s['items'][pos:pos] = neufs
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent='\t')
    print(f, '|', s['title'], ': +', len(neufs))
