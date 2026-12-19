"""Fichier des 14 séries (+ 1 de Préparation) de « Ajouter des parts différentes : les fractions » (5e), d'après la
composition validée (2026-12-19) et le lot des 21 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-fractions-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-fractions-composition.py (id courts, quantités, neufs par clé C1…P3) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-fractions/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-fractions.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-fractions-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-fractions'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19) : le rangement de chaque groupe, et des bilans (un seul nœud par partie).
NOEUDS = {'ordre': 'de32728f-68c4-4769-89f9-185a0bd56ab6',
          'addition et soustraction': 'bd15426a-f613-44ac-a8b8-0e9ab52753d6'}
# Modèles existants retenus (prod, publiés, 2026-12-19) : id8 → (id, titre)
EX = {
    '176e619d': ('176e619d-52e2-45d5-8a9d-6b015f7a865e', 'Additionner ou soustraire'),
    '228b1620': ('228b1620-640c-4570-9c8f-2f3e960aca7d', 'Comparer deux fractions de dénominateurs multiples'),
    '259a0b26': ('259a0b26-9b36-4662-b1fb-13ffd0748ab6', 'Comparer deux fractions avec un dénominateur commun'),
    '2ff6e717': ('2ff6e717-b714-4fca-88e4-bc866736686e', "Soustraire une fraction d'un entier"),
    '514dab07': ('514dab07-b251-432f-b79a-5a0218f59010', 'Comparer deux fractions'),
    '58bbee5d': ('58bbee5d-b4b1-4d03-9fad-08ec6172a580', 'Additionner des fractions'),
    '5aa1d44c': ('5aa1d44c-074a-45d6-a03c-d4532b233b0a', 'Compléter une égalité de fractions'),
    '6818662d': ('6818662d-446f-4307-8bab-235f0247545c', 'Comparer deux fractions à 1 ou à 1/2'),
    '71ee6212': ('71ee6212-6739-4b1c-adf9-358cfda13cea', 'Additionner des fractions'),
    '7760e9be': ('7760e9be-299b-41e8-9563-95862b0a5aa5', 'Méthode : compléter une égalité de fractions'),
    '79a9aaa1': ('79a9aaa1-5b7a-44fd-b97d-fdfedfc62ffd', 'Additionner ou soustraire'),
    '7e9646e1': ('7e9646e1-c86e-4d30-b63d-2e29f8ecc298', 'Cours : vrai ou faux sur les fractions égales'),
    '7ff1ac44': ('7ff1ac44-8099-472a-b688-a331f91be9c5', 'Encadrer une fraction par deux entiers'),
    '83c835bb': ('83c835bb-5534-4b1a-afc2-2d3430622f9e', 'Ranger des fractions'),
    '8a1aa881': ('8a1aa881-6500-4a57-b3e7-5e1c053356f2', 'Méthode : quel énoncé pour un calcul de fractions'),
    'afcce2a3': ('afcce2a3-b376-412a-b0e4-d2cb52d7896e', 'Méthode : choisir comment comparer deux fractions'),
    'afebbb91': ('afebbb91-4d08-46f0-8640-77fe4e6f4e62', 'Comparer deux fractions de même dénominateur ou de même numérateur'),
    'b30d199c': ('b30d199c-28ee-4c6d-9482-d5361838c58e', 'Problèmes : ajouter ou retrancher des fractions'),
    'c6fe3cbf': ('c6fe3cbf-5591-4080-ab9d-63ce00b5cdfa', 'Compléter une égalité de fractions'),
    'c848b5a4': ('c848b5a4-e80a-4dea-a1d6-aafe90784872', 'Méthode : quel calcul pour un problème de fractions'),
    'c99be374': ('c99be374-4d52-4a9c-bcd4-03b71f45f717', 'Additionner des fractions de dénominateurs différents'),
    'ddf5d292': ('ddf5d292-d792-41d9-9136-2018e73cff9d', 'Soustraire des fractions'),
    'ded942cf': ('ded942cf-b921-4418-88c5-7b1de2f4b570', 'Cours : vrai ou faux sur la comparaison de fractions'),
    'e100ea6c': ('e100ea6c-c52e-4f35-aec5-df72768d2041', 'Soustraire des fractions'),
    'e4a21734': ('e4a21734-dca1-463a-a68e-cb78358c5abb', 'Cours : écrire des fractions égales'),
    'eae76a51': ('eae76a51-a027-46c8-825e-bd8d5d897025', 'Mettre deux fractions au même dénominateur'),
    'ec3a7e7d': ('ec3a7e7d-2461-41df-9472-72b0b2b1b4ef', 'Vrai ou faux : additionner et soustraire des fractions'),
    'ed1681f3': ('ed1681f3-0b77-45a5-b3c0-a6c0700411d0', 'Méthode : additionner ou soustraire des fractions de dénominateurs différents'),
    'fabab9f8': ('fabab9f8-943e-4be3-bdcc-bd5f5176fa12', "Méthode : soustraire une fraction d'un entier"),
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
        if q > len(variations):
            # eae76a51 ×2 sur sa variation 1 (composition validée) : deux tirages de la même variation
            print(f'  ⚠ {titre} : {q} questions sur {len(variations)} variation(s) retenue(s)')
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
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

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun titre en double
places = {cle for s in S for cle, _, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres))

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Ajouter des parts différentes : les fractions',
                            'id': '9fdd8984-fa1b-4662-93e1-5c26be7d421a'},
       'grade': '5', 'niveauxAcceptes': ['6'], 'niveauxPreparation': ['6'],
       'series': series}
out = W + '/scripts/series/chapitres/5-fractions.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
