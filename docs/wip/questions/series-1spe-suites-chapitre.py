"""Fichier des 36 séries du chapitre Suites (1re spé), d'après la composition validée (2026-12-05).

Usage : python3 docs/wip/questions/series-1spe-suites-chapitre.py <dossier d'export de la prod>
  - composition : series-1spe-suites-composition.py (id courts, quantités) ;
  - modèles existants : export de la prod (`export-question-templates.ts`), id + titre ;
  - modèles neufs : scripts/questions/1spe-series-suites/ (id écrit par create-questions).
Écrit scripts/series/chapitres/1_SPE-suites.json.
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from importlib import import_module

S = import_module('series-1spe-suites-composition').S

EXPORT = sys.argv[1]
COURT = '1ère Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœud de chaque groupe (règle de la plus petite notion), par partie
NOEUDS = {
    ('Généralités sur les suites', 'Modes de génération'): ('Généralités sur les suites', '4c4951c2-b67d-433e-980e-cba64674d5df'),
    ('Généralités sur les suites', 'Représentation graphique'): ('représentation graphique', '320aaed2-0b03-4c5b-829e-8d85af280187'),
    ('Généralités sur les suites', 'Sens de variation'): ('sens de variation', 'a71c3140-1000-46ee-94aa-6934cf284c8c'),
    ('Généralités sur les suites', 'Notion de limite'): ('définition (Limites de suites)', '2ba0557b-7f27-484b-b83a-d1a9f5152000'),
    ('Généralités sur les suites', 'Généralités sur les suites'): ('Généralités sur les suites', '4c4951c2-b67d-433e-980e-cba64674d5df'),
    ('Généralités sur les suites', None): ('Généralités sur les suites', '4c4951c2-b67d-433e-980e-cba64674d5df'),
    ('Suites arithmétiques', 'Définition et sens de variation'): ('Suites arithmétiques', '7ed1251c-fd0a-4319-8715-aeac8e2dee22'),
    ('Suites arithmétiques', 'Terme général'): ('terme général (arithmétiques)', '51c396af-438d-4b70-9e45-0dc7ffb39549'),
    ('Suites arithmétiques', 'Somme des termes'): ('somme des termes (arithmétiques)', '3890b49e-ea75-49dd-8ecf-8a82671a79f1'),
    ('Suites arithmétiques', 'Suites arithmétiques'): ('Suites arithmétiques', '7ed1251c-fd0a-4319-8715-aeac8e2dee22'),
    ('Suites arithmétiques', None): ('Suites arithmétiques', '7ed1251c-fd0a-4319-8715-aeac8e2dee22'),
    ('Suites géométriques', 'Définition et sens de variation'): ('Suites géométriques', 'c90700c5-6111-437b-b66f-fdc76f3b1720'),
    ('Suites géométriques', 'Terme général'): ('terme général (géométriques)', 'c89e6615-e4f2-447e-baba-ac49c14dee5a'),
    ('Suites géométriques', 'Somme des termes'): ('somme des termes (géométriques)', '2adca282-538d-4779-81aa-84b368d1765f'),
    ('Suites géométriques', 'Suites géométriques'): ('Suites géométriques', 'c90700c5-6111-437b-b66f-fdc76f3b1720'),
    ('Suites géométriques', None): ('Suites géométriques', 'c90700c5-6111-437b-b66f-fdc76f3b1720'),
    ('Modéliser une évolution', 'Arithmétique ou géométrique ?'): ("Modèles d'évolution", '2e8fffa8-99c2-4048-a96a-a3311925645f'),
    ('Modéliser une évolution', 'Seuil'): ('seuil', 'a751dbea-ec1a-4e53-b0fc-14299cf28f91'),
    ('Modéliser une évolution', None): ("Modèles d'évolution", '2e8fffa8-99c2-4048-a96a-a3311925645f'),
}
# Titre court de la partie, quand le nom de groupe revient dans deux parties
DANS_LE_TITRE = {'Suites arithmétiques': 'Arithmétiques', 'Suites géométriques': 'Géométriques'}

# Modèles neufs : n° du lot (fichier 01 à 24) placés dans chaque série (n° de la composition)
NEUFS_PAR_SERIE = {2: [1, 2, 3], 6: [4], 7: [5], 8: [6], 9: [7], 10: [8], 14: [9], 16: [10, 11],
                   18: [12], 19: [13], 23: [14], 25: [15, 16], 27: [17], 28: [18], 31: [19, 20],
                   32: [21, 22, 23], 33: [24]}
# Bilans : un de chaque modèle neuf évaluable de la partie (jamais une carte)
NEUFS_PAR_BILAN = {'Généralités sur les suites': [1, 2, 3, 4, 5, 6, 8],
                   'Suites arithmétiques': [9, 11, 12, 13],
                   'Suites géométriques': [14, 16, 17, 18],
                   'Modéliser une évolution': [19, 21, 22, 23, 24]}

existants = {}
for f in glob.glob(os.path.join(EXPORT, '**', '*.json'), recursive=True):
    d = json.load(open(f, encoding='utf-8'))
    if isinstance(d, dict) and 'id' in d:
        existants[d['id'][:8]] = (d['id'], d['title'])

neufs = {}
for f in sorted(glob.glob('scripts/questions/1spe-series-suites/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[int(os.path.basename(f)[:2])] = (d['id'], d['title'], len(d['variations']))


def item(ident, titre, q):
    return {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}


series = []
for num, s in enumerate(S, 1):
    p, g, t = s['p'], s['g'], s['t']
    type_, forme = TYPES[t]
    notion, noeud = NOEUDS[(p, g)]
    if t == 'Bilan':
        titre = f'{COURT} · {p} · Bilan'
    elif p in DANS_LE_TITRE and g != p:
        titre = f'{COURT} · {DANS_LE_TITRE[p]} · {g} · {t}'
    else:
        titre = f'{COURT} · {g} · {t}'
    items = []
    for id8, q in s['m']:
        if id8 == 'B9b':
            continue  # = modèle neuf n° 11, placé ci-dessous
        ident, nom = existants[id8]
        items.append(item(ident, nom, q))
    for n in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, nv = neufs[n]
        items.append(item(ident, nom, min(nv, 3)))
    if t == 'Bilan':
        for n in NEUFS_PAR_BILAN[p]:
            ident, nom, _ = neufs[n]
            items.append(item(ident, nom, 1))
    series.append({'title': titre, 'series_type': type_, 'notion': notion, 'notion_node_id': noeud,
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

fichier = {'modeleDeChapitre': {'titre': 'Modéliser un phénomène discret : les suites',
                                'id': '8a9cb8f3-8f01-467f-ae02-67f90f3bc9e1'},
           'grade': '1_SPE', 'niveauxAcceptes': ['1_GEN'], 'series': series}
with open('scripts/series/chapitres/1_SPE-suites.json', 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions')
