"""Fichier des 19 séries (+ 2 de Préparation) de « Compter sans tout énumérer : le dénombrement » (Tle spé),
d'après la composition validée (2026-12-12) et la phase 0 du lot des 21 modèles neufs.

Usage : python3 docs/wip/questions/series-tspe-denombrement-fichier.py <worktree>
  - composition : series-tspe-denombrement-composition.py (id courts, quantités, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-12), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-denombrement/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-denombrement.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-denombrement-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-12)
NOEUDS = {
    'Dénombrement': '069f81b0-ec73-461e-85e4-9759baa37bb2',
    'Principes de dénombrement': 'e31afec7-a8fe-4363-8046-974bc89f6c54',
    'principes additif et multiplicatif': '6674a0eb-a289-46fb-abbf-15b0b27ab724',
    'Arrangements et permutations': '165f30d8-7132-46e5-a194-5fa009b579ae',
    'Combinaisons': 'b0d50484-f7a8-4afd-83e0-c4349028cf7a',
    'combinaisons': '45184632-f878-4a46-94a4-cbbf3906a930',
    'Problèmes de dénombrement': 'b6b9da4f-d0f5-495e-828a-286c76dc8192',
}
# Modèles existants retenus (prod, publiés, 2026-12-12)
EX = {
    '0598a535': ('0598a535-b015-4367-a775-fccf2e9b3151', 'Intersection de deux ensembles finis'),
    '0671ee48': ('0671ee48-8a7a-4da3-8dd4-55c2861c8134', 'Permutations en Python : générer, tirer au hasard'),
    '07ebdcbe': ('07ebdcbe-dc7c-45cf-ad81-df70231719a2', 'Coefficients binomiaux : chemins à k succès'),
    '0965c56c': ('0965c56c-7808-4698-8c1f-8124d3a6505d', "k-uplets d'éléments distincts : codes, bureaux, places, anagrammes"),
    '0a1ff14f': ('0a1ff14f-ac73-4b9e-ab4c-a4d465c78e76', "Cardinal d'une réunion"),
    '0bde6091': ('0bde6091-c122-46c0-94d5-a97cdde28d9d', 'Chemins sur un quadrillage : combinaisons'),
    '0feeabaf': ('0feeabaf-e90d-45a1-b5f1-997b3da067a7', '« Exactement » : produit de combinaisons'),
    '176ccc33': ('176ccc33-4f64-40fc-ae8c-4c41e967f2be', "Écrire les parties à 2 ou 3 éléments d'une liste en Python"),
    '185496e9': ('185496e9-4ba8-4104-a08f-30b59145796c', 'Démontrer la relation de Pascal par le calcul'),
    '2bae040c': ('2bae040c-347b-401f-a646-6cd2914b3399', 'Somme des coefficients binomiaux : 2 puissance n'),
    '38fe4cd5': ('38fe4cd5-90ad-446d-a2cc-936faa2dde13', 'Arbre de deux épreuves indépendantes'),
    '3aca54e9': ('3aca54e9-28c7-4ea4-930b-30be6979549b', 'Combinaisons en situation : délégués, mains de cartes, loto, poignées de main'),
    '3ca56be0': ('3ca56be0-3e9c-48c8-9700-9549832e3697', 'Démontrer la relation de Pascal par dénombrement'),
    '3ebbca97': ('3ebbca97-653d-40d9-bec6-77ac67b3f93e', "Nombre de parties d'un ensemble"),
    '42ff780b': ('42ff780b-5f9d-449f-883e-0a61a1f5e658', 'Construire le triangle de Pascal en Python'),
    '4a1deda8': ('4a1deda8-d1a1-4222-8763-453750dc8412', '« Au moins un » : compter par le complémentaire'),
    '4dcbae71': ('4dcbae71-f935-4792-93fe-0357b18e3511', 'Coefficients binomiaux particuliers'),
    '52796a6c': ('52796a6c-7be5-49f7-a01b-489c646db95e', 'Urne numérotée : dénombrer, retrouver un effectif'),
    '67b349ab': ('67b349ab-02c1-4e06-9026-b31d918acd46', 'k-uplets (avec répétition) : n puissance k'),
    '6a9a3d5b': ('6a9a3d5b-cc46-4be3-83dd-f3e5490d2794', "Nombre de chemins d'un arbre à n niveaux"),
    '6ddd7dfc': ('6ddd7dfc-891d-4173-b33e-b52049325622', 'Deux tirages sans remise'),
    '71a12f45': ('71a12f45-f20a-483d-ae57-539128f5e4d9', 'Couples, triplets, n-uplets'),
    '74604a26': ('74604a26-fd67-45ae-bff7-1d095bea3e0c', 'Mots à deux lettres : combinaisons'),
    '7d9d9b81': ('7d9d9b81-e11f-4572-8221-21e95107112d', 'Formule des coefficients binomiaux'),
    '89d49fae': ('89d49fae-5f08-439d-a531-a0b1966dab99', 'Principe additif : « ou », sans compter deux fois'),
    '8a6e41cc': ('8a6e41cc-264c-40df-b0b7-8a47e779d40d', 'Combinaisons avec répétitions : glaces, bonbons, solutions entières'),
    '96be181c': ('96be181c-6cd4-43e9-9291-1cd526955408', 'Python : ligne du triangle de Pascal'),
    '970dab52': ('970dab52-4ded-45f7-988f-0ddf6e68c554', 'Symétrie des coefficients binomiaux'),
    '9724dc3d': ('9724dc3d-8df6-4c45-b936-439b18ed4c39', 'Réunion de deux ensembles finis'),
    'a26e6e50': ('a26e6e50-aa5b-42d0-ac68-1e24a646345c', "Cardinal d'un produit cartésien"),
    'a69dfde7': ('a69dfde7-44b7-489e-a248-be0a1e5c5117', 'Python : générer les paires et les triplets'),
    'b500b44e': ('b500b44e-af29-4a2e-a2bd-67a57ed5ab20', 'Tirages dans une urne : avec remise, sans remise, simultanés'),
    'c0b45c61': ('c0b45c61-a141-4ef5-8ec6-4a319f7bd75c', 'Nombre de mots binaires de longueur n'),
    'c3f70ab6': ('c3f70ab6-930a-4641-98e6-5eadb0a7d209', 'Probabilité par dénombrement'),
    'db8b5dc8': ('db8b5dc8-2d2d-41ed-9af5-a4f5551c6aaa', 'Un couple appartient-il à A × B ?'),
    'dd23bf2d': ('dd23bf2d-2c62-4441-9b3d-fa73c1130107', 'Permutations : ranger n objets'),
    'dd401ba7': ('dd401ba7-6837-4cf0-9e22-445b0f186a1a', 'Programmer des permutations en Python'),
    'dfb727cd': ('dfb727cd-c55b-439c-8738-0e20484369c5', "Nombre de parties d'un ensemble : 2 puissance n"),
    'e41081cc': ('e41081cc-c3ef-4881-a781-558d86142e2b', '∈, ∉, ⊂ ou ⊄ ?'),
    'e76a43eb': ('e76a43eb-2a92-4480-a596-0fe9a22fa6a4', 'Arrangements : nombre de podiums'),
    'e7db99fc': ('e7db99fc-d513-4979-8084-e1caa0279735', "L'ensemble vide"),
    'ecc7bf70': ('ecc7bf70-34d1-4ca6-8c14-bdb74b1c39e5', 'Factorielle : calculer, simplifier'),
    'ed01a843': ('ed01a843-e3ff-4383-8933-fe7593000693', 'Principe multiplicatif : produit cartésien, menus, identifiants'),
    'ef3c495c': ('ef3c495c-632b-40ec-840d-fbbf7bfc879a', 'Relation et triangle de Pascal'),
    'f796ffc0': ('f796ffc0-d9cc-496b-97a8-9e10f07e6fc8', "Quel modèle ? k-uplet, k-uplet d'éléments distincts ou combinaison"),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    1: [('A1', 1), ('A2', 1), ('A3', 1)],
    3: [('B1', 1), ('B2', 1)],
    6: [('C1', 1), ('C2', 1), ('C3', 2)],
    8: [('D1', 1), ('D2', 2), ('D3', 2)],
    10: [('E1', 1), ('E2', 1), ('E3', 1)],
    12: [('F1', 4)],
    16: [('G1', 2), ('G2', 2), ('G3', 2)],
    18: [('H1', 1), ('H2', 1), ('H3', 1)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte, jamais la démonstration)
NEUFS_PAR_BILAN = {5: ['A2', 'A3', 'B2'], 14: ['C2', 'C3', 'D2', 'D3', 'E2', 'E3'],
                   19: ['G1', 'G2', 'G3', 'H1', 'H2', 'H3']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-denombrement/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 21, len(neufs)


def item(ident, titre, q):
    return {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    if g == 'Pour aller plus loin':
        # Chaque chapitre a la sienne : le titre seul existe déjà (chapitre des Suites)
        titre = f'{COURT} · {p} · {g} · {t}'
    items = [item(*EX[id8], q) for id8, q in s['m']]
    for cle, q in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, _ = neufs[cle]
        items.append(item(ident, nom, q))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    serie = {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
             'group_name': g, 'part_name': p, 'form': forme, 'items': items}
    series.append(serie)

# Tous les neufs placés ; aucun bilan ne reprend un modèle d'une série Algorithmes ou Démonstrations
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places
interdits = {i['templateId'] for s in series if s['series_type'] in ('algorithms', 'proofs') for i in s['items']}
for s in series:
    if s['series_type'] == 'review':
        assert not interdits & {i['templateId'] for i in s['items']}, s['title']

for prep in PREPARATION:
    items = [item(*EX[id8], q) for id8, q in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': 'Compter sans tout énumérer : le dénombrement',
                            'id': '7fdfdb25-592f-4fc5-98c9-8ebc574e9f97'},
       'grade': 'T_SPE', 'niveauxAcceptes': ['T_COMP'], 'niveauxPreparation': ['2'], 'series': series}
out = W + '/scripts/series/chapitres/T_SPE-denombrement.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
