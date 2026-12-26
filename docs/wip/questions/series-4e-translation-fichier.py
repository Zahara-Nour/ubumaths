"""Fichier des 12 séries (+ 1 de Préparation) de « Faire glisser une figure : la translation » (4e),
d'après la composition validée (2026-12-19) et la phase 0 du lot des 9 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-translation-fichier.py <worktree>
  - composition : series-4e-translation-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/4e-series-translation/ (id écrit par create-questions).
Écrit scripts/series/chapitres/4-translation.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-translation-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19)
NOEUDS = {'Translations': '34971ab0-5b2c-4dfd-bb9c-674a2877d9a3'}
# Modèles existants retenus (prod, publiés, 2026-12-19)
EX = {
    '11b25659': ('11b25659-d4e4-4028-8c2e-9367604297fd', 'Cours : translation, vrai ou faux'),
    'a24bb462': ('a24bb462-c1e6-4c65-aed2-c781300ed8bb', 'Méthode : translation, quelle démarche ?'),
    '0150ef82': ('0150ef82-b5bf-4a87-8fa9-8144e4f3e284', "Effet d'une translation"),
    'c30aba98': ('c30aba98-455d-47ba-9d7a-dcd875cb29a7', "Image d'un point par une translation dans un repère"),
    '0b5e8250': ('0b5e8250-a628-4565-97d0-deff65683c16', 'Problème : translations dans un pavage'),
    'ac665f1e': ('ac665f1e-7fcc-43ce-874f-deab4af6782b', 'Problème : un courant qui déplace les bateaux'),
    '6dd778e0': ('6dd778e0-81b8-444f-a1ac-a94699c06570', 'Cours : la translation et le parallélogramme'),
    'c8306505': ('c8306505-e030-4d65-8a56-3271669f28b5', 'Translation et parallélogramme'),
    'e7ef2835': ('e7ef2835-a2c6-4666-b288-a56c2570e7a5', 'Ce que conserve une translation'),
    '0cbc5ab7': ('0cbc5ab7-140d-4270-a434-66bdfa7d3856', "Cours : le symétrique d'un point par rapport à un point"),
    '9920615f': ('9920615f-cf91-46f6-a2ae-1daf52fd5f90', 'Définir le parallélogramme'),
    '95bea43b': ('95bea43b-c956-47f0-b66b-31c93a79fde6', "Côtés opposés et diagonales d'un parallélogramme"),
    'b23f88b2': ('b23f88b2-db8a-4934-90c4-438c5a3c6bb9', 'Est-ce un parallélogramme ?'),
    '56bd9e26': ('56bd9e26-0dac-4cf5-a38d-5445b534e237', 'Cours : angles alternes-internes et correspondants'),
    'aac77fdb': ('aac77fdb-a502-41a2-9937-0d7042129cab', 'Reconnaître des angles alternes-internes ou correspondants'),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/4e-series-translation/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[1]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 9, sorted(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Faire glisser une figure : la translation',
                            'id': '4d905b7d-ceaa-4317-a5b4-90860f5b98c9'},
       'grade': '4', 'niveauxAcceptes': ['3'], 'niveauxPreparation': ['5'],
       'series': series}
out = W + '/scripts/series/chapitres/4-translation.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
