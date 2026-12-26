"""Fichier des 15 séries (+ 1 de Préparation) de « Transformer une expression : développer et factoriser » (4e),
d'après la composition validée (2026-12-20) et la phase 0 du lot des 14 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-calcul-litteral-fichier.py <worktree> [<dossier des neufs>] [<sortie>]
  - composition : series-4e-calcul-litteral-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-21), ci-dessous ;
  - modèles neufs : scripts/questions/4e-series-calcul-litteral/ (id écrit par create-questions), ou un autre
    dossier (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-calcul-litteral.json (ou, avec un 3e argument, ce chemin).
"""

import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-calcul-litteral-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-21)
NOEUDS = {
    'développement': 'f5dfa3d0-00e2-48aa-97ac-f4e20559e203',
    'factorisation': '2c0359a2-edd8-4827-9dcc-b36e5de3d43f',
    'Calcul littéral': 'ce9818ba-e994-4b63-bd17-80833260506d',
}
# Modèles existants retenus (prod, publiés, 2026-12-21 ; titres exacts, espace final de 3abfcd7b compris)
EX = {
    '54107079': ('54107079-218f-48dd-8df4-3cb4d1f5a801', 'Développer'),
    '3abfcd7b': ('3abfcd7b-cd0a-4035-970a-609b3e447369', 'Trouver le plus grand facteur commun '),
    'd7f2568a': ('d7f2568a-d8c5-44ef-9746-2a1c6e22e8f7', 'Factoriser'),
    'dac2e771': ('dac2e771-1de1-4379-82fd-0acb5af7d55c', 'Factoriser'),
    '11607586': ('11607586-7b7b-404f-8e62-91ddefa75efa', 'Factoriser'),
    '2120ce5f': ('2120ce5f-57f3-45cb-bd76-dcf8f8b41e52', 'Factoriser'),
    '9a06de2e': ('9a06de2e-ee18-42ef-bae2-7a99f5d51cf0', 'Pairs et impairs'),
    '050c8807': ('050c8807-34ea-44fa-8bf0-a4f682d03b91', "Formule de l'aire d'un triangle"),
    'c18da717': ('c18da717-bf32-4034-8ab4-5558ef1511b9', 'Trouver un contre-exemple'),
    '43c4f21f': ('43c4f21f-9ccd-45cf-94c3-7615285b3bce', 'Démontrer avec le calcul littéral'),
    'ee9256c0': ('ee9256c0-476f-47e9-a217-8e58821ea6ec', 'Somme ou produit ?'),
    '378f7535': ('378f7535-ea7f-44ef-98ea-bb7d9c3c105f', 'Réduire une somme'),
    '08a3f943': ('08a3f943-6c02-448b-b157-32b19c568e76', 'Réduire un produit'),
    'd4679e2d': ('d4679e2d-e8dc-4577-b7c4-1ef739189f8e', 'Développer'),
    '9231b54b': ('9231b54b-4e3d-4eef-9382-f27f18544c66', 'Factoriser'),
}

NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4e-series-calcul-litteral'
neufs = {}
for f in sorted(glob.glob(NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[1]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 14, sorted(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    return [item(*EX[e[0]], max(e[1], 1), e[2] if len(e) > 2 else None) for e in m]


def serie(s):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    cartes, autres = [], []
    for texte, q in s['ecrire']:
        cle = texte.split('.')[0]
        ident, nom, carte = neufs[cle]
        if type_ == 'review':
            assert not carte, cle
        (cartes if carte else autres).append(item(ident, nom, max(q, 1)))
    items = cartes + items_existants(s['m']) + autres
    out = {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r]}
    if g:
        out['group_name'] = g
    out.update({'part_name': p, 'form': forme, 'items': items})
    return out


series = [serie(s) for s in S]

# Tous les neufs placés hors bilan ; pas de doublon ; ni algorithme ni démonstration dans un bilan
places = {i['templateId'] for s in series if s['series_type'] != 'review' for i in s['items']}
assert {v[0] for v in neufs.values()} <= places
interdits = {i['templateId'] for s in series if s['series_type'] in ('algorithms', 'proofs') for i in s['items']}
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres)), titres
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not interdits & set(ids), s['title']

for p in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': items_existants(p['m'])})

doc = {'modeleDeChapitre': {'titre': 'Transformer une expression : développer et factoriser',
                            'id': '80ac6ea5-c3cd-4dc5-8b40-c43dee7be090'},
       'grade': '4', 'niveauxAcceptes': ['5'], 'niveauxPreparation': ['5'],
       'series': series}
out = sys.argv[3] if len(sys.argv) > 3 else W + '/scripts/series/chapitres/4-calcul-litteral.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
