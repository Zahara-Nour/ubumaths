"""Fichier des 23 séries (et de la Préparation) de « Calculer une aire, une moyenne : l'intégration » (Tle comp.),
d'après la composition validée (2026-12-14) et le lot des 11 modèles neufs (W1 à W11).

Usage : python3 docs/wip/questions/series-tcomp-integration-fichier.py <worktree>
  - composition : series-tcomp-integration-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (export, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/tcomp-series-integration/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_COMP-integration.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-integration-composition')

W = sys.argv[1]
COURT = 'Term Comp'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14) : Intégration > …
NOEUDS = {
    'Intégration': 'e27a4755-c362-4e46-b5e1-3ee2581dabe3',
    'Intégrale et aire': '7edbe90f-eb83-4186-9014-8a8f2fbddd84',
    'aire algébrique': '67c9888e-f15c-4bb8-81c6-28d6ff624089',
    'relation de Chasles': '46768b38-3bf4-4404-80a3-7e5a7e01eee0',
    'méthode des rectangles': '1df44081-d11c-4dbb-9a4a-03c4c3f8cf8c',
    'par une primitive': '607fd944-ac11-49d9-9625-0ad246b63a54',
    "dérivée d'une fonction intégrale": '05c3048e-6cbc-4110-845f-ade63096906e',
    'Valeur moyenne': '933094d2-56ef-4c43-9658-18b9e9294354',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-14) : id8 -> (id, titre, nombre de variations)
EX = {
    '0b85dc50': ('0b85dc50-b2e6-4343-a81b-98b27752743f', "Démontrer que la fonction intégrale d'une fonction positive croissante est une primitive", 4),
    '164edf6b': ('164edf6b-d68c-4a19-8f81-1a0d596496a4', 'Aire entre deux courbes', 3),
    '298e2335': ('298e2335-130a-4121-ab16-51c800b2edb0', 'Interpréter une valeur moyenne en contexte : vitesse moyenne', 1),
    '2c643669': ('2c643669-9389-4ee0-b99a-16f91a7df3d0', "Calculer l'aire sous une courbe", 5),
    '3b396d9c': ('3b396d9c-5e35-42dd-8c21-f63323418f37', 'Relation de Chasles pour les intégrales', 3),
    '3e7d47c6': ('3e7d47c6-cd88-4fde-b66c-9e676129de04', 'Cours : la valeur moyenne est entre le minimum et le maximum', 4),
    '4625cdec': ('4625cdec-00da-44bf-86ca-f73bc18ef073', 'Méthode des trapèzes en Python', 3),
    '4cf87b77': ('4cf87b77-b2f9-4681-b98c-f7a7448a277a', 'Méthode de Monte-Carlo pour une intégrale en Python', 3),
    '5e702745': ('5e702745-c4ba-4d75-9188-902ac7373531', 'Fonction x ↦ ∫ₐˣ f(t) dt : sens de variation et valeur en a', 2),
    '6d82f15f': ('6d82f15f-ba0a-4dae-a00b-e7a453dd4e13', 'Programmer la méthode des trapèzes en Python', 3),
    '6ed907d7': ('6ed907d7-03b3-43b2-b737-37bf7c633f16', "Intégrale d'une fonction positive : aire d'une figure simple", 4),
    '72ac333e': ('72ac333e-4d40-44d3-bd27-25e8fd775729', "Calcul de l'aire d'un triangle quelconque.", 7),
    '76843d15': ('76843d15-31fa-42a3-9da3-8ee1490d6018', "Valeur moyenne d'une fonction sur un intervalle", 4),
    '7a0b795c': ('7a0b795c-b802-44c2-b06c-e3631610908c', 'Encadrer une valeur moyenne', 1),
    '822d0318': ('822d0318-0c4d-4e60-9c4d-1082302e09f3', 'Méthode des rectangles : calculer la somme pour n petit', 3),
    '894e6a02': ('894e6a02-62a0-46b1-b93e-0dfa4684b902', 'Programmer la méthode des rectangles en Python', 3),
    '95ee8348': ('95ee8348-8d34-4cf4-a798-544ee0622aa7', 'Dérivée de x ↦ ∫ₐˣ f(t) dt', 2),
    'a32e6d38': ('a32e6d38-6472-41fe-8499-cb4a85a9b718', "Intégrale d'une fonction de signe quelconque : aire algébrique", 3),
    'affbbde3': ('affbbde3-d883-401a-a190-6145bfac350f', 'Estimer graphiquement une intégrale', 2),
    'b52c53d8': ('b52c53d8-df28-48a3-b494-56fb1cd72009', "Calculer une intégrale à l'aide d'une primitive", 7),
    'b9d542d5': ('b9d542d5-467c-429e-a4ef-dbc918067673', 'Estimer graphiquement une valeur moyenne', 1),
    'c537dba8': ('c537dba8-9413-47c7-86f6-4f4fdd5af0a7', "Cours : la valeur moyenne d'une fonction", 4),
    'cbf68747': ('cbf68747-4c79-4ba0-8ee9-8c0ac6b6acb5', '∫ = F(b) − F(a) avec une primitive donnée', 5),
    'dc220b3b': ('dc220b3b-f555-44ba-8425-fcf24f7db10f', "Aire d'une figure composée : ajouter", 3),
    'dd0ee69a': ('dd0ee69a-2203-47a3-b2b8-af70a77281d3', 'Encadrer une intégrale', 2),
    'e05ecec7': ('e05ecec7-216a-4ab6-89ea-5fd8f09ff731', 'Aire sous la parabole par Monte-Carlo', 3),
    'e206964d': ('e206964d-c612-43df-a086-33b6180bd14b', "Aire d'une figure composée : retrancher", 3),
    'f26151ff': ('f26151ff-9b70-414b-9c92-b53a1839bd79', 'Interpréter une intégrale en contexte', 2),
    'f3ae46e9': ('f3ae46e9-f305-429e-b9e9-f33d0062b7f0', "Calcul de l'aire d'un triangle rectangle.", 7),
}
# Total par série annoncé à la composition (dans l'ordre de S), puis la Préparation : 124 + 10 = 134
TOTAUX = [5, 7, 1, 3, 4, 4, 1, 3, 9, 3, 8, 3, 10, 4, 8, 4, 4, 4, 8, 9, 6, 8, 8, 10]

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tcomp-series-integration/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'],
                                                bool(d.get('options', {}).get('courseCard')), len(d['variations']))
assert sorted(neufs) == sorted(COMPO.ECRIRE), sorted(neufs)
assert all(n[0] for n in neufs.values()), 'modèle neuf sans id : create-questions --publier pas encore passé'


def item(ident, titre, q, nv, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        assert all(0 <= v < nv for v in variations), (titre, variations)
        it['variations'] = variations
    else:
        assert q <= nv, (titre, q, nv)
    return it


def existant(m):
    ident, titre, nv = EX[m[0]]
    return item(ident, titre, m[1], nv, m[2] if len(m) > 2 else None)


def neuf(c, bilan):
    cle, q = c if isinstance(c, tuple) else (c, 1)
    ident, titre, carte, nv = neufs[cle]
    assert not (bilan and carte), cle
    return item(ident, titre, 1 if bilan else q, nv)


series = []
places = set()
for s in COMPO.S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    bilan = t == 'Bilan'
    items = [existant(m) for m in s['m']] + [neuf(c, bilan) for c in s['ecrire']]
    if not bilan:
        places.update(c[0] if isinstance(c, tuple) else c for c in s['ecrire'])
    titre = f'{COURT} · {p} · {t}' if bilan else f'{COURT} · {g} · {t}'
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})
for prep in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 24, len(series)
totaux = [sum(i['quantity'] for i in s['items']) for s in series]
assert totaux == TOTAUX, totaux

doc = {'modeleDeChapitre': {'titre': "Calculer une aire, une moyenne : l'intégration",
                            'id': '9fc8063d-db6f-413f-bbc0-84f34174d333'},
       'grade': 'T_COMP', 'niveauxAcceptes': COMPO.NIVEAUX_ACCEPTES, 'niveauxPreparation': ['5', '1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-integration.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(totaux), 'questions ->', out)
