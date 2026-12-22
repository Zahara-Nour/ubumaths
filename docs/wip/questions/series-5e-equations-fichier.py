"""Fichier des 14 séries (+ 1 de Préparation) de « Trouver le nombre inconnu : les équations » (5e), d'après la
composition validée (2026-12-21) et le lot des 15 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-equations-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-equations-composition.py (id courts, quantités, neufs par clé C1…P2) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-22), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-equations/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-equations.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-equations-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-equations'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-22) ; « Équations : premier degré » est le nœud commun des bilans, et celui de la
# partie 2 (sous-nœud « mettre en équation » archivé).
NOEUDS = {'Équations : premier degré': 'f4d9a099-6f97-4dcb-8cc9-a9eaa78d9db7',
          'ax + b = c': '603fba3a-b87d-44f6-a656-cfd2e33be342',
          'ax = b': '78b687d6-deb3-4c7d-9d4a-2400e903386e'}
# Modèles existants retenus (prod, publiés, 2026-12-22) : id8 → (id, titre)
EX = {
    '1863c349': ('1863c349-7db0-4a59-8f9f-45503eab3f8c', "Méthode : trouver le facteur manquant d'un produit"),
    '1a6ff542': ('1a6ff542-94c6-4f90-a4cc-e67f9af3cc59', 'Division $x \\div a=b$'),
    '1cd9dc60': ('1cd9dc60-8fcf-4f8e-85e4-b5a66398f8cf', 'Quelle équation traduit le problème ?'),
    '2c695c23': ('2c695c23-74d0-44e4-998c-a048ad7d231b', 'Soustraction  $x-a=b$'),
    '462cc934': ('462cc934-e753-410b-b209-6c987cf64313', 'Méthode : tester une égalité'),
    '59ac62a2': ('59ac62a2-3539-44f4-af7f-7c03cb4617f0', 'Compléter une multiplication à trou'),
    '60274461': ('60274461-d74e-4f9d-bde0-64059d17d7c7', 'Soustraction $x-a=b$'),
    '6661b9ae': ('6661b9ae-ece2-4d5c-8bcf-91f6825cf56f', 'Compléter une addition à trou'),
    '818d5e6b': ('818d5e6b-1268-44f0-841f-4a0241f3069f', 'Compléter une égalité : un calcul de chaque côté'),
    '8ad66c77': ('8ad66c77-ecb1-44bb-86f6-321248445615', 'Soustraction'),
    '91d67722': ('91d67722-87da-4afd-a5e8-bda65c28ed84', 'Addition'),
    '9e0a8c36': ('9e0a8c36-f362-497e-9fb0-7e294d791b9d', 'Choisir le calcul qui résout le problème'),
    'aca32223': ('aca32223-37cb-4d05-8d4d-5fe27bb9b921', 'Multiplication $a \\times x=b$'),
    'b5fb27b0': ('b5fb27b0-dd83-4d19-bb23-fec0f51c82bb', 'Addition'),
    'd4668b2d': ('d4668b2d-5eba-4836-8661-b13776b9c422', 'Quelle équation traduit le problème ?'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 15, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        if q > len(variations):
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
    series.append({'title': prep['titre'], 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Trouver le nombre inconnu : les équations',
                            'id': '808c66f8-4726-4552-a0a8-7cd0a8d17ab6'},
       'grade': '5', 'niveauxAcceptes': ['6'], 'niveauxPreparation': ['6', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/5-equations.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
