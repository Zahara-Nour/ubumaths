"""Fichier des 26 séries de « Trouver une fonction à partir de sa vitesse de variation : les équations
différentielles » (Tle spé), d'après la composition validée (2026-12-14) et la phase 0 du lot des 7 modèles neufs
(N1 à N7). Copié du générateur de Tle comp. (series-tcomp-equa-diff-fichier.py).

Usage : python3 docs/wip/questions/series-tspe-equa-diff-fichier.py <worktree>
  - composition : series-tspe-equa-diff-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (export, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-equa-diff/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-equa-diff.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-equa-diff-composition')

W = sys.argv[1]
COURT = 'Term Spé'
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
    'y′ = ay + f': 'ae53fc6c-6e51-42a7-be58-456b58984e02',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-14) : id8 -> (id, titre, nombre de variations)
EX = {
    '0433a959': ('0433a959-3bdb-4ab0-b26c-4017b5281e6f', 'Carte : dérivées de exp et de t ↦ e^(at)', 1),
    '08c6f887': ('08c6f887-d584-4b75-b918-7e87eb944ec2', 'Carte : solutions de y′ = ay + b', 2),
    '0cbbbe91': ('0cbbbe91-9898-4c47-bc12-85766ed3de9e', 'Primitive de la forme 2uu′', 2),
    '10c6d48e': ('10c6d48e-22b6-4e03-90a2-2cc25bf6dc87', 'Primitive de x ↦ 1/√x', 2),
    '11eac96b': ('11eac96b-ee1d-4a42-ac8f-1dfc48e0e7a6', "Coefficient d'une primitive de la forme u′/u", 1),
    '1666b8e9': ('1666b8e9-8225-4e66-8b8c-4d5190806ed1', 'Dériver un polynôme', 4),
    '16974687': ('16974687-c9a6-41ca-9faa-c11c7e881a1e', 'Allure des solutions de y′ = ay', 2),
    '194a7c10': ('194a7c10-455e-4b96-b7ae-684909392fb3', 'Primitive de la forme u′/u', 2),
    '1ba6d957': ('1ba6d957-a48f-4f78-8592-6609f0d00bee', 'Carte : primitives des fonctions de référence', 2),
    '227f2c9c': ('227f2c9c-3494-412d-bf88-e9b2c48c01a6', 'Dériver une exponentielle de fonction affine', 4),
    '233f68c0': ('233f68c0-f822-4f7b-879f-a9ccb0618ae2', "Vérifier qu'une fonction est solution : trouver le paramètre", 3),
    '23402520': ('23402520-cbc3-4d49-b6dc-999e1ff17e3c', 'Primitive de sinus et cosinus vérifiant une condition', 4),
    '25638771': ('25638771-3557-4a38-b033-d86bf4cca814', 'Cours : les solutions de y′ = ay', 3),
    '2595443d': ('2595443d-7449-4dd3-984f-ce4b94c187c1', 'Problème : modéliser une évolution par une équation différentielle', 4),
    '264b9c11': ('264b9c11-e171-4a2c-9b6e-d5151b309e99', 'Primitive de cos(ωx) et sin(ωx)', 3),
    '28a3d016': ('28a3d016-c2a3-4766-a807-3d1f1fac8aac', 'Carte : primitives des formes 2uu′, u′eᵘ, u′/u', 2),
    '2a1413ff': ('2a1413ff-de6d-4380-912f-e8fbd977a8c9', 'Solution de y′ = ay + b vérifiant une condition initiale', 5),
    '2a4f9a7d': ('2a4f9a7d-c490-4d87-bcd1-6cc51bbe5f23', 'Cours : primitives, vrai ou faux', 4),
    '2d480f3d': ('2d480f3d-2092-4f25-91b5-b92887f7b71b', 'Primitive de la forme u′eᵘ', 4),
    '31789847': ('31789847-27f2-403f-92ee-cc5d25de4603', 'Primitive de la fonction sinus', 2),
    '31defbfe': ('31defbfe-6b65-4b30-9c42-f60eab110f23', "Existence de primitives d'une fonction continue", 2),
    '325e984a': ('325e984a-44e9-4f5d-866b-162f07877b83', "Méthode : quel type d'équation différentielle, quelle démarche ?", 4),
    '32bb4b83': ('32bb4b83-1323-435e-b21d-4dd722321dd7', 'Solution constante de y′ = ay + b', 3),
    '3885e298': ('3885e298-197d-4813-a368-993b045e3495', "Démontrer la résolution de l'équation différentielle y′ = ay", 4),
    '399689df': ('399689df-ff37-4c72-8b83-073a6b47c124', "Cours : qu'est-ce qu'une solution d'une équation différentielle ?", 5),
    '3dbc5a7b': ('3dbc5a7b-ceea-4ab9-8922-b77ee206f329', "Deux primitives d'une même fonction diffèrent d'une constante", 4),
    '4329e837': ('4329e837-f3ca-48e9-9d4b-b1e34418fb2a', 'F est-elle une primitive de f ?', 3),
    '5439aae4': ('5439aae4-4660-42ba-9ba8-7271c4ee4fcd', "Coefficient d'une primitive de la forme 2uu′", 1),
    '5dfda1d8': ('5dfda1d8-34e6-40d1-8e3c-4d62049d9814', "Programmer la méthode d'Euler en Python", 3),
    '624bf511': ('624bf511-0830-4aa7-91cc-1d016a94df2b', 'Allure des solutions de y′ = ay + b', 2),
    '6c51aaaa': ('6c51aaaa-c669-456c-8f2b-abfedeab2e28', 'Cours : dérivée de t ↦ e^(at)', 3),
    '75b2aa08': ('75b2aa08-1481-4a82-9551-9d9378b3dbb8', 'Fonction de dérivée nulle', 3),
    '7acb2bab': ('7acb2bab-15f3-4fbe-b97c-c6042c880a8b', 'Carte : équation différentielle et solution', 2),
    '848e62ff': ('848e62ff-b404-4dba-910a-9346012bfd51', "Méthode d'Euler en Python : y′ = f et y′ = ay + b", 3),
    '90ddb100': ('90ddb100-bd29-43fe-a84c-aa3695c36326', 'Autres équations différentielles, équation logistique', 4),
    '91ec014d': ('91ec014d-7be8-410e-8973-d73c99b5692f', 'Méthode : résoudre y′ = ay + b avec une condition initiale, étapes', 2),
    '968f4295': ('968f4295-08a9-44a4-8327-9087de7efd85', 'Solution de y′ = ay vérifiant une condition initiale', 6),
    '9a165e2a': ('9a165e2a-e0e5-447a-9983-98cef0961d71', 'Méthode : quelle forme reconnaître pour une primitive ?', 5),
    '9f47bf89': ('9f47bf89-8973-4047-bf46-3e88b8700dd2', 'Primitive de x ↦ xⁿ', 3),
    'a422a3b9': ('a422a3b9-3c85-4d84-ab7b-e44cb5261496', "Méthode d'Euler à la main : deux pas", 2),
    'b46ed512': ('b46ed512-5233-415b-9cfa-f5f448f846d4', 'Primitive de la fonction exponentielle', 2),
    'b822359e': ('b822359e-6a1c-418b-b991-95b46a5c5b17', "Résoudre l'équation y′ = f", 2),
    'c79a1c43': ('c79a1c43-18c6-4ea6-b729-d32819d30419', "Solutions de l'équation y′ = ay + b", 3),
    'd0930e8c': ('d0930e8c-a11b-489e-a931-0a8679cef3c6', 'Primitive de 1/x, eˣ, 1/x² ou 1/√x vérifiant une condition', 8),
    'd8e0a5e0': ('d8e0a5e0-d35f-4f65-a73e-27c90b8fd581', 'Carte : solutions de y′ = ay', 2),
    'e002fdd3': ('e002fdd3-82b9-41a2-80a8-439f26ff167a', 'Primitive de la fonction cosinus', 2),
    'e02fb162': ('e02fb162-ca4e-417c-ae37-e39a3798f16c', "Solution de y′ = ay + f à partir d'une solution particulière", 2),
    'e332140f': ('e332140f-28aa-4069-bbc2-88ee18c81ea0', "Coefficient d'une primitive de la forme (v′∘u)×u′", 4),
    'e6f2aed3': ('e6f2aed3-617a-445f-9ce0-9aa2690f236f', 'Lien entre une fonction et ses primitives', 2),
    'eaf0f7f5': ('eaf0f7f5-3c73-407c-8fa7-d5233b461e3f', "Démontrer que deux primitives d'une même fonction diffèrent d'une constante", 4),
    'ef817d24': ('ef817d24-8b34-4c11-9f9b-6222dd66a5a0', "Carte : primitive d'une fonction", 2),
    'efb12f4b': ('efb12f4b-8f51-4e22-b6a3-2a5d977583b5', "Reconnaître une solution d'une équation différentielle", 3),
    'f01270c2': ('f01270c2-3c63-45c5-bfbb-8233154fadc6', "Coefficient d'une primitive de la forme u′eᵘ", 2),
    'f22234af': ('f22234af-f725-4eb7-82c3-4566c09c40f8', 'Cours : tableau des dérivées usuelles', 1),
    'fe25be0a': ('fe25be0a-db90-4052-8f4e-fffcafd763e8', "Primitive d'un polynôme vérifiant une condition", 7),
}
# Total par série annoncé à la composition (dans l'ordre de S), puis la Préparation
TOTAUX = [7, 11, 4, 11, 10, 2, 8, 12, 24, 6, 6, 4, 4, 4, 4, 6, 7, 4, 3, 5, 4, 8, 4, 4, 17, 10]

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-equa-diff/*.json')):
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
    # « Pour aller plus loin · Problèmes » existe déjà dans d'autres chapitres du niveau : partie dans le titre
    if g == 'Pour aller plus loin':
        titre = f'{COURT} · {p} · {g} · {t}'
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})
for prep in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 26, len(series)
totaux = [sum(i['quantity'] for i in s['items']) for s in series]
assert totaux == TOTAUX, totaux

doc = {'modeleDeChapitre': {'titre': 'Trouver une fonction à partir de sa vitesse de variation : les équations différentielles',
                            'id': '31099b4b-89cc-4bb6-af7d-657a3c614333'},
       'grade': 'T_SPE', 'niveauxAcceptes': COMPO.NIVEAUX_ACCEPTES, 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_SPE-equa-diff.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(totaux), 'questions ->', out)
