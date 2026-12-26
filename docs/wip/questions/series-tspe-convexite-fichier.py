"""Fichier des 19 séries (+ 2 de Préparation) de « Décrire la courbure d'une courbe : la convexité » (Tle spé),
d'après la composition validée (2026-12-13) et la phase 0 du lot des 16 modèles neufs.

Usage : python3 docs/wip/questions/series-tspe-convexite-fichier.py <worktree>
  - composition : series-tspe-convexite-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-convexite/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-convexite.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-convexite-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Convexité': '64989d55-dbb7-49e7-ba4a-38211c6395f0',
    'caractérisations': 'bb6041aa-f295-4b56-85d3-7a34b76cb3bd',
    'dérivée seconde': '1b4cc141-9672-44b4-bc4d-6292e0036738',
    "point d'inflexion": 'd73c91a2-355d-465e-9be4-00c84bfb0b6f',
    'inégalités de convexité': 'cf78c8e3-daa6-48e2-ab01-dc6e80c67ae0',
    'Dérivation': 'ccfd8ed9-1edf-411b-a540-f41afd66103a',
    'fonctions composées': '42dffc12-7fcf-47ff-9ddf-c027ecdcf6cb',
    'variations et extremums': '2e77d4d9-646d-495e-b379-b662f7947a4f',
}
# Modèles existants retenus (prod, publiés, 2026-12-13) : id, titre, nombre de variations
EX = {
    '02253f0a': ('02253f0a-6357-4c06-be35-4982684860e2', 'Reconnaître une courbe à partir de celle de f″', 2),
    '05387201': ('05387201-2403-409a-8ebe-5898b6e77e3c', 'Équation de la tangente à un polynôme', 2),
    '08f9ad7b': ('08f9ad7b-7885-474f-b0a1-630a8847140e', "Abscisse d'un point d'inflexion", 4),
    '12ed13ec': ('12ed13ec-d4d8-43e2-9da0-48eff48effc9', 'Convexité : position par rapport aux sécantes', 3),
    '17f64f63': ('17f64f63-9af0-48ea-96b1-a74e0bef16f4', 'Du signe de f′ au sens de variation de f', 4),
    '1a82084b': ('1a82084b-e8c8-4482-8826-8f4a4ed1619a', "Variations d'une fonction uⁿ, eᵘ ou √u", 3),
    '21840f6c': ('21840f6c-e705-4ce7-b400-af9ca3ca195b', "Reconnaître l'allure d'une courbe à partir de tableaux", 2),
    '225c8682': ('225c8682-ad81-44c1-b821-e94af0530958', 'Convexité : lecture sur la courbe de f″', 2),
    '37ce7759': ('37ce7759-c2fa-4353-a726-f0c942284053', 'Convexité : lecture sur la courbe de f', 3),
    '48a87e2f': ('48a87e2f-b91d-4504-a3b9-e3a8ef89611b', 'Vrai ou faux : dériver une composée', 3),
    '50feeefd': ('50feeefd-27d8-4b73-9e97-e3226091fb0a', 'Dérivée de eᵘ, ln u et u²', 9),
    '5ffe398a': ('5ffe398a-1f35-4681-8b47-e123e3ee03f7', "Point d'inflexion lu sur la courbe de f″", 2),
    '74d73d4e': ('74d73d4e-5e5e-431f-ad2d-786f805f4f49', "Variations d'une fonction auxiliaire ou homographique", 2),
    '74d77343': ('74d77343-34b9-4259-94c2-c9e2c473b052', 'Calculer une dérivée', 8),
    '782bf7f8': ('782bf7f8-b6af-43f2-a1d7-78089cdb9485', 'Lire les variations de f sur la courbe de f′', 4),
    '806c10f4': ('806c10f4-d04c-44c2-9af1-84a65b636aca', "Limite d'une fonction par opérations, sans forme indéterminée", 7),
    '8997f7c6': ('8997f7c6-4a99-44e0-bd03-e76c7e69c596', 'Dériver un produit', 5),
    '8b599a53': ('8b599a53-7e46-44a1-8e48-860c4d501b14', 'Dériver g(ax + b)', 3),
    '8ce83078': ('8ce83078-19e4-49fd-93a2-832136139fbc', 'Inégalité arithmético-géométrique', 4),
    '9102bbb0': ('9102bbb0-1e20-45d0-9af6-575a6a6f1f86', "Point d'inflexion lu sur la courbe de f′", 2),
    '91841156': ('91841156-6c8a-47db-9bd1-d0d317f3a5fd', 'Signe de f′(a) ou de f″(a) lu sur la courbe de f', 2),
    '98f9d4b2': ('98f9d4b2-ebdd-4ed9-81a4-deb2e5b58c07', "Point d'inflexion : lecture graphique", 2),
    '9a8bf09c': ('9a8bf09c-4d16-4612-b89d-5a0bd8af16b7', "Dérivée n-ième d'une fonction", 4),
    'a3fa892a': ('a3fa892a-6b80-4d70-857d-dbb98ffbc117', 'Calculer une dérivée seconde', 4),
    'a80a780f': ('a80a780f-bed5-404c-b5fe-db4211437ac8', "Caractérisations de la convexité et du point d'inflexion", 5),
    'aa8e1716': ('aa8e1716-c6e1-4247-8d7e-4c77ff910b5c',
                 'Démontrer que la courbe est au-dessus de ses tangentes quand f″ est positive', 4),
    'b4096cd8': ('b4096cd8-1aef-4b70-a185-b4b689258e08', 'Étude de fonction : où chercher les limites', 1),
    'bc1807a1': ('bc1807a1-400e-4645-9f22-1157addd36bc', 'Composée de deux fonctions : calculer v∘u', 3),
    'c4775a3a': ('c4775a3a-114f-41bb-a469-d29c5484dde7', 'Intervalle de convexité ou de concavité par le signe de f″', 5),
    'cfd13223': ('cfd13223-e81b-427b-8a99-f7c126b9ad19', 'Convexité et croissance de la dérivée', 4),
    'd6eaa761': ('d6eaa761-e8ff-4c08-a8c8-c3de1c4bbd83',
                 "Compléter les limites dans le tableau de variations d'une fonction homographique", 2),
    'da157de6': ('da157de6-0283-42bb-9886-a5c7c3fe3ec5', "Équation de la tangente à la courbe d'une fonction composée", 3),
    'e3e19d28': ('e3e19d28-b41b-48f3-9aaa-bc8bfeeacea7', 'Convexité : lecture sur la courbe de f′', 2),
    'e814175b': ('e814175b-95f0-4a2d-8689-e76c01ea91e6', 'Inégalité déduite de la convexité (tangente)', 7),
    'eeb72d3a': ('eeb72d3a-8a31-494a-afcf-6a6a580dfe69', 'Convexité : position par rapport aux tangentes', 5),
    'f1440b52': ('f1440b52-5a2b-4e6a-a112-7182b029d023', 'Dériver un quotient', 6),
    'f52b93c4': ('f52b93c4-ba45-4bb1-8d4f-e9f34f413f65', "Dérivée d'une composée : √u, uⁿ, cos u, sin u", 6),
    'fdbc6cb0': ('fdbc6cb0-7612-4c8a-8028-5028b16548df', 'Courbe de Lorenz et indice de Gini', 4),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    1: [('A1', 1), ('A2', 2)],
    2: [('A3', 2), ('A4', 1)],
    4: [('B1', 2)],
    7: [('C1', 1), ('C2', 2)],
    9: [('D1', 1)],
    10: [('D2', 2), ('D3', 1)],
    11: [('E1', 1), ('E2', 2)],
    14: [('F1', 1), ('F2', 1)],
    17: [('G1', 2), ('G2', 2)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {6: ['A2', 'A3', 'A4', 'B1'], 18: ['C2', 'D2', 'D3', 'E2', 'F1', 'F2', 'G1', 'G2']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-convexite/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')),
                                      len(d.get('variations', [])))
assert len(neufs) == 16, len(neufs)
assert len(S) == 19, len(S)


def item(ident, titre, q, variations=None):
    ligne = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        ligne['variations'] = variations
    return ligne


def existant(m):
    id8, q = m[0], m[1]
    variations = m[2] if len(m) > 2 else None
    ident, titre, nv = EX[id8]
    if variations:
        assert max(variations) < nv, (id8, variations)
    assert q <= (len(variations) if variations else nv), (id8, q)
    return item(ident, titre, q, variations)


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    if g == 'Pour aller plus loin':
        # Chaque chapitre a la sienne : le titre seul existe déjà (chapitre des Suites)
        titre = f'{COURT} · {p} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    for cle, q in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, _, nv = neufs[cle]
        assert q <= nv, (cle, q)
        items.append(item(ident, nom, q))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte, _ = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    assert items, titre
    serie = {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
             'part_name': p, 'form': forme, 'items': items}
    if g:
        serie['group_name'] = g
    series.append(serie)

# Tous les neufs placés ; aucun bilan ne reprend un modèle de démonstration ou de « Pour aller plus loin »
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places
interdits = {i['templateId'] for s in series
             if s['series_type'] in ('algorithms', 'proofs') or s.get('group_name') == 'Pour aller plus loin'
             for i in s['items']}
for s in series:
    if s['series_type'] == 'review':
        assert not interdits & {i['templateId'] for i in s['items']}, s['title']

for prep in PREPARATION:
    items = [existant(m) for m in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': "Décrire la courbure d'une courbe : la convexité",
                            'id': '05e90f1f-0310-4b18-b275-d3c76b8078ed'},
       'grade': 'T_SPE', 'niveauxAcceptes': ['T_COMP'], 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_SPE-convexite.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
