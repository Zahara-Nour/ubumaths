"""Fichier des 13 séries (+ 1 de Préparation) de « Diviser par une fraction : l'inverse » (4e), d'après la
composition validée (2026-12-19) et la phase 0 du lot des 12 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-inverse-fichier.py <worktree>
  - composition : series-4e-inverse-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/4e-series-inverse/ (id écrit par create-questions).
Écrit scripts/series/chapitres/4-inverse.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-inverse-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19)
NOEUDS = {
    'inverse': 'c3aa972a-deb8-48a7-897b-7bfde628714a',
    'division': '90a65a19-c21b-4851-8ed8-b68a83cf6012',
    'Fractions : calculs': '20b2daba-a64f-4020-96a7-8b13cad55139',
}
# Modèles existants retenus (prod, publiés, 2026-12-19)
EX = {
    '62eae788': ('62eae788-7844-4b17-a9fa-9b938d566dc7', "L'inverse d'un nombre"),
    '4115768c': ('4115768c-ddd5-4ecd-9436-ae3228dd9eed', "Calculer l'inverse d'un nombre"),
    '30a906e7': ('30a906e7-b128-437c-9cc8-55361a50db36', 'Calculer un quotient'),
    '2cefbf89': ('2cefbf89-44a7-406b-83e2-e9d7f793c08e', 'Calculer un quotient'),
    '3527eaae': ('3527eaae-8a99-47fe-b7a3-8746b1c940f8', 'Calculer un quotient'),
    '9c8d35a9': ('9c8d35a9-bc07-48e6-b58e-5cf86a43b776', 'Calculer un quotient'),
    'a395f569': ('a395f569-1fa7-4d07-a85d-5c2a45edde3c', 'Calculer un quotient'),
    'a270c7aa': ('a270c7aa-6760-443e-bc1f-647486c33565', 'Enchaîner des calculs de fractions'),
    '13c81b90': ('13c81b90-0035-4fa5-9160-76acd583e991', 'Méthode : quelle opération pour un problème de fractions'),
    '845e4c44': ('845e4c44-55cf-441e-8ebb-c68eee11846d', 'Méthode : prendre une fraction du reste'),
    '92d75bb7': ('92d75bb7-6025-46bf-bc75-77cf5b933c18', 'Méthode : la fraction qui reste pour « les autres »'),
    '05818fa0': ('05818fa0-8135-4b5f-8a0c-df283c52b10f', 'Problèmes avec des fractions'),
    '93998734': ('93998734-cf93-4db1-b437-ef073f8611de', 'Problèmes avec des fractions'),
    'ac63bdae': ('ac63bdae-faee-48e1-9d89-e496d42b4844', 'Ce qui reste de la tarte'),
    'eff1e5f7': ('eff1e5f7-a9cd-4366-8fac-30d796247756', 'Cours : additionner et soustraire des fractions'),
    '71ee6212': ('71ee6212-6739-4b1c-adf9-358cfda13cea', 'Additionner des fractions'),
    'ae988cc8': ('ae988cc8-040a-4cff-9080-b99a05d7acfa', 'Additionner des fractions'),
    'e100ea6c': ('e100ea6c-c52e-4f35-aec5-df72768d2041', 'Soustraire des fractions'),
    '2af592ca': ('2af592ca-d9a9-4539-8d2d-80729a51a5e4', 'Soustraire des fractions'),
    '176e619d': ('176e619d-52e2-45d5-8a9d-6b015f7a865e', 'Additionner ou soustraire'),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/4e-series-inverse/*.json')):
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

doc = {'modeleDeChapitre': {'titre': "Diviser par une fraction : l'inverse",
                            'id': 'b2e6aae7-5556-4825-bfb4-0649622e9d8b'},
       'grade': '4', 'niveauxAcceptes': ['3'], 'niveauxPreparation': ['5', '6'],
       'series': series}
out = W + '/scripts/series/chapitres/4-inverse.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
