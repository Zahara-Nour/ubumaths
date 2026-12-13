"""Fichier des 16 séries (+ 2 de Préparation) de « Prolonger la notion d'angle : la trigonométrie » (1re spé),
d'après la composition validée et la phase 0 du lot des 21 modèles neufs (journal
`docs/archive/wip/series-1spe-trigonometrie-progress.md`).

Usage : python3 docs/wip/questions/series-1spe-trigonometrie-fichier.py <worktree>
  - composition : series-1spe-trigonometrie-composition.py (id courts, quantités, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/1spe-series-trigonometrie/ (id écrit par create-questions).
Règles : neuf ×2 (au plus son nombre de variations), carte ×1 ; bilan = un exemplaire de chaque existant prévu
par la composition + les neufs évaluables listés (à choix ou à case ; ni carte, ni étapes à ranger).
Écrit scripts/series/chapitres/1_SPE-trigonometrie.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-1spe-trigonometrie-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '1ère Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'cercle et radians': '97e09917-2931-435f-9224-ce18d43e0fd0',
    "cosinus et sinus d'un réel": 'f7e20059-daa8-400c-bab1-42c02f37f252',
    'angles associés': '65d5e095-2294-414e-b869-6574028badc2',
    'Fonctions trigonométriques': '26ca7245-f68b-423b-a1e3-ba8f10edb5f4',
}
# Groupe sans nom affiché (g = None) : nom du groupe du découpage, pour le titre de la série
GROUPE_DU_RANGEMENT = {"cosinus et sinus d'un réel": "Cosinus et sinus d'un réel",
                       'angles associés': 'Angles associés'}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    'aae5c0fc': ('aae5c0fc-e220-4958-9604-01f110b6fecf', 'Le cercle trigonométrique'),
    '4b3c1d88': ('4b3c1d88-c064-45da-8976-820dff5be28e', 'Convertir des degrés en radians'),
    'ac9b1868': ('ac9b1868-c019-42c3-a5fe-4b2952cce654', "Longueur d'un arc du cercle trigonométrique"),
    '4b607cdd': ('4b607cdd-b051-4b3d-97d5-d0ddb7d5173a', 'Approximation de π par Archimède en Python'),
    '558c31a7': ('558c31a7-cbf0-4f7f-b282-2ada6a64c9f3', 'Placer un point sur le cercle trigonométrique'),
    'aad6c700': ('aad6c700-242c-40a4-bd13-f24b016a8a59', 'Lire le réel associé à un point du cercle'),
    'f7194c9d': ('f7194c9d-5056-4444-8a66-78205d1dde32', 'Ramener un réel dans ]−π ; π]'),
    '6a461989': ('6a461989-66f1-457d-9673-969e869b7dd5', 'Ramener un réel dans [0 ; 2π['),
    '5a89b292': ('5a89b292-e311-40fb-9115-e6572d031e40', 'Cosinus et sinus des angles remarquables'),
    'ee4e2ac6': ('ee4e2ac6-c683-47ec-91bd-524409ef241e', 'Calculer cos x connaissant sin x'),
    '7dba5a1d': ('7dba5a1d-305e-4cdf-aa9a-a07acfc1b4af', 'Calculer sin x connaissant cos x'),
    '66ecbb33': ('66ecbb33-60fc-46a9-bdfe-2a978c5dec47', 'Démontrer les valeurs de cos(π/4) et sin(π/4)'),
    '0931c87e': ('0931c87e-2038-422e-a783-a096c3bd23e8', 'Démontrer les valeurs de cos(π/3) et sin(π/3)'),
    '679a2e3e': ('679a2e3e-d034-4c9f-8c8f-5e0b6f545d1a', "Cosinus et sinus d'angles associés"),
    # Préparation (3e, 2de, 6e)
    'dbd5debf': ('dbd5debf-38d2-48f3-ae13-05701f5b09fc', "Écrire cos, sin ou tan d'un angle"),
    '1e018c93': ('1e018c93-0969-475d-a7b4-f2d4b0e8b5a2', 'Quel calcul donne la longueur ? (trigonométrie)'),
    '57c73be1': ('57c73be1-c98c-45a0-8828-94987041ab60', 'Calculer une longueur ou un angle (trigonométrie)'),
    'b30c4428': ('b30c4428-70ef-42e1-9f18-39202a380b41', 'Longueur exacte avec un angle remarquable'),
    'ccb4f5e5': ('ccb4f5e5-3494-4447-9f6a-3bc3b3622eab', "Connaître la formule du périmètre d'un disque"),
    'cfb4c692': ('cfb4c692-04d8-4cd9-9849-3b5cb94628e5', "Calculer le périmètre d'un disque"),
    '4343af4c': ('4343af4c-1549-4eb3-8471-8fd3f9233c38', "Le périmètre d'un disque est proportionnel à son diamètre"),
    '8ac28cf5': ('8ac28cf5-dd60-47af-b7aa-a84044ec42d4', "Périmètre d'une portion de disque"),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1), d'après leur lettre
NEUFS_PAR_SERIE = {1: ['A1', 'A2'], 2: ['B1', 'B2'], 5: ['C1', 'C2'], 6: ['D1', 'D2'],
                   9: ['E1', 'E2', 'E3', 'E4'], 10: ['F1'], 12: ['G1', 'G2'], 13: ['H1', 'H2'],
                   15: ['J1', 'J2', 'J3', 'J4']}
# Bilans : les neufs évaluables à choix ou à case de la partie (composition, recommandation 2)
NEUFS_PAR_BILAN = {8: ['A1', 'B1', 'C1', 'D2'],
                   16: ['E1', 'E2', 'E3', 'F1', 'G1', 'H1', 'J1', 'J2', 'J3', 'J4']}
ETAPES = {'B2', 'D1', 'H2'}  # étapes à ranger : jamais en bilan

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/1spe-series-trigonometrie/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')),
                                      len(d['variations']))
assert len(neufs) == 21, len(neufs)
assert all(neufs[k][0] for k in neufs), 'id manquant'


def item(ident, titre, q):
    return {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    nom_groupe = g or GROUPE_DU_RANGEMENT.get(r)
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {nom_groupe} · {t}'
    items = [item(*EX[id8], q) for id8, q in s['m']]
    for cle in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, carte, nvar = neufs[cle]
        items.append(item(ident, nom, 1 if carte else min(2, nvar)))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte, _ = neufs[cle]
        assert not carte and cle not in ETAPES, cle
        items.append(item(ident, nom, 1))
    assert (type_ == 'review') == (num in NEUFS_PAR_BILAN), num
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés une fois ; chaque série sans doublon de modèle
places = [c for v in NEUFS_PAR_SERIE.values() for c in v]
assert sorted(places) == sorted(neufs), set(neufs) ^ set(places)
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    items = [item(*EX[id8], q) for id8, q in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': "Prolonger la notion d'angle : la trigonométrie",
                            'id': 'fe5096cf-8370-41c8-bb80-0e95e7dbdb06'},
       'grade': '1_SPE', 'niveauxPreparation': ['2', '3', '6'], 'series': series}
out = W + '/scripts/series/chapitres/1_SPE-trigonometrie.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
