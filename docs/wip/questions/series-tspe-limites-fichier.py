"""Fichier des 21 séries (+ 2 de Préparation) de « Décrire le comportement aux bords : les limites de fonctions »
(Tle spé), d'après la composition validée (2026-12-13) et la phase 0 du lot des 16 modèles neufs.

Usage : python3 docs/wip/questions/series-tspe-limites-fichier.py <worktree>
  - composition : series-tspe-limites-composition.py (id courts, quantités, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-limites/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-limites-de-fonctions.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-limites-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Limites de fonctions': 'e6e7e3e3-bf3c-482c-8e47-275a639b9bfe',
    'limite en un point': '9910b648-e692-4e78-a5b4-ea82bd3da38c',
    'asymptotes': '5162a5d5-6926-4aba-8c97-d534c11455d8',
    'limites usuelles': 'd4b6eedb-c034-44f3-b37e-02f203fbb228',
    'opérations': '8cb01be9-5277-4b8d-ad84-49f504a2d611',
    'formes indéterminées': '3192673a-3aa3-4d7c-a26c-4425a5fccbb9',
    'comparaison et encadrement': 'e48121fd-dc80-46d0-9735-3f01e61896a9',
    'croissances comparées': 'c1f3c530-0799-4937-9909-d54bcf8112d1',
}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '039c778c': ('039c778c-58b7-40a0-a88a-76d9ac37e206', 'Cours : limite de la fonction racine carrée'),
    '04ec9518': ('04ec9518-1d43-461c-beb0-aa38d62b6835', 'Limite en un point : dénominateur qui tend vers 0'),
    '07dc200e': ('07dc200e-4bd7-4c40-9863-92da175828c4', 'Cours : limites de la fonction inverse'),
    '0fb97bb9': ('0fb97bb9-f5fd-4c5e-b220-8d6bdb6da662', 'Croissances comparées : suites'),
    '1048e462': ('1048e462-5585-4cf1-8915-2c6d7bf95244', 'La fonction inverse'),
    '1b97da49': ('1b97da49-7eda-4b32-aa3b-21b0c07bfd90', "Conjecturer la limite en +∞ d'une fonction sur sa courbe"),
    '24b93988': ('24b93988-18d8-430d-a756-f6f3ac126649', 'Cours : limites de la fonction cube'),
    '2a86b496': ('2a86b496-aec3-4a49-a403-b6002e3cdcd4', 'Démontrer les limites de la fonction exponentielle en +∞ et en −∞'),
    '3eb2a96c': ('3eb2a96c-98d4-4b35-b06c-232339ccdbe5', 'Cours : la courbe de la fonction exponentielle'),
    '4014a007': ('4014a007-61cf-41a4-aa5d-963ebf8636c8', 'Relier les courbes de la fonction racine carrée et de la fonction carré'),
    '56ec6a7c': ('56ec6a7c-dc66-4729-bc2c-6d1ba3e41851', "Exponentielle de l'opposé"),
    '5ab2aee2': ('5ab2aee2-7891-46d8-ba09-eccc9cbefb7a', "Conjecturer la limite en −∞ d'une fonction sur sa courbe"),
    '5bf5b452': ('5bf5b452-1039-4139-aff0-ed5224050761', 'Comparaison et encadrement pour les fonctions'),
    '602bd8d7': ('602bd8d7-589e-4bf5-9b8c-40f113b5e219', 'La fonction carré'),
    '6248e597': ('6248e597-570c-4cc2-afda-4d399e9c6858', 'Branches infinies : asymptote ou branche parabolique'),
    '68166a11': ('68166a11-b481-44cc-b881-07252a6fb98f', "Signe de l'exponentielle"),
    '6d611634': ('6d611634-f7a1-4100-b931-9035ea5c0d29', "Limites usuelles d'une fonction"),
    '73da0dc4': ('73da0dc4-73f1-4859-b047-9819065fe68e', 'Cours : croissance ou décroissance exponentielle selon k'),
    '76e1ecb5': ('76e1ecb5-90c4-4e40-ae70-82145a2b66e2', 'Cours : limites de la fonction exponentielle'),
    '7844be9a': ('7844be9a-36f9-4f27-8c6a-34529c3e6523', "Limite d'une fonction : lever une forme indéterminée par le terme prépondérant"),
    '806c10f4': ('806c10f4-d04c-44c2-9af1-84a65b636aca', "Limite d'une fonction par opérations, sans forme indéterminée"),
    'a1cd5403': ('a1cd5403-c607-42d2-a49d-a73d076e1f16', 'Variations de la fonction carré'),
    'a1e540c9': ('a1e540c9-041f-4c68-9c7b-75b8c11fa950', "Limite d'une fonction par composition"),
    'a4d8dc52': ('a4d8dc52-30c4-4414-b9d7-b1a0d13f6ae9', "Asymptote parallèle à un axe : équation à partir d'une limite"),
    'ae70373c': ('ae70373c-8135-4c3b-bf17-74ca1e265c68', "Limite d'une fonction par comparaison ou encadrement"),
    'b4f3142b': ('b4f3142b-5677-490b-baa7-6f1eb524cc93', 'Asymptote oblique : équation, division, position'),
    'b97dabe1': ('b97dabe1-0c52-483e-a738-e62386d5a638', 'Croissances comparées : exponentielle et puissances'),
    'c7aa6bcf': ('c7aa6bcf-82ce-4dc4-90f9-d51105d7f42c', 'Limites en contexte : le comportement à long terme'),
    'c8571d78': ('c8571d78-ed50-4e25-b055-5acef075b591', "Démontrer la croissance comparée de xⁿ et de l'exponentielle en +∞"),
    'ca158850': ('ca158850-a018-415a-be2f-46d1bed5c3fc', 'Cours : limites de la fonction carré'),
    'd6eaa761': ('d6eaa761-e8ff-4c08-a8c8-c3de1c4bbd83', "Compléter les limites dans le tableau de variations d'une fonction homographique"),
    'e36e6b45': ('e36e6b45-7f05-45f9-bd23-824d90b21db2', "Cours : quotient, puissance et inverse d'exponentielles"),
    'ec040806': ('ec040806-37f0-45e1-9858-472a902d8f75', 'Lever une forme indéterminée avec la quantité conjuguée'),
    'f6415cb9': ('f6415cb9-d177-406d-9745-8c7f30840def', 'Opérations sur les limites : formes indéterminées'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    1: [('A1', 1), ('A2', 2)],
    3: [('B1', 1), ('B2', 2)],
    5: [('C1', 1), ('C2', 2)],
    9: [('D1', 1)],
    11: [('E1', 1)],
    13: [('F1', 3), ('F2', 2), ('F3', 2)],
    15: [('G1', 1)],
    17: [('H1', 1), ('H2', 2)],
    20: [('I1', 1), ('I2', 1)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {7: ['A2', 'B2', 'C2'], 21: ['F1', 'F2', 'F3', 'H2', 'I1', 'I2']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-limites/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 16, len(neufs)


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
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; aucun bilan ne reprend un modèle d'une série Algorithmes ou Démonstrations,
# ni de « Pour aller plus loin »
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places
interdits = {i['templateId'] for s in series
             if s['series_type'] in ('algorithms', 'proofs') or s['group_name'] == 'Pour aller plus loin'
             for i in s['items']}
for s in series:
    if s['series_type'] == 'review':
        assert not interdits & {i['templateId'] for i in s['items']}, s['title']

for prep in PREPARATION:
    items = [item(*EX[id8], q) for id8, q in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': 'Décrire le comportement aux bords : les limites de fonctions',
                            'id': 'd3215410-a01f-49f6-9202-212a62113067'},
       'grade': 'T_SPE', 'niveauxAcceptes': ['T_COMP'], 'niveauxPreparation': ['2', '1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_SPE-limites-de-fonctions.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
