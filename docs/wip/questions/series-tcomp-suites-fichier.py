"""Fichier des 23 séries de « Suivre une évolution jusqu'à l'équilibre : les suites » (Tle comp.), d'après la
composition validée (2026-12-13) et la phase 0 du lot des 18 modèles neufs.

Usage : python3 docs/wip/questions/series-tcomp-suites-fichier.py <worktree>
  - composition : series-tcomp-suites-composition.py (id courts, quantités) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/tcomp-series-suites/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_COMP-suites.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-suites-composition')
S, CARTES = COMPO.S, COMPO.CARTES

W = sys.argv[1]
COURT = 'Term Comp'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Limites de suites': '3355b3a5-d66a-4409-b02b-21db0e0ddb31',
    'définition': '2ba0557b-7f27-484b-b83a-d1a9f5152000',
    'opérations': '6f113931-e786-4fc6-b4e6-89a0feed19e8',
    'comparaison et encadrement': 'ba3205ae-97dc-4c6c-abef-189e283a124a',
    'suites géométriques': '012c4882-0827-4056-a55a-747aec68ad16',
    'Suites arithmético-géométriques': '0f7186ff-d0a9-4502-87b4-360cb31912f0',
    'Suites': 'bfe69202-e5bb-4f9b-9f5e-6ce92f176542',
    'escalier': '008e6bed-8051-4f28-af2e-bf0660c68fd5',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-13)
EX = {
    '07bce646': ('07bce646-6a88-4b7c-aaf6-fe07ffa63ed6', 'Opérations sur les limites'),
    '0b686e01': ('0b686e01-725c-448d-9e10-b295cf9b4128', "Seuil d'une suite géométrique avec un tableau de valeurs"),
    '146a7c79': ('146a7c79-ad5c-443c-85a1-c8d0014c2ad8', "Comportement d'une suite sur l'escalier"),
    '19961e67': ('19961e67-88c4-43bf-a76b-6a2af61dedf3', 'Valeur renvoyée par une fonction Python de seuil'),
    '1ebd1c86': ('1ebd1c86-7970-49c9-a373-74ba4d71d9ec', 'Limite de a × qⁿ + b, raison positive'),
    '22d00398': ('22d00398-796e-4cf7-9a84-065eb509c72d', 'Cours : limite de qⁿ, raison positive'),
    '2b29942c': ('2b29942c-0947-47cd-9a4d-77e43d34bb58', 'Théorème des gendarmes'),
    '2be2fa38': ('2be2fa38-5adf-4cf9-bbb6-a73c62ec8f46', "Évolution d'une population : interpréter une limite"),
    '37192c60': ('37192c60-bcfc-4177-945f-a47c958ed4e7', "uₙ₊₁ = f(uₙ) : construire l'escalier"),
    '37c78d5e': ('37c78d5e-347c-46ba-a70c-21d99917d75e', 'Méthode : relation de récurrence ou formule explicite ?'),
    '3fc4d098': ('3fc4d098-ee40-47b7-84c6-55c19934952c', "Programmer le calcul des termes d'une suite récurrente en Python"),
    '43f277b2': ('43f277b2-0bbd-470f-93ce-357bc913e4f6', "Cours : conjecturer une limite à partir d'une description"),
    '44196bc2': ('44196bc2-c1f7-4c66-8727-fb31d3a61dc4', 'Écrire un algorithme de seuil en Python'),
    '45da9678': ('45da9678-f16d-4168-9e19-aefcd4197edb', "De l'énoncé à l'expression de la suite"),
    '494426b8': ('494426b8-f625-45d4-bac6-972a78a3e758', "Conjecturer la limite d'une suite d'après des valeurs"),
    '4981126a': ('4981126a-1c72-44a3-913b-5c3c5698c2b1', 'Programmer un seuil pour une suite convergente en Python'),
    '4c1a5c19': ('4c1a5c19-cc93-4935-96c4-76d06092a01c', 'Valeurs approchées de √2, ln 2 et π en Python'),
    '5359e896': ('5359e896-4499-42f9-86fe-3b881bacec0b', 'Cours : énoncer les formes indéterminées'),
    '5394f049': ('5394f049-d2f5-4b46-a7e9-6e0c964c77f6', "Cours : formule du terme général d'une suite géométrique"),
    '53facec2': ('53facec2-c6a6-4d77-8880-74ca4d3d43df', 'Cours : formule de 1 + q + ⋯ + qⁿ'),
    '54a012bf': ('54a012bf-b4ca-4248-aee0-010159e1fefe', 'Méthode : modéliser une situation par une suite (étapes)'),
    '651907b3': ('651907b3-cb88-498f-92a1-d782b0a3fa1d', 'Évolution en pourcentage avec apport constant'),
    '667a3618': ('667a3618-fa5a-42bb-8541-046cf0e4ff03', "uₙ₊₁ = f(uₙ) : conjecturer la limite sur l'escalier"),
    '708f8a08': ('708f8a08-31c0-49f2-85f9-8f9b8a2b4a44', "Limite d'une somme de termes d'une suite géométrique"),
    '71cf9063': ('71cf9063-e0dc-40d1-a926-e9fe6b344848', 'Somme géométrique en situation : limite de la somme'),
    '77a5b60b': ('77a5b60b-d501-4648-b3a6-91443c2384b9', 'Tour de Hanoï'),
    '81ff485d': ('81ff485d-b40a-4778-bb95-43c3c17818f2', 'Suite arithmético-géométrique : solution constante et limite'),
    '849aabbc': ('849aabbc-4576-4644-a5c6-5b840b4dbbb9', "Conjecturer la limite d'une suite"),
    '92120570': ('92120570-1a05-4caa-a0da-5e4d3e20e897', 'Rang à partir duquel une suite dépasse une autre'),
    '94e4d691': ('94e4d691-ad7e-4e7a-9130-acb805864764', "Limite d'une suite par opérations, sans forme indéterminée"),
    '958f5f05': ('958f5f05-e87d-443c-a976-da2072563c34', "Cours : vrai ou faux sur la limite d'une suite"),
    '98ba277c': ('98ba277c-b99f-4e3f-b33c-8138755eb917', 'Limite par encadrement : théorème des gendarmes'),
    '9105f61f': ('9105f61f-6c17-4131-b75e-3f77a2e4e8e2', 'Cours : limite de 1 + q + … + qⁿ, raison entre 0 et 1'),
    '9f14d672': ('9f14d672-e460-4161-a9bf-da2b06f734f3', 'Suite arithmético-géométrique : expression de uₙ en fonction de n'),
    'aa3cb8e7': ('aa3cb8e7-1f20-4dd1-b93d-caaca88c6682', "Seuil d'une suite récurrente en Python"),
    'aeb1389d': ('aeb1389d-0805-4421-9b25-1fcb4e4f4670', 'Évolution en pourcentage et suite géométrique'),
    'b72fae4a': ('b72fae4a-f8c1-4758-a4d7-9a7523cda877', "Somme de termes consécutifs d'une suite géométrique"),
    'ba3ddc52': ('ba3ddc52-0738-40c6-8a8d-11857fd157c1', 'Suite arithmético-géométrique : la reconnaître, sa limite'),
    'ba77e306': ('ba77e306-c810-4150-98a8-c9649423c4cc', 'Cours : tend vers +∞, converge vers ℓ'),
    'bb6dedba': ('bb6dedba-e565-489b-8e19-d1aad5cd504a', 'Démontrer la limite de 1 + q + … + qⁿ quand 0 ⩽ q < 1'),
    'bd1cb5fb': ('bd1cb5fb-6761-43f8-8e3b-13032160075e', "Termes successifs d'une suite récurrente : lire un programme Python"),
    'e67b1cbd': ('e67b1cbd-3a00-4379-bb4c-5a39ddff360f', "Terme général d'une suite géométrique"),
    'e7cfe442': ('e7cfe442-6653-4f97-a74e-08b8853d3305', 'Somme des puissances successives de q'),
    'f8b8ca36': ('f8b8ca36-6b92-44f9-b988-dee01ff5f225', 'Passage à la limite dans une inégalité'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    5: [('A1', 1)],
    7: [('B1', 1), ('B2', 1), ('B3', 1)],
    9: [('C1', 3), ('C2', 1)],
    12: [('D1', 1), ('D2', 3)],
    13: [('E1', 1), ('E2', 2), ('E3', 2)],
    16: [('F1', 1), ('F2', 1), ('F3', 1)],
    18: [('G1', 1), ('G2', 2)],
    19: [('H1', 1), ('H2', 1)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte) — phase 0
NEUFS_PAR_BILAN = {11: ['B2', 'B3', 'C1', 'C2'], 17: ['D2', 'E1', 'E2', 'E3', 'F1', 'F2', 'F3'],
                   22: ['G2', 'H1', 'H2']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tcomp-series-suites/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 18, len(neufs)


def item(ident, titre, q):
    return {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}


series = []
partie_ex = []  # modèles existants des séries de la partie en cours (pour son bilan)
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    if t == 'Préparation':
        serie = {'title': f'{COURT} · Préparation · {g}', 'section': 'Préparation',
                 'items': [item(*EX[id8], q) for id8, q in s['m']]}
        series.append(serie)
        continue
    type_, forme = TYPES[t]
    if t == 'Bilan':
        # un exemplaire de chaque modèle évaluable de la partie : ni carte, ni algorithme, ni démonstration
        vus = []
        for id8, typ in partie_ex:
            if id8 not in CARTES and typ not in ('Algorithmes', 'Démonstrations') and id8 not in vus:
                vus.append(id8)
        items = [item(*EX[id8], 1) for id8 in vus]
        partie_ex = []
    else:
        items = [item(*EX[id8], q) for id8, q in s['m']]
        partie_ex += [(id8, t) for id8, _ in s['m']]
    for cle, q in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, _ = neufs[cle]
        items.append(item(ident, nom, q))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    serie = {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
             'group_name': g, 'part_name': p, 'form': forme, 'items': items}
    series.append(serie)

places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres)

doc = {'modeleDeChapitre': {'titre': "Suivre une évolution jusqu'à l'équilibre : les suites",
                            'id': '86b908f8-211e-4975-a4ed-423f13411646'},
       'grade': 'T_COMP', 'niveauxAcceptes': ['1_SPE', 'T_SPE'], 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-suites.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
