"""Fichier des 24 séries (+ 1 de Préparation) de « Calculer une part : fractions et pourcentages » (6e), d'après la
composition validée (2026-12-14) et la phase 0 du lot des 24 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-pourcentages-fichier.py <worktree>
  - composition : series-6e-pourcentages-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-pourcentages/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-fractions-et-pourcentages.json.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-pourcentages-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {"fraction d'une quantité": '30897b1d-e910-4196-8cf0-408d71ea0315',
          'multiplication': 'ba8077bb-4aa8-473e-ae4f-c4a38b2a32ca',
          'addition et soustraction': 'bd15426a-f613-44ac-a8b8-0e9ab52753d6',
          'Fractions : calculs': '20b2daba-a64f-4020-96a7-8b13cad55139',
          'définition': 'eca7dd32-3471-4e94-9ffa-3e9c6aa12d55',
          'forme fractionnaire': '1756bff9-41ce-4a0c-9bb4-4f4d40b86675',
          'calculs de pourcentages': 'a013145c-68ee-4c45-aba0-2fa403973841',
          'Pourcentages': '3a5aebf2-a60c-4c61-8eff-5e692e19ccea'}
# Tous les groupes de la composition sont nommés
TITRE_GROUPE = {}
# Modèles existants retenus (prod, publiés, 2026-12-14)
EX = {
    '000368e1': ('000368e1-cc26-4b75-a3f3-cc619c02f940', 'Déterminer une forme fractionnaire'),
    '0be55013': ('0be55013-6c7d-447b-98f4-bdfa574ad506', "Calculer une fraction d'une quantité"),
    '0e4284e3': ('0e4284e3-1275-4758-aeba-5194a6b406ba', "Calculer le pourcentage d'une quantité"),
    '1170d061': ('1170d061-247a-4a72-b6ab-7014b2d81cbf', 'Additionner des fractions de dénominateurs multiples'),
    '13ccf7b1': ('13ccf7b1-adb2-4343-84b4-137d0e0ab22d', 'Additionner des fractions de même dénominateur'),
    '2ff6e717': ('2ff6e717-b714-4fca-88e4-bc866736686e', "Soustraire une fraction d'un entier"),
    '35754c24': ('35754c24-2abf-4c9b-bebd-17b889f33d80', 'Exprimer une proportion en pourcentage (tout diviseur de 100)'),
    '378aa770': ('378aa770-4d92-4c21-aa2f-05d8f9cc4fb4', 'Multiplier une fraction par un entier'),
    '53045ec4': ('53045ec4-7d7d-4e66-8f5d-5829c52431e4', "Échanger les facteurs d'un produit"),
    '58bbee5d': ('58bbee5d-b4b1-4d03-9fad-08ec6172a580', 'Additionner des fractions'),
    '5af91ef2': ('5af91ef2-4aa4-4268-8ea6-501447b01082', "Multiplier une fraction par un entier en simplifiant d'abord"),
    '5c8a6da6': ('5c8a6da6-f99b-4d61-94cc-7147605ec7c6', 'Exprimer une proportion en pourcentage (tout multiple de 100)'),
    '5cd25c2b': ('5cd25c2b-1def-492c-a81f-998255ea4f1d', 'Problèmes de fractions'),
    '5d7726eb': ('5d7726eb-edd4-4ae0-891a-3069d4694d06', "Définition d'un pourcentage"),
    '62590cd3': ('62590cd3-c811-4acc-9b0d-0ff9e19c4c55', "Définition d'un pourcentage"),
    '625ef069': ('625ef069-3001-497b-b373-fd32df017044', "Calculer le pourcentage d'une quantité"),
    '75b46e1c': ('75b46e1c-a819-40c0-9774-69b64ec45719', "Calculer le pourcentage d'une quantité"),
    '892540a1': ('892540a1-af39-4f66-b9b0-3d6d930f5d48', "Calculer le pourcentage d'une quantité"),
    '8fd459da': ('8fd459da-05ef-4053-a52e-5bd2f2ac1a44', "Définition d'un pourcentage"),
    '8ffdbdb1': ('8ffdbdb1-4688-47d6-89c1-f3c33e147311', "Calculer une fraction d'une quantité"),
    '9293eb9a': ('9293eb9a-8b9a-43c1-b6bf-d2f71134dd44', "Calculer une fraction d'une quantité"),
    'a14767bc': ('a14767bc-8b4f-4e07-98ae-2cdea8531a24', 'Soustraire des fractions de même dénominateur'),
    'a153437d': ('a153437d-3c06-4e4e-94ad-dd8ca5168f83', 'Nombre mixte et écriture décimale'),
    'ab9fa42c': ('ab9fa42c-a753-43df-a691-f8e037ad140c', "Calculer le pourcentage d'une quantité"),
    'c178356b': ('c178356b-4366-4d0e-ad9b-c286269f1ab4', 'Écrire un nombre en décimal, en fraction et en pourcentage'),
    'c1a83c8f': ('c1a83c8f-47ea-4253-92cd-3cc703f913c2', 'Déterminer une forme fractionnaire'),
    'c257a672': ('c257a672-73a1-41ba-8157-cba8d080ecbd', 'Multiplier une fraction par un entier'),
    'c99be374': ('c99be374-4d52-4a9c-bcd4-03b71f45f717', 'Additionner des fractions de dénominateurs différents'),
    'c9c3a8a3': ('c9c3a8a3-575a-4d8d-b278-cc22d348f274', 'Appliquer une fraction à un entier'),
    'cf85bd1b': ('cf85bd1b-725b-4195-a65b-3c53d132a55d', "Calculer une fraction d'une quantité"),
    'ddf5d292': ('ddf5d292-d792-41d9-9136-2018e73cff9d', 'Soustraire des fractions'),
    'ece43e92': ('ece43e92-c87e-4ea5-b1d1-28045635996f', 'Traduire « de » par une multiplication'),
    'ef1ed0ce': ('ef1ed0ce-f8d9-42e5-bb52-cde271ca885e', "Fraction d'une quantité"),
    'f2ffb9fd': ('f2ffb9fd-04b4-484e-afce-e05787e9e054', 'Appliquer un pourcentage en le décomposant'),
    'f9e9637c': ('f9e9637c-b62f-4758-baf4-0b28de4a5dc6', "Comprendre le sens d'un pourcentage"),
    'fc34853f': ('fc34853f-1de7-4c8a-96cb-57132357206f', "Calculer le pourcentage d'une quantité"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-pourcentages/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 24, len(neufs)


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
    if type_ == 'review':
        titre = f'{COURT} · {p} · {t}'
    else:
        g = g or TITRE_GROUPE[r]
        titre = f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    # Neufs de la série : clé et quantité (« ×N » de la composition ; une carte ×1)
    for ligne in s['ecrire']:
        cle = ligne.split('.')[0]
        q = re.search(r'×(\d)', ligne)
        ident, nom, carte = neufs[cle]
        assert carte == (q is None), cle
        items.append(item(ident, nom, int(q.group(1)) if q else 1))
    for cle in s.get('neufs', []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; tous les existants connus
places = {l.split('.')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    items = [existant(m) for m in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': 'Calculer une part : fractions et pourcentages',
                            'id': '5a022c1f-1ca8-4c19-8430-22ef04eee701'},
       'grade': '6', 'niveauxAcceptes': [], 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-fractions-et-pourcentages.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
