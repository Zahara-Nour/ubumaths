"""Fichier des 18 séries (+ 3 de Préparation) de « Choisir la bonne écriture : développer et
factoriser » (3e), d'après la composition validée (2026-12-13) et la phase 0 du lot des 21 modèles
neufs.

Usage : python3 docs/wip/questions/series-3e-calcul-litteral-fichier.py <worktree>
  - composition : series-3e-calcul-litteral-composition.py (id courts, quantités, variations,
    Préparation, « Pour aller plus loin ») ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-calcul-litteral/ (id écrit par create-questions).
La série « Pour aller plus loin » (Sophie Germain) est placée en fin de partie 2, avant le bilan,
hors bilan (comme en 1re spé). Écrit scripts/series/chapitres/3-calcul-litteral.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-calcul-litteral-composition')
S, PREPARATION, PLUS_LOIN = COMPO.S, COMPO.PREPARATION, COMPO.PLUS_LOIN

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Calcul littéral': 'ce9818ba-e994-4b63-bd17-80833260506d',
    'développement': 'f5dfa3d0-00e2-48aa-97ac-f4e20559e203',
    'factorisation': '2c0359a2-edd8-4827-9dcc-b36e5de3d43f',
    'identités remarquables': 'ad32128c-7476-443e-89e3-1a9b301e9e2f',
    'variables et affectation': '151ff8c9-578e-4031-9ce9-ec65ce077e26',
}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '1703620c': ('1703620c-ceb3-48ec-bc08-de90d54086a1', 'Développer un double produit'),
    '18e2afca': ('18e2afca-3e36-4dfc-b92b-38c9a6f4bb1a', 'Développer (a + b)² et (a − b)²'),
    '32a81f6f': ('32a81f6f-2725-41b0-84e6-3d395728b30a', 'Développer'),
    '32cf5766': ('32cf5766-85eb-46c0-8885-4b6a00ee8a97', 'Développer $(a+b)(a-b)$'),
    '378f7535': ('378f7535-ea7f-44ef-98ea-bb7d9c3c105f', 'Réduire une somme'),
    '54107079': ('54107079-218f-48dd-8df4-3cb4d1f5a801', 'Développer'),
    '62528060': ('62528060-640b-4ca5-90fc-7f5ccebe08d9', 'Développer avec un tableau'),
    '77b82211': ('77b82211-31f1-43c2-a2f4-04a55efb066e', 'Réduire une somme'),
    '843c3186': ('843c3186-afc6-4ccd-83f7-beab64d3e420', "Déterminer l'opposé d'une expression"),
    '8c291e87': ('8c291e87-ce64-48e6-aae6-2405b1e17de2', 'Développer et réduire une expression'),
    '93a5f7a9': ('93a5f7a9-61f2-4553-a529-6f89c37b569c', 'Réduire un produit'),
    '962da675': ('962da675-6cde-45c9-9ba4-56d96a2be9c6', 'Plusieurs variables'),
    'a0b27395': ('a0b27395-9cd5-4b02-8118-d0c124f68e5d', 'Deux variables (tortue)'),
    'a6a6c491': ('a6a6c491-be89-4a81-8a9d-6412c2396f2d', 'Développer $(a+b)(a-b)$'),
    'b3f6aaf8': ('b3f6aaf8-12f5-4c10-a5ac-7d546963a073',
                 'Calculer mentalement avec une identité remarquable'),
    'bfbd40fc': ('bfbd40fc-0d37-4af1-9c4f-4fe5c793a74c', 'Programmes de calcul équivalents'),
    'c32ebff9': ('c32ebff9-7e10-400e-bc06-c376f6991ea8', 'Enlever les parenthèses'),
    'd7f2568a': ('d7f2568a-d8c5-44ef-9746-2a1c6e22e8f7', 'Factoriser'),
    'dac2e771': ('dac2e771-1de1-4379-82fd-0acb5af7d55c', 'Factoriser'),
    'dbab36af': ('dbab36af-697d-4734-ae52-468cca749db2', 'Plusieurs variables en blocs'),
    'dcaabf69': ('dcaabf69-d84c-4498-a0d3-4584d5972cd4', 'Factoriser avec un facteur commun'),
    'ea76da91': ('ea76da91-df3e-400f-939c-172556169e87',
                 'Calculer astucieusement avec une identité remarquable'),
    'ee9256c0': ('ee9256c0-476f-47e9-a217-8e58821ea6ec', 'Somme ou produit ?'),
    'eef988e6': ('eef988e6-95ca-4336-8b9c-2ea1afa18054',
                 'Factoriser a² + 2ab + b² et a² − 2ab + b²'),
    'ff9bb2fb': ('ff9bb2fb-9104-43af-98a8-344df090f716', 'Factoriser $a^2-b^2$'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité
NEUFS_PAR_SERIE = {
    1: [('C1', 2), ('C2', 1)],
    2: [('A1', 2)],
    3: [('C3', 1), ('C4', 2)],
    4: [('M1', 1), ('M2', 1), ('M3', 1)],
    6: [('C5', 1), ('C6', 1)],
    7: [('M4', 2), ('M5', 1)],
    10: [('C7', 1), ('C8', 2)],
    11: [('M6', 2)],
    13: [('M7', 2), ('M8', 1)],
    15: [('P1', 2), ('P2', 2)],
    17: [('G1', 2)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte, jamais un algorithme)
NEUFS_PAR_BILAN = {9: ['C1', 'C2', 'A1', 'C4', 'M1', 'M2', 'M3', 'C6', 'M4', 'M5'],
                   16: ['C8', 'M6', 'M7', 'M8', 'P1', 'P2']}
NEUFS_PLUS_LOIN = [('S1', 1)]

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-calcul-litteral/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert d['status'] == 'draft' and 'id' in d, f
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 21, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    out = []
    for e in m:
        id8, q = e[0], e[1]
        out.append(item(*EX[id8], q, e[2] if len(e) > 2 else None))
    return out


def serie(s, num=None, neufs_serie=(), neufs_bilan=()):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    if type_ == 'review':
        titre = f'{COURT} · {p} · {t}'
    elif g == 'Pour aller plus loin':
        titre = f'{COURT} · {p} · {g} · {t}'
    else:
        titre = f'{COURT} · {g or p} · {t}'
    items = items_existants(s['m'])
    for cle, q in neufs_serie:
        ident, nom, _ = neufs[cle]
        items.append(item(ident, nom, q))
    for cle in neufs_bilan:
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    return {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
            'group_name': g, 'part_name': p, 'form': forme, 'items': items}


series = []
for num, s in enumerate(S, 1):
    if s['t'] == 'Bilan' and s['p'] == PLUS_LOIN['p']:
        series.append(serie(PLUS_LOIN, neufs_serie=NEUFS_PLUS_LOIN))
    series.append(serie(s, num, NEUFS_PAR_SERIE.get(num, []), NEUFS_PAR_BILAN.get(num, [])))

# Tous les neufs placés ; chaque série sans doublon de modèle ; bilans sans algorithme
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v} | {c for c, _ in NEUFS_PLUS_LOIN}
assert places == set(neufs), set(neufs) - places
algos = {i['templateId'] for s in series if s['series_type'] == 'algorithms' for i in s['items']}
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not algos & set(ids), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items_existants(prep['m'])})

doc = {'modeleDeChapitre': {'titre': 'Choisir la bonne écriture : développer et factoriser',
                            'id': 'c2d943de-210c-49bc-9565-bb0b4ef21d4c'},
       'grade': '3', 'niveauxAcceptes': ['4', '5'], 'niveauxPreparation': ['4', '5'],
       'series': series}
out = W + '/scripts/series/chapitres/3-calcul-litteral.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
