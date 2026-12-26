"""Fichier des 15 séries (+ 1 de Préparation) de « Suivre et remonter un calcul : les programmes de calcul » (4e),
d'après la composition validée (2026-12-19) et la phase 0 du lot des 12 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-programmes-fichier.py <worktree> [<dossier des neufs>]
  - composition : series-4e-programmes-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/4e-series-programmes/ (id écrit par create-questions), ou un autre
    dossier (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-programmes.json (ou, avec un 3e argument, ce chemin).
"""

import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-programmes-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19)
NOEUDS = {
    'Généralités sur les fonctions': 'acb6a17e-fce8-4647-86bc-972dfdad0c8f',
    'variables et affectation': '151ff8c9-578e-4031-9ce9-ec65ce077e26',
}
# Modèles existants retenus (prod, publiés, 2026-12-19)
EX = {
    'edcc194a': ('edcc194a-bf2a-45ea-a20f-dd1d06713cdc', "Appliquer un programme de calcul"),
    '15dd2a0f': ('15dd2a0f-2dc0-45af-974e-e58af07f468a', "Programme de calcul et lettre"),
    'bd2aa548': ('bd2aa548-31ca-4cbc-9ae0-b38f93dbcedb', "Remonter un programme de calcul"),
    '20cb9b55': ('20cb9b55-7ce1-4872-87e9-f2f82904b41b', "Manipuler une variable"),
    '01109f75': ('01109f75-71fd-4d1f-b093-844c896f1984', "Utiliser une variable"),
    '25991652': ('25991652-9717-4890-bf23-68ee672a913b', "Spirale avec une variable"),
    'd43fda5a': ('d43fda5a-4526-4ae8-b628-293ff7292899', "Modifier un programme avec condition"),
    'cb545bd7': ('cb545bd7-befe-4bec-94f2-1fe37328b73b', "Produire une formule"),
    '46ca97e7': ('46ca97e7-278a-43ce-ada2-f237b8febd33', "Représenter une grandeur par un graphique"),
    'e678f1d0': ('e678f1d0-9b29-4829-a3fa-96420eb9cff2', "Formule, tableau et graphique"),
    'eca43ba8': ('eca43ba8-85bd-4a8e-8434-67490428e3ee', "Que représente cette formule ?"),
    '091c2784': ('091c2784-a53e-4535-9a26-f5fdb9703ab9', "Traduire un programme de calcul"),
    '2cc9db57': ('2cc9db57-609f-4b07-9749-3ca403d9d2a3', "Écrire une formule reliant deux grandeurs"),
    '5e4f9ecf': ('5e4f9ecf-54c1-4096-8b01-e24ff6cfd496', "Tableau de valeurs à partir d'une formule"),
}

NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4e-series-programmes'
neufs = {}
for f in sorted(glob.glob(NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[1]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 12, sorted(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Suivre et remonter un calcul : les programmes de calcul',
                            'id': 'b95ee0da-4949-457f-9464-247fb935ad2e'},
       'grade': '4', 'niveauxAcceptes': [], 'niveauxPreparation': ['5'],
       'series': series}
out = sys.argv[3] if len(sys.argv) > 3 else W + '/scripts/series/chapitres/4-programmes.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
