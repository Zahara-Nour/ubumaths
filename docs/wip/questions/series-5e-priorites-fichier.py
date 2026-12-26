"""Fichier des 19 séries (+ 1 de Préparation) de « Calculer dans le bon ordre : les priorités opératoires » (5e),
d'après la composition validée (2026-12-18) et le lot des 17 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-priorites-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-priorites-composition.py (id courts, quantités, neufs par clé C1…A3) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-18), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-priorites/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-priorites-operatoires.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-priorites-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-priorites'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-18)
NOEUDS = {'Entiers : priorités opératoires': 'f140657a-524a-4506-8df5-302a9fc2d540',
          "écriture d'une expression": 'e1e716d6-61d1-4a9e-b9c4-607469463883',
          'distributivité': 'f0fdc54e-1f65-4d99-8068-e02e1c316b1d',
          'division': 'c1a01819-c975-42ac-b756-2d427c826be9',
          'Décimaux : calculs': '83a0aeef-1abe-444e-b386-846a49017d1e',
          'Variables et instructions': '506c3771-9751-41eb-9608-6a318fc7c280'}
# Modèles existants retenus (prod, publiés, 2026-12-18) : id8 → (id, titre)
EX = {
    '8e571049': ('8e571049-5485-4812-bdbd-3ae0b2b0942b', 'Enchaîner des opérations'),
    '5007877e': ('5007877e-3abe-4cbf-ba69-0d48e78b31b3', 'Enchaîner des opérations'),
    '2250fe9f': ('2250fe9f-4b62-4492-9cf2-1e16e66a710d', 'Calculer une expression sans parenthèses'),
    '7d004582': ('7d004582-6216-4a5b-845a-ebb96c424fc9', 'Calculer une expression sans parenthèses'),
    'e5cf940b': ('e5cf940b-0b97-41ba-8667-839c44c3e029', 'Calculer une expression sans parenthèses'),
    '2f1657b0': ('2f1657b0-0ccd-4f68-93b5-0c6256a0e6e6', 'Nommer un calcul'),
    '8df8ba2b': ('8df8ba2b-a492-47be-a5a4-e1da13f4eba7', 'Termes et facteurs'),
    '25c02016': ('25c02016-377f-434a-9b05-c6539c902c96', "Nommer un enchaînement d'opérations"),
    'c7fc49c4': ('c7fc49c4-1778-415a-b036-42180236ff48', "Traduire une succession d'opérations"),
    '091c2784': ('091c2784-a53e-4535-9a26-f5fdb9703ab9', 'Traduire un programme de calcul'),
    '78feafed': ('78feafed-650f-44e0-a2c3-1e677809722b', 'Traduire une phrase en expression mathématique'),
    'd9811133': ('d9811133-1a11-4fc8-86f7-cc391654a463', 'Traduire un problème en une seule expression'),
    '053391dc': ('053391dc-f050-4e0a-afe0-9e5f8071035e', 'Utiliser la distributivité'),
    '98c41bde': ('98c41bde-bb56-4569-88ec-76f09f21e783', 'Utiliser la distributivité'),
    'a869c2c1': ('a869c2c1-cd5a-432a-927c-565495c3c872', 'Utiliser la distributivité'),
    '2de1b93d': ('2de1b93d-925e-40f7-a074-f8d7de584d04', 'Factoriser'),
    '294c4316': ('294c4316-d2c9-4894-9c3c-c2b24fdffc99', 'Trouver un facteur commun'),
    '49e31496': ('49e31496-47be-4f0c-b462-3b65a8f26f42', 'Calculer un quotient'),
    '9c7978da': ('9c7978da-6bf9-4ff6-b117-f26733bda9f0', 'Calculer un quotient'),
    'ab4cf356': ('ab4cf356-c5f9-47fb-a0d6-9f11b41ec81e', "Choisir l'opération"),
    'eb5ecee6': ('eb5ecee6-0008-40c6-826a-c5948ebce59f', "Contrôler la vraisemblance d'un résultat"),
    '60ad8893': ('60ad8893-00b7-4f6e-aee9-fc255709c509', 'Quelles informations servent ?'),
    'c241cf63': ('c241cf63-6aac-48dd-8ff7-73fb82212d6b', 'Problèmes à deux opérations'),
    '2aae946c': ('2aae946c-e511-40e9-8a15-59967181590b', 'Problèmes avec des données inutiles'),
    '55615796': ('55615796-d445-4f2d-8cdf-aec271a303f1', "Prévoir la valeur d'une expression"),
    '5768bed7': ('5768bed7-0b51-4b6c-84e6-23a7d0042cc9', 'Séquencer des instructions (tortue)'),
    'e0f6b04e': ('e0f6b04e-2969-4aaa-aa5c-8f8d2b2b637f', 'Calculer une expression avec parenthèses'),
    '6ca011c9': ('6ca011c9-7384-4561-9aa1-d991575c569c', 'Calculer une expression avec parenthèses'),
    '26d4c7c5': ('26d4c7c5-2025-417a-9cbb-c98b7217158a', 'Utiliser la distributivité'),
    'bf774c82': ('bf774c82-c2cb-496f-9305-d5da7b3ffe10', 'Utiliser la distributivité'),
    '571ca739': ('571ca739-e3be-47de-b431-e888a9e46f18', 'Calculer un produit'),
    '26aceb03': ('26aceb03-fb1c-4088-9bf3-f4754fc2d1aa', 'Diviser un décimal par un entier'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 17, len(neufs)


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

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {cle for s in S for cle, _, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Calculer dans le bon ordre : les priorités opératoires',
                            'id': '408d79e6-9957-4925-9077-c3815ef8d912'},
       'grade': '5', 'niveauxAcceptes': ['4'], 'niveauxPreparation': ['6'],
       'series': series}
out = W + '/scripts/series/chapitres/5-priorites-operatoires.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
