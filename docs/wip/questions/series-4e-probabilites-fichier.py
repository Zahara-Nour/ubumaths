"""Fichier des séries (dont 1 de Préparation) de « Calculer ses chances : les probabilités » (4e),
d'après la composition validée (2026-12-23) et le lot des 26 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-probabilites-fichier.py <worktree> [<dossier du lot>]
  - composition : series-4e-probabilites-composition.py (id courts, quantités, neufs par clé C1…ALG3) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-23), ci-dessous ; ceux de 5e ne servent
    qu'à la Préparation : niveauxPreparation ['5'] ;
  - modèles neufs : scripts/questions/4e-series-probabilites/ (id écrit par create-questions), ou le dossier
    donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-probabilites.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-probabilites-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4e-series-probabilites'
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-23) : le rangement de chaque groupe, et des bilans.
NOEUDS = {'événements': 'bf76cfc3-c293-417c-a623-2a7cb502072a',
          'probabilité simple': 'a96ca5c4-229b-48af-87ae-119c7e7610f0',
          'Expériences aléatoires': 'ef42f135-69a9-41ce-a7d5-9b2c5df5d0cb',
          'fréquences': 'fee494e2-ff92-4406-bde4-f7debea7ddea',
          'Variables et instructions': '506c3771-9751-41eb-9608-6a318fc7c280'}
# Modèles existants retenus (prod, publiés, 2026-12-23) : id8 → (id, titre)
EX = {
    '0d7dca16': ('0d7dca16-40f1-4718-8e94-af13433dcf4f', 'Expérience aléatoire, issue, évènement'),
    '17a469bb': ('17a469bb-bfb8-4c3d-b11b-8e9e87929f5f', 'Fluctuation des fréquences'),
    '18f354de': ('18f354de-ba1e-40c8-b859-e17bd915e060', 'Carte : calculer une probabilité'),
    '247fddd1': ('247fddd1-1467-46db-888a-0871b02617c5', 'Évènement contraire'),
    '4d716358': ('4d716358-ccc6-42c1-a862-f738aa134357', 'Décrire une expérience aléatoire'),
    '573e296b': ('573e296b-a1f1-46f9-ba73-6f2c63b212b7', 'Remplir un tableau d’effectifs et de fréquences'),
    '5d0dc0e5': ('5d0dc0e5-2de4-4528-abd3-a6627f076af1', 'Probabilité : issues équiprobables'),
    'a3d686e2': ('a3d686e2-28e5-4ae2-b7ea-551ca50e10fa', 'Carte : répéter une expérience'),
    'abd1eeb7': ('abd1eeb7-24dd-4f51-bb29-0c85223cd553', 'Contraire, réunion, intersection'),
    'b28ed4fa': ('b28ed4fa-8a9c-4aaa-986f-00da7fde2215', 'Deux épreuves'),
    'bb4dc318': ('bb4dc318-4dbc-4411-92f2-5c27a67763e0', 'Fréquences et probabilités'),
    'c62697f1': ('c62697f1-d528-49ca-9f73-e2ed3e5c67da', 'Carte : le vocabulaire du hasard'),
    'e73b947f': ('e73b947f-b2c7-4003-97b3-32ec00ffdaf4', "Probabilité d'un évènement"),
    'f4f0d076': ('f4f0d076-e95e-4662-b0a4-d04b0b5416c9', 'Probabilité en décimal ou en pourcentage'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 26, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        if q > len(variations):
            print(f'  ⚠ {titre} : {q} questions sur {len(variations)} variation(s) retenue(s)')
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q or 1, v[0] if v else None)


def cle_de(texte):
    # « C1. Carte … » (série du groupe) ou « C2 » (bilan)
    return texte.split('.')[0].strip()


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    if type_ == 'review':
        titre = f'{COURT} · {p} · Bilan'
    elif g == 'Pour aller plus loin':
        titre = f'{COURT} · {p} · {g} · {t}'
    else:
        titre = f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    for texte, q in s['ecrire']:
        ident, nom, carte = neufs[cle_de(texte)]
        assert not (carte and type_ == 'review'), (texte, titre)
        assert carte == (q == 0), (texte, q)
        items.append(item(ident, nom, 1 if carte else q))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun titre en double
places = {cle_de(texte) for s in S for texte, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres))

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Calculer ses chances : les probabilités',
                            'id': '6cd052a2-227c-4c42-8364-21a46925bd2b'},
       'grade': '4', 'niveauxPreparation': ['5'],
       'series': series}
out = W + '/scripts/series/chapitres/4-probabilites.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
