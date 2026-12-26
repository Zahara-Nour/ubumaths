"""Fichier des 16 séries (+ 1 de Préparation) de « Calculer sous zéro : additionner et soustraire des relatifs » (5e),
d'après la composition validée (2026-12-19) et le lot des 21 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-relatifs-calculs-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-relatifs-calculs-composition.py (id courts, quantités, neufs par clé C1…P2) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-relatifs-calculs/ (id écrit par create-questions), ou le dossier
    donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-relatifs-calculs.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-relatifs-calculs-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-relatifs-calculs'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19)
NOEUDS = {'sommes': 'f92ee100-8145-475e-8df6-e7603fb23094',
          'différences': 'b2173033-3c0f-424f-9380-73838306bc7a',
          'sommes algébriques': '2a7e8723-a8be-4cf5-bfe3-25535d883534',
          'Relatifs : calculs': 'd56d6f94-b1b0-4924-9477-7d23bbc684ea'}
# Modèles existants retenus (prod, publiés, 2026-12-19) : id8 → (id, titre)
EX = {
    '0b491d0e': ('0b491d0e-3063-426f-91aa-847b71fa9057', 'Calculer un écart'),
    '1b866448': ('1b866448-717d-44a8-8a6e-648c4ec55a48', 'Transformer une soustraction en addition'),
    '1d41e370': ('1d41e370-b662-4c43-89c5-519495d8fd2b', 'Soustraire (cas général)'),
    '26cfe6ef': ('26cfe6ef-55b4-4284-a431-495e0f18cf30',
                 'Enlever un nombre positif à un nombre positif en dépassant $0$'),
    '31144f5f': ('31144f5f-04e1-40d3-8972-871527d5669c', 'Ajouter deux nombres négatifs'),
    '32469cec': ('32469cec-a95f-4a47-9672-870707027eba', 'Calculer une somme'),
    '347eb0d0': ('347eb0d0-4607-4fdb-8f0f-2ecc42ff40b8', 'Calculer une somme ou une différence'),
    '3c0464a3': ('3c0464a3-4904-4e0d-b1a8-60e50e3e1f82',
                 'Ajouter un nombre positif à un nombre négatif en dépassant $0$'),
    '469f1c9d': ('469f1c9d-9f38-43e7-8464-ab4af7dfb682', "Variation de température ou d'altitude"),
    '4b0b03b7': ('4b0b03b7-3b46-4531-aaca-44ab04b13d1c', 'Soustraire des nombres décimaux'),
    '5b53b1be': ('5b53b1be-f9e7-4fc1-bbeb-be84e180a4fd', 'Calculer une somme ou une différence'),
    '6661b9ae': ('6661b9ae-ece2-4d5c-8bcf-91f6825cf56f', 'Compléter une addition à trou'),
    '6a16303a': ('6a16303a-acb1-46c4-aed2-ebae62cb5c32', 'Calculer une différence'),
    '6e44d741': ('6e44d741-ec0a-49f2-8eb3-3c971c31dc11', "Déterminer le signe d'une somme"),
    '7d57fb3b': ('7d57fb3b-a050-4920-8231-e5ac609fa07d', 'Calculer une différence'),
    '7f9d7df5': ('7f9d7df5-3be5-43b2-8dac-9c37e04c7909', 'Les parenthèses sont-elles indispensables ?'),
    '8c7942e4': ('8c7942e4-b81a-4049-9e78-7e2f14d5b055', "Simplifier l'écriture"),
    'a8565b30': ('a8565b30-2fa4-46ee-aa8a-93a639c7c159',
                 "Cours : vrai ou faux sur l'addition et la soustraction de décimaux"),
    'abc5d417': ('abc5d417-7638-4048-b710-0394c4ccc42c', 'Calculer une somme algébrique'),
    'b586bdf8': ('b586bdf8-0b7b-452b-9fe5-a7f3d6da456a', 'Additionner des nombres décimaux'),
    'b896b6ce': ('b896b6ce-9cf0-430a-87ef-b242204cbc3b', 'Ajouter $2$ nombres opposés'),
    'b92b4b51': ('b92b4b51-5ad2-45d9-bd32-a83547f7cc6c', 'Additionner plusieurs nombres relatifs'),
    'd5d1f676': ('d5d1f676-561b-4cc1-acf6-8e0de532089b', 'Additionner plusieurs nombres relatifs'),
    'e5f7989a': ('e5f7989a-08db-4d8f-b208-a450001f0d53',
                 'Cours : poser une addition ou une soustraction de nombres décimaux'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 21, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    # Carte de cours (quantité 0 dans la composition) : un item, comme les cartes neuves
    return item(*EX[id8], q or 1, v[0] if v else None)


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · Bilan' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    for cle, q, _ in s['ecrire']:
        ident, nom, carte = neufs[cle]
        assert not (carte and type_ == 'review'), (cle, titre)
        items.append(item(ident, nom, 1 if carte else q))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; titres uniques
places = {cle for s in S for cle, _, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
assert len({s['title'] for s in series}) == len(series)

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Calculer sous zéro : additionner et soustraire des relatifs',
                            'id': '14fc8659-c9c9-4a82-8028-5a3627fb067c'},
       'grade': '5', 'niveauxPreparation': ['6', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/5-relatifs-calculs.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
