"""Fichier des 21 séries de « Récurrence et limites de suites » (Tle spé), d'après la composition validée
(2026-12-12) et la phase 0 du lot des 24 modèles neufs.

Usage : python3 docs/wip/questions/series-tspe-suites-fichier.py <worktree>
  - composition : series-tspe-suites-composition.py (id courts, quantités) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-12), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-suites/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-suites.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
S = import_module('series-tspe-suites-composition').S

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan 1': ('review', 'interactive'), 'Bilan 2': ('review', 'interactive'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-12) ; « définition », « opérations »… : ceux de « Limites de suites »
NOEUDS = {
    "structure d'une récurrence": '008029cb-f064-42a3-b10e-6d3f9f05f000',
    'définition': '2ba0557b-7f27-484b-b83a-d1a9f5152000',
    'opérations': '6f113931-e786-4fc6-b4e6-89a0feed19e8',
    'suites géométriques': '012c4882-0827-4056-a55a-747aec68ad16',
    'comparaison et encadrement': 'ba3205ae-97dc-4c6c-abef-189e283a124a',
    'convergence monotone': 'd86c81aa-42e8-40a7-9e89-1de80aff78a9',
    'Limites de suites': '3355b3a5-d66a-4409-b02b-21db0e0ddb31',
}
# Modèles existants retenus (prod, publiés, 2026-12-12)
EX = {
    '07bce646': ('07bce646-6a88-4b7c-aaf6-fe07ffa63ed6', 'Opérations sur les limites'),
    '0a9babf6': ('0a9babf6-665e-43d9-b07d-fe6306f2a592', "Démontrer qu'une suite minorée par une suite qui tend vers +∞ tend vers +∞"),
    '1b7b322a': ('1b7b322a-18b5-4cd4-a939-883a20403b21', "Démontrer qu'une suite croissante non majorée tend vers +∞"),
    '1ebd1c86': ('1ebd1c86-7970-49c9-a373-74ba4d71d9ec', 'Limite de a × qⁿ + b, raison positive'),
    '22d00398': ('22d00398-796e-4cf7-9a84-065eb509c72d', 'Cours : limite de qⁿ, raison positive'),
    '261a1341': ('261a1341-a1bf-4469-8e81-d2249b4645d3', "Suite récurrente linéaire d'ordre 2 : termes, forme explicite"),
    '2b29942c': ('2b29942c-0947-47cd-9a4d-77e43d34bb58', 'Théorème des gendarmes'),
    '2bf6edc7': ('2bf6edc7-e12f-450e-951c-cbf2b20b1e19', 'Suite monotone et bornée : que peut-on conclure ?'),
    '3d7d1d25': ('3d7d1d25-98eb-47c1-9841-299b2d6666ae', "Limites usuelles d'une suite"),
    '4981126a': ('4981126a-1c72-44a3-913b-5c3c5698c2b1', 'Programmer un seuil pour une suite convergente en Python'),
    '5063e393': ('5063e393-f45e-4701-afa7-fbccbfb2f070', 'Suite croissante non majorée : limite'),
    '535f9f8e': ('535f9f8e-989d-4b76-9934-7c180c69269b', "Démontrer une forme explicite par récurrence : l'hérédité"),
    '5dea92fa': ('5dea92fa-8672-48c8-b7e7-9623103d22e5', 'Suites adjacentes : définition, propriété, limite commune'),
    '618d795c': ('618d795c-5f19-49ba-be65-9a9ecd491e70', 'Raisonnement par récurrence : hypothèse, hérédité, initialisation'),
    '651907b3': ('651907b3-cb88-498f-92a1-d782b0a3fa1d', 'Évolution en pourcentage avec apport constant'),
    '7063979e': ('7063979e-b3b5-4b12-8ff9-e6df2c05b23c', 'Limite infinie par comparaison : minoration, majoration'),
    '708f8a08': ('708f8a08-31c0-49f2-85f9-8f9b8a2b4a44', "Limite d'une somme de termes d'une suite géométrique"),
    '747d627a': ('747d627a-54ed-45f3-9ac3-d10b1d68e2a0', 'Théorèmes de comparaison pour les suites'),
    '7830c983': ('7830c983-43e8-4dd5-a2ac-b4a258bbbdaf', "Sens de variation d'une suite arithmético-géométrique"),
    '81ff485d': ('81ff485d-b40a-4778-bb95-43c3c17818f2', 'Suite arithmético-géométrique : solution constante et limite'),
    '87044276': ('87044276-1eac-49b9-9b39-96b38b540e08', 'Démontrer la convergence de la méthode de Héron'),
    '9105f61f': ('9105f61f-6c17-4131-b75e-3f77a2e4e8e2', 'Cours : limite de 1 + q + … + qⁿ, raison entre 0 et 1'),
    '94e4d691': ('94e4d691-ad7e-4e7a-9130-acb805864764', "Limite d'une suite par opérations, sans forme indéterminée"),
    '96b59ee9': ('96b59ee9-3309-491f-b334-ba6083cbc793', "Calculer des valeurs approchées de e, du nombre d'or et de ln 2 en Python"),
    '98ba277c': ('98ba277c-b99f-4e3f-b33c-8138755eb917', 'Limite par encadrement : théorème des gendarmes'),
    '9ca26a84': ('9ca26a84-84e2-4beb-9ff9-8824b4c12776', "Démontrer la limite de qⁿ pour q > 1 avec l'inégalité de Bernoulli"),
    '9f14d672': ('9f14d672-e460-4161-a9bf-da2b06f734f3', 'Suite arithmético-géométrique : expression de uₙ en fonction de n'),
    'aa3cb8e7': ('aa3cb8e7-1f20-4dd1-b93d-caaca88c6682', "Seuil d'une suite récurrente en Python"),
    'ab0f98c4': ('ab0f98c4-e01e-4b9b-8bb9-fd38c1c374cc', 'Limite par encadrement avec cos n ou sin n'),
    'b408ace2': ('b408ace2-e2d6-401f-a1ba-bc65977cb53d', 'Vrai ou faux : propriétés des suites'),
    'b59fe450': ('b59fe450-e57a-4dfc-8aa7-29337b3fa28f', 'Suite majorée, minorée ou bornée'),
    'b7fd4743': ('b7fd4743-790e-4f7b-903b-93dc50ae96d2', "Valeurs approchées de √2, du nombre d'or et de e en Python"),
    'c0f49b76': ('c0f49b76-fe50-44cf-80b6-3ee8ee5ab9f5', 'Définition de la limite : un rang à partir duquel tous les termes conviennent'),
    'c611f92b': ('c611f92b-490e-468f-935a-06ec654fb3de', "Limite d'une suite : lever une forme indéterminée"),
    'd1aee0b9': ('d1aee0b9-ccca-4e3b-bbeb-80d4fff6f53d', 'Récurrence sur une suite définie par une fonction croissante'),
    'ddaa7529': ('ddaa7529-61c0-48cf-93d0-9bd97b88cb2a', 'Définition de la convergence : un rang à partir duquel tous les termes conviennent'),
    'df02afc2': ('df02afc2-a3a5-4a11-92aa-6c7880b4952a', 'Limite de la somme 1 + q + … + qⁿ quand q ⩾ 2 ou q ⩽ −1'),
    'ea9d2de8': ('ea9d2de8-70df-4481-a658-d319702d57ab', 'Limite de qⁿ pour une raison négative'),
    'edb636bf': ('edb636bf-514e-4d8e-9893-5edb655f2c44', 'Suite tendant vers −∞ : un rang à partir duquel tous les termes conviennent'),
    'f64ab8f3': ('f64ab8f3-1caf-4c8a-b337-07ddbfd4dac2', 'Méthode de Newton : calculer des itérés à la main'),
    'f8b8ca36': ('f8b8ca36-6b92-44f9-b988-dee01ff5f225', 'Passage à la limite dans une inégalité'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    1: [('A1', 1), ('A2', 1), ('A3', 1)],
    2: [('B1', 2), ('B2', 2), ('B3', 2)],
    3: [('C1', 1), ('C2', 1)],
    5: [('D1', 1), ('D2', 1), ('D3', 1), ('D4', 1), ('D5', 1)],
    7: [('E1', 1)],
    9: [('F1', 1), ('F2', 1)],
    11: [('G1', 1)],
    13: [('H1', 1)],
    14: [('I1', 1)],
    15: [('J1', 3), ('J2', 1), ('J3', 2)],
    18: [('K1', 1), ('K2', 1)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {4: ['A2', 'A3', 'B1', 'B2', 'B3', 'C1', 'C2'], 19: ['D3', 'D4', 'D5', 'F2'],
                   20: ['I1', 'J1', 'J2', 'J3', 'K1', 'K2']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-suites/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 24, len(neufs)


def item(ident, titre, q):
    return {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [item(*EX[id8], q) for id8, q in s['m']]
    for cle, q in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, _ = neufs[cle]
        items.append(item(ident, nom, q))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    serie = {'title': titre, 'series_type': type_}
    if r:
        serie['notion'], serie['notion_node_id'] = r, NOEUDS[r]
    else:
        serie['notion_node_id'] = None
    serie.update({'group_name': g, 'part_name': p, 'form': forme, 'items': items})
    series.append(serie)

# Tous les neufs placés
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places

doc = {'modeleDeChapitre': {'titre': "Prouver pas à pas, prédire à l'infini : récurrence et limites de suites",
                            'id': 'fa176f0d-28a1-41d5-afbb-7d201e75b371'},
       'grade': 'T_SPE', 'niveauxAcceptes': ['T_COMP'], 'series': series}
out = W + '/scripts/series/chapitres/T_SPE-suites.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
