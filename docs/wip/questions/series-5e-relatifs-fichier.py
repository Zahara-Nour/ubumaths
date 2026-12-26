"""Fichier des 15 séries (+ 1 de Préparation) de « Aller sous zéro : les nombres relatifs » (5e),
d'après la composition validée (2026-12-18) et le lot des 17 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-relatifs-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-relatifs-composition.py (id courts, quantités, neufs par clé C1…P2) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-18), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-relatifs/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-nombres-relatifs.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-relatifs-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-relatifs'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-18)
NOEUDS = {'définition': '1d272a38-b800-463d-b14a-0967dc35bfa0',
          'Relatifs : sens et écritures': 'a365eb71-f060-4094-a0cb-19ef20f48a0d',
          'droite graduée': 'd73e6ca0-25cb-400b-95d9-9f1fc1e97520',
          'ordre': '90a9e724-48cc-41b4-b229-5c773574d2f3',
          'coordonnées dans le plan': 'd53dce13-7a03-4878-9db2-bea96f7e197d'}
# Modèles existants retenus (prod, publiés, 2026-12-18) : id8 → (id, titre)
EX = {
    'fc8fb430': ('fc8fb430-1510-4984-9cfd-56448de8793a', 'Positif, négatif, strictement ?'),
    '0f182533': ('0f182533-6669-43f5-b5d8-3ce9955e9dee', "Trouver l'opposé d'un nombre"),
    '3b9d3ec2': ('3b9d3ec2-502e-4443-b03d-6a098a97dd41', "Donner la valeur absolue d'un nombre"),
    'f7f22023': ('f7f22023-19cd-4745-aa96-8a3c930cde0f', 'Une soustraction enfin possible'),
    '756bdbb7': ('756bdbb7-edaa-4263-bd19-493620183371', 'Nombre négatif défini par une soustraction'),
    'c52836ad': ('c52836ad-e754-4523-9a3e-04cb5822aefd', 'Traduire une situation par un nombre relatif'),
    '2f1302fe': ('2f1302fe-9caf-42b8-823d-a33dcd9c7681', "Lire l'abscisse d'un point sur une droite graduée"),
    '64a067cf': ('64a067cf-beb1-4479-9b08-85645937b8e6', "Placer un point d'abscisse relative"),
    'a5418354': ('a5418354-54b4-4063-95f5-a63cc91ea21c', 'Lire une abscisse décimale relative'),
    'e4d1ea01': ('e4d1ea01-fcac-4719-a55c-1596b9bafc75', "Placer un point d'abscisse décimale relative"),
    'e0b6d00a': ('e0b6d00a-cc63-43bb-b2a0-c13d0e0fa00e', 'Comparer deux nombres relatifs.'),
    '12e27dba': ('12e27dba-8939-4f84-94e9-87c88458b7c3', 'Comparer deux nombres relatifs.'),
    '8683328e': ('8683328e-34af-47f6-8a1e-9d53b8f4f9eb', 'Ranger des nombres relatifs'),
    'd4f38d30': ('d4f38d30-3575-472f-827c-cc2d8ad6c651', "Lire les coordonnées d'un point"),
    'd4d56c1b': ('d4d56c1b-d411-49fc-a314-dc2bf14bf05e', 'Placer un point de coordonnées données'),
    '85bd1a70': ('85bd1a70-98ea-49cc-991f-d17a3f5fb9a6', 'Cours : vrai ou faux sur la comparaison des décimaux'),
    'ef73bd99': ('ef73bd99-89f8-453d-bd5b-0dc51afff127',
                 'Méthode : choisir le bon raisonnement pour comparer deux décimaux'),
    'a1b46489': ('a1b46489-4566-449e-a4e9-e1e144a0b11d', 'Comparer deux nombres décimaux'),
    '92db5823': ('92db5823-66b8-4778-9c40-42f6b5eed9fe', 'Ranger des nombres décimaux'),
    '6dba93c8': ('6dba93c8-b8e6-4888-843b-ac9f821c4a7e', 'Lire une abscisse grâce à des zooms'),
    '03c5df14': ('03c5df14-02d1-4069-81bc-f5e3ac4eba96', 'Placer un nombre décimal sur une demi-droite graduée'),
    'a434bd68': ('a434bd68-a6e8-43b4-9c36-77114bce678b', "Place les points d'un relevé dans un repère"),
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

doc = {'modeleDeChapitre': {'titre': 'Aller sous zéro : les nombres relatifs',
                            'id': 'da401496-75f6-4e56-b337-05c589fa5bba'},
       'grade': '5', 'niveauxPreparation': ['6', 'CM2', 'CM1'],
       'series': series}
out = W + '/scripts/series/chapitres/5-nombres-relatifs.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
