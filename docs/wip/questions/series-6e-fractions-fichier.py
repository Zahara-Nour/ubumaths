"""Fichier des 20 séries (+ 1 de Préparation) de « Mesurer ce qui ne tombe pas juste : les fractions » (6e),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 20 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-fractions-fichier.py <worktree>
  - composition : series-6e-fractions-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, export du 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-fractions/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-fractions.json.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-fractions-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'définition': 'b8bf2b58-e194-481e-9785-f771f46df574',
    'forme décimale': '7f7ee0a5-60a6-4cf5-ba27-7d1937be225c',
    'droite graduée': 'dca13a87-8e37-4223-a4a4-e2c30c6af45c',
    'égalité de fractions': '25eb2be0-3947-4ac6-9518-b8f988383c1f',
    'ordre': 'de32728f-68c4-4769-89f9-185a0bd56ab6',
    'Fractions : sens et écritures': 'df0b929e-ea8b-4f76-a7e3-8c19c7886184',
}
# Modèles existants retenus (prod, publiés, export du 2026-12-13)
EX = {
    '0a21fe2f': ('0a21fe2f-add6-4503-82e4-464732d2f662', "Placer une fraction sur une demi-droite graduée en 1/d"),
    '228b1620': ('228b1620-640c-4570-9c8f-2f3e960aca7d', "Comparer deux fractions de dénominateurs multiples"),
    '259a0b26': ('259a0b26-9b36-4662-b1fb-13ffd0748ab6', "Comparer deux fractions avec un dénominateur commun"),
    '36991abb': ('36991abb-b704-4c0f-9165-c5de5e18f70b', "Arrondir un quotient, arrondir π"),
    '3e683a73': ('3e683a73-0cc0-4bb9-b7ca-79204d492acb', "Lire une fraction par la définition du quotient"),
    '5077e030': ('5077e030-ab90-4660-91a7-25cb48281445', "Entier, décimal ou non décimal ?"),
    '5aa1d44c': ('5aa1d44c-074a-45d6-a03c-d4532b233b0a', "Compléter une égalité de fractions"),
    '5f9ba34d': ('5f9ba34d-e78b-46ba-b05f-1bc3eaaa1074', "Placer une fraction en passant par une fraction égale"),
    '635bbc32': ('635bbc32-6263-45c3-8c5e-4412afb69250', "Compléter une égalité de fractions"),
    '6818662d': ('6818662d-446f-4307-8bab-235f0247545c', "Comparer deux fractions à 1 ou à 1/2"),
    '6fdcdda1': ('6fdcdda1-abba-44d5-9e10-610599ff8b06', "Définition par quotient"),
    '727794bb': ('727794bb-224d-4b1c-ad69-f6b417b3b3ea', "Situer une fraction par rapport à 1/2 et à 1"),
    '7ff1ac44': ('7ff1ac44-8099-472a-b688-a331f91be9c5', "Encadrer une fraction par deux entiers"),
    '83c835bb': ('83c835bb-5534-4b1a-afc2-2d3430622f9e', "Ranger des fractions"),
    '93147367': ('93147367-804e-4f71-aa6c-f80ca249fb0a', "Déterminer la forme décimale d'une fraction"),
    'ab257a42': ('ab257a42-2c02-4823-9ae8-f2bd2c79b82b', "Déterminer la forme décimale d'une fraction"),
    'afebbb91': ('afebbb91-4d08-46f0-8640-77fe4e6f4e62', "Comparer deux fractions de même dénominateur ou de même numérateur"),
    'c360d588': ('c360d588-3e4f-4ea5-8d27-1f671fe47bcd', "Ranger des nombres mixtes"),
    'c415d81d': ('c415d81d-64be-453a-a30e-fb5625530a68', "Définition par quotient"),
    'c6fe3cbf': ('c6fe3cbf-5591-4080-ab9d-63ce00b5cdfa', "Compléter une égalité de fractions"),
    'd568cedb': ('d568cedb-6368-40f7-a149-6b7fbebd850d', "Compléter une égalité de fractions"),
    'eae76a51': ('eae76a51-a027-46c8-825e-bd8d5d897025', "Mettre deux fractions au même dénominateur"),
    '0d011693': ('0d011693-ed91-424e-b869-2947404bdd3a', "Relations entre fractions usuelles"),
    '46b9aa11': ('46b9aa11-a3c5-4645-9389-1379b6e3e9c5', "Quelle fraction de la figure est coloriée ?"),
    '702af2f7': ('702af2f7-e1d9-4fe6-99a8-887377fe9a70', "Lire et écrire une fraction"),
    '826f6971': ('826f6971-55de-4afb-8085-16e1dc1061a4', "Placer une fraction sur une demi-droite graduée"),
    'bd735bc4': ('bd735bc4-39d6-4942-92c9-e1969072085e', "Lire et écrire une fraction décimale"),
    'c0eef6ff': ('c0eef6ff-148b-4409-a1d6-b5a495d05e31', "Placer un entier plus une fraction sur une demi-droite"),
    'daf8a942': ('daf8a942-0e2c-4aed-accb-d3282628154d', "Repérer un point par un entier et une fraction"),
    'dd7db98e': ('dd7db98e-2c46-4b1f-9501-edfa5b161ac1', "Déterminer la forme décimale d'une fraction"),
    'de02429a': ('de02429a-2035-472f-bf29-5c80c431af90', "Repérer un point par une fraction"),
}
# Bilans (numéro de série, depuis 1) : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {11: ['C2', 'M1', 'M2', 'P1', 'C4', 'M3', 'M4', 'C5', 'M5', 'A1'],
                   20: ['C7', 'M6', 'C9', 'M7', 'M8', 'M9']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-fractions/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 20, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q, v[0] if v else None)


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    assert (type_ == 'review') == (num in NEUFS_PAR_BILAN), num
    items = [existant(m) for m in s['m']]
    # Neufs de la série : clé et quantité (« tirés ×N » de la composition ; une carte ×1)
    for ligne in s['ecrire']:
        cle = ligne.split('.')[0]
        q = re.search(r'×(\d)', ligne)
        ident, nom, carte = neufs[cle]
        assert carte == (q is None), cle
        items.append(item(ident, nom, int(q.group(1)) if q else 1))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; CM2 hors bilans
places = {l.split('.')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not {EX[k][0] for k in ('46b9aa11', 'de02429a', '0d011693', 'dd7db98e')} & set(ids), s['title']

for prep in PREPARATION:
    items = [existant(m) for m in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': 'Mesurer ce qui ne tombe pas juste : les fractions',
                            'id': '7ee146b4-a51b-4436-8032-e03871d7ac9d'},
       'grade': '6', 'niveauxPreparation': ['CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-fractions.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
