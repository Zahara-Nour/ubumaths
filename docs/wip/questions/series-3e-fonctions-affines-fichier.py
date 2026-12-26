"""Fichier des 12 séries (+ 1 de Préparation) de « Lire une droite : les fonctions affines » (3e),
d'après la composition validée (2026-12-15) et la phase 0 du lot des 11 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-fonctions-affines-fichier.py <worktree>
  - composition : series-3e-fonctions-affines-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-fonctions-affines/ (id écrit par create-questions).
Écrit scripts/series/chapitres/3-fonctions-affines.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-fonctions-affines-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {
    'expression et droite': '7e573da7-10dc-4ada-88bb-95d6efd9922b',
    'coefficient directeur et ordonnée à l\'origine': 'e3f91bf9-e5d6-4edd-821c-ab6f973b7476',
    'Fonctions affines': '01303d39-dbe9-4183-b3bf-ed703598aec1',
}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '2d29792b': ('2d29792b-f7d7-4950-90db-9530ca3b02c4', 'Vocabulaire des fonctions affines'),
    '51a8db37': ('51a8db37-292e-4e12-8688-a71cddecc576', "Lire l'expression d'une fonction affine sur sa droite"),
    'c64028b0': ('c64028b0-2001-4320-a02b-5d0692089d1a', "Lire l'ordonnée à l'origine"),
    '9414e0a3': ('9414e0a3-073c-4cd2-89c4-0d769fe60825', "Lire les coefficients d'une fonction affine sur son expression"),
    '0d0e88f5': ('0d0e88f5-3825-418f-b12b-d6e541fbecba', 'Lire un coefficient directeur entier'),
    'b9771108': ('b9771108-fe6a-4f37-8b49-671b5627f5d3', 'Lire un coefficient directeur fractionnaire'),
    '7c07749c': ('7c07749c-c90d-4393-a087-370f518e93e6', "Déterminer si un point appartient à la courbe représentative d'une fonction affine"),
    '15ddcc75': ('15ddcc75-6c66-4ad1-a9e9-cd843241d006', 'Déterminer une image par une fonction affine'),
    '1c5bce2c': ('1c5bce2c-5cdd-4c36-b11e-8b222844252f', 'Reconnaître une fonction affine'),
    '0d43f797': ('0d43f797-8217-4dfe-a2be-9ee040f1ca35', 'Reconnaître une fonction affine'),
    'b213f446': ('b213f446-242b-4177-851a-2c50978a9f5f', 'Représenter graphiquement une fonction affine'),
    '8725107f': ('8725107f-da05-4044-a574-0fa76af92500', 'Déterminer une fonction affine par deux images'),
    'c94c0a9d': ('c94c0a9d-e904-4c0e-9476-fc6fb3ea554e', 'Méthode : image ou antécédent, quel calcul ?'),
    'd4f38d30': ('d4f38d30-3575-472f-827c-cc2d8ad6c651', "Lire les coordonnées d'un point"),
    'd4d56c1b': ('d4d56c1b-d411-49fc-a314-dc2bf14bf05e', 'Placer un point de coordonnées données'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0).
# Les cartes passent en tête de leur série de Cours ; les autres neufs, en tête aussi (Cours et
# Méthodes : le neuf d'abord, comme dans la composition).
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 4)],
    2: [('M1', 3)],
    4: [('P1', 2), ('P2', 2)],
    5: [('C3', 4)],
    6: [('M2', 2)],
    8: [('C4', 1), ('C5', 4)],
    9: [('M3', 3)],
    11: [('P3', 2)],
}
# Bilan : chaque neuf évaluable retenu par la composition, une fois (jamais une carte)
NEUFS_PAR_BILAN = {12: [e[0] for e in S[11]['ecrire']]}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-fonctions-affines/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 11, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    return [item(*EX[e[0]], e[1], e[2] if len(e) > 2 else None) for e in m]


def serie(s, neufs_serie=(), neufs_bilan=()):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    cartes, autres = [], []
    for cle, q in neufs_serie:
        ident, nom, carte = neufs[cle]
        (cartes if carte else autres).append(item(ident, nom, q))
    if t in ('Cours', 'Méthodes'):
        items = cartes + autres + items_existants(s['m'])
    else:
        items = cartes + items_existants(s['m']) + autres
    for cle in neufs_bilan:
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    return {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
            'group_name': g, 'part_name': p, 'form': forme, 'items': items}


series = [serie(s, NEUFS_PAR_SERIE.get(n, []), NEUFS_PAR_BILAN.get(n, [])) for n, s in enumerate(S, 1)]

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items_existants(prep['m'])})

doc = {'modeleDeChapitre': {'titre': 'Lire une droite : les fonctions affines',
                            'id': '112d8ebb-68c8-4ca2-b96a-d6f2903632fd'},
       'grade': '3', 'niveauxAcceptes': [], 'niveauxPreparation': ['5'],
       'series': series}
out = W + '/scripts/series/chapitres/3-fonctions-affines.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
