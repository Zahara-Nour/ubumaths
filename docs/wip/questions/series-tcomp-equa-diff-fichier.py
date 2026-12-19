"""Fichier des 22 séries de « Trouver une fonction à partir de sa vitesse de variation : primitives et équations
différentielles » (Tle comp.), d'après la composition validée (2026-12-14) et la phase 0 du lot des 14 modèles neufs
(W1 à W14).

Usage : python3 docs/wip/questions/series-tcomp-equa-diff-fichier.py <worktree>
  - composition : series-tcomp-equa-diff-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (export, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/tcomp-series-equa-diff/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_COMP-equa-diff.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-equa-diff-composition')

W = sys.argv[1]
COURT = 'Term Comp'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14) : Équations différentielles > …
NOEUDS = {
    'Équations différentielles': 'aa4502ec-8825-4779-aaad-9911829c204f',
    'y′ = f': 'd6f7ed4d-66c0-477e-9037-a1b0ca7a36ec',
    'primitives : notion': 'b6a784a9-d16f-4c47-b4d8-7fe539da8a08',
    'primitives des fonctions de référence': 'dbc9c8bb-ea8f-48ae-82ae-95d4729d059a',
    'forme (v′∘u)×u′': '0482ff25-66a4-4e74-a2fc-76c192b704c9',
    'notion de solution': '77e6b717-302d-4d25-9bbd-d7a8f37d080d',
    'allure des courbes': '65b240f6-1112-4c18-a083-ba90002dee94',
    "méthode d'Euler": '82f5536e-0b7e-4a17-8fb6-d27df31a86a6',
    'y′ = ay': '58838eda-abe1-4bc2-9dca-207f19d3e176',
    'y′ = ay + b': '1756e07f-a3e1-4474-8d40-26a90f4360f6',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-14) : id8 -> (id, titre, nombre de variations)
EX = {
    '0cbbbe91': ('0cbbbe91-9898-4c47-bc12-85766ed3de9e', 'Primitive de la forme 2uu′', 2),
    '10c6d48e': ('10c6d48e-22b6-4e03-90a2-2cc25bf6dc87', 'Primitive de x ↦ 1/√x', 2),
    '11eac96b': ('11eac96b-ee1d-4a42-ac8f-1dfc48e0e7a6', "Coefficient d'une primitive de la forme u′/u", 1),
    '16974687': ('16974687-c9a6-41ca-9faa-c11c7e881a1e', 'Allure des solutions de y′ = ay', 2),
    '194a7c10': ('194a7c10-455e-4b96-b7ae-684909392fb3', 'Primitive de la forme u′/u', 2),
    '2a1413ff': ('2a1413ff-de6d-4380-912f-e8fbd977a8c9', 'Solution de y′ = ay + b vérifiant une condition initiale', 5),
    '2d480f3d': ('2d480f3d-2092-4f25-91b5-b92887f7b71b', 'Primitive de la forme u′eᵘ', 4),
    '32bb4b83': ('32bb4b83-1323-435e-b21d-4dd722321dd7', 'Solution constante de y′ = ay + b', 3),
    '3885e298': ('3885e298-197d-4813-a368-993b045e3495', "Démontrer la résolution de l'équation différentielle y′ = ay", 4),
    '399689df': ('399689df-ff37-4c72-8b83-073a6b47c124', "Cours : qu'est-ce qu'une solution d'une équation différentielle ?", 5),
    '3dbc5a7b': ('3dbc5a7b-ceea-4ab9-8922-b77ee206f329', "Deux primitives d'une même fonction diffèrent d'une constante", 4),
    '4329e837': ('4329e837-f3ca-48e9-9d4b-b1e34418fb2a', 'F est-elle une primitive de f ?', 3),
    '5439aae4': ('5439aae4-4660-42ba-9ba8-7271c4ee4fcd', "Coefficient d'une primitive de la forme 2uu′", 1),
    '5dfda1d8': ('5dfda1d8-34e6-40d1-8e3c-4d62049d9814', "Programmer la méthode d'Euler en Python", 3),
    '624bf511': ('624bf511-0830-4aa7-91cc-1d016a94df2b', 'Allure des solutions de y′ = ay + b', 2),
    '848e62ff': ('848e62ff-b404-4dba-910a-9346012bfd51', "Méthode d'Euler en Python : y′ = f et y′ = ay + b", 3),
    '968f4295': ('968f4295-08a9-44a4-8327-9087de7efd85', 'Solution de y′ = ay vérifiant une condition initiale', 6),
    '9f47bf89': ('9f47bf89-8973-4047-bf46-3e88b8700dd2', 'Primitive de x ↦ xⁿ', 3),
    'b46ed512': ('b46ed512-5233-415b-9cfa-f5f448f846d4', 'Primitive de la fonction exponentielle', 2),
    'c79a1c43': ('c79a1c43-18c6-4ea6-b729-d32819d30419', "Solutions de l'équation y′ = ay + b", 3),
    'd0930e8c': ('d0930e8c-a11b-489e-a931-0a8679cef3c6', 'Primitive de 1/x, eˣ, 1/x² ou 1/√x vérifiant une condition', 8),
    'eaf0f7f5': ('eaf0f7f5-3c73-407c-8fa7-d5233b461e3f', "Démontrer que deux primitives d'une même fonction diffèrent d'une constante", 4),
    'efb12f4b': ('efb12f4b-8f51-4e22-b6a3-2a5d977583b5', "Reconnaître une solution d'une équation différentielle", 3),
    'f01270c2': ('f01270c2-3c63-45c5-bfbb-8233154fadc6', "Coefficient d'une primitive de la forme u′eᵘ", 2),
    'fe25be0a': ('fe25be0a-db90-4052-8f4e-fffcafd763e8', "Primitive d'un polynôme vérifiant une condition", 7),
    '0433a959': ('0433a959-3bdb-4ab0-b26c-4017b5281e6f', 'Carte : dérivées de exp et de t ↦ e^(at)', 1),
    '1666b8e9': ('1666b8e9-8225-4e66-8b8c-4d5190806ed1', 'Dériver un polynôme', 4),
    '227f2c9c': ('227f2c9c-3494-412d-bf88-e9b2c48c01a6', 'Dériver une exponentielle de fonction affine', 4),
    '6c51aaaa': ('6c51aaaa-c669-456c-8f2b-abfedeab2e28', 'Cours : dérivée de t ↦ e^(at)', 3),
    '75b2aa08': ('75b2aa08-1481-4a82-9551-9d9378b3dbb8', 'Fonction de dérivée nulle', 3),
    'f22234af': ('f22234af-f725-4eb7-82c3-4566c09c40f8', 'Cours : tableau des dérivées usuelles', 1),
}
# Total par série annoncé à la composition (dans l'ordre de S), puis la Préparation
TOTAUX = [5, 7, 4, 8, 8, 1, 5, 9, 15, 6, 6, 4, 4, 4, 4, 6, 7, 4, 8, 4, 13, 10]

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tcomp-series-equa-diff/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'],
                                                bool(d.get('options', {}).get('courseCard')), len(d['variations']))
assert sorted(neufs) == sorted(COMPO.ECRIRE), sorted(neufs)
assert all(n[0] for n in neufs.values()), 'modèle neuf sans id : create-questions --publier pas encore passé'


def item(ident, titre, q, nv, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        assert all(0 <= v < nv for v in variations), (titre, variations)
        it['variations'] = variations
    else:
        assert q <= nv, (titre, q, nv)
    return it


def existant(m):
    ident, titre, nv = EX[m[0]]
    return item(ident, titre, m[1], nv, m[2] if len(m) > 2 else None)


def neuf(c, bilan):
    cle, q = c if isinstance(c, tuple) else (c, 1)
    ident, titre, carte, nv = neufs[cle]
    assert not (bilan and carte), cle
    return item(ident, titre, 1 if bilan else q, nv)


series = []
places = set()
for s in COMPO.S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    bilan = t == 'Bilan'
    items = [existant(m) for m in s['m']] + [neuf(c, bilan) for c in s['ecrire']]
    if not bilan:
        places.update(c[0] if isinstance(c, tuple) else c for c in s['ecrire'])
    titre = f'{COURT} · {p} · {t}' if bilan else f'{COURT} · {g} · {t}'
    # « Modéliser une évolution · Problèmes » existe déjà (chapitre des suites) : partie dans le titre
    if g == 'Modéliser une évolution':
        titre = f'{COURT} · {p} · {g} · {t}'
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})
for prep in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 22, len(series)
totaux = [sum(i['quantity'] for i in s['items']) for s in series]
assert totaux == TOTAUX, totaux

doc = {'modeleDeChapitre': {'titre': 'Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles',
                            'id': '2032997d-e3e6-412d-a564-581999ba2dca'},
       'grade': 'T_COMP', 'niveauxAcceptes': COMPO.NIVEAUX_ACCEPTES, 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-equa-diff.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(totaux), 'questions ->', out)
