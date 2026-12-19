"""Fichier des 14 séries (+ 2 de Préparation) de « Calculer pour démontrer : la géométrie repérée » (1re spé),
d'après la composition validée et la phase 0 du lot des 15 modèles neufs (journal
`docs/archive/wip/series-1spe-geometrie-reperee-progress.md`).

Usage : python3 docs/wip/questions/series-1spe-geometrie-reperee-fichier.py <worktree>
  - composition : series-1spe-geometrie-reperee-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/1spe-series-geometrie-reperee/ (id écrit par create-questions).
Règles : neuf ×2 (au plus son nombre de variations ; A2, A3, B2 ×3, comme la composition), carte ×1 ; bilan = un
exemplaire de chaque existant prévu par la composition + les neufs listés (ni carte, ni étapes à ranger). Écrit
scripts/series/chapitres/1_SPE-geometrie-reperee.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-1spe-geometrie-reperee-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '1ère Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'vecteur normal et équation de droite': 'e6186567-5fa4-45a9-b1dc-4daa8726db2a',
    'projeté orthogonal': 'c5066dfa-b654-4205-a228-29a352db725d',
    'équation de cercle': 'd1c5d2c7-712e-4078-a5c0-01aeb07202f5',
    'Géométrie repérée': '41a2f42a-5052-4826-bc3b-b67fab9c83a3',
}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '1602c40d': ('1602c40d-818f-4218-beb9-0d7f116992a4', 'Un point appartient-il à un cercle ?'),
    '36c21f21': ('36c21f21-fee5-4d2e-a191-364b42039cd1', "Vecteur directeur d'une droite donnée par une équation"),
    '3a6583b5': ('3a6583b5-9cc4-4005-9eb8-742828c5f7b4', 'Équation d’un cercle de centre et rayon donnés'),
    '47d451b4': ('47d451b4-4d79-4bf1-9190-c7a8b131c2a5', 'Équation de cercle'),
    '518f7f0b': ('518f7f0b-389b-4cf2-b67c-5591ca00afb9', 'Droite perpendiculaire passant par un point'),
    '576e8aed': ('576e8aed-3ea2-4bdd-8584-89d247fd3f03', 'Distance entre deux points'),
    '59f818c4': ('59f818c4-e3e0-460c-8635-857236c61b13', "Coordonnées du milieu d'un segment"),
    '60a428b9': ('60a428b9-72d0-4375-99a3-26ef6f594d3b', 'Centre et rayon d’un cercle à partir de son équation développée'),
    '64f54fc1': ('64f54fc1-1222-4795-bcb9-305262667688', "Points équidistants de l'axe des abscisses et d'un point"),
    '718b7183': ('718b7183-415b-4a86-bbf1-70a3c1eb0c6c', "Point d'intersection de deux droites"),
    '71d10661': ('71d10661-2f62-47df-9e00-37e2a6789080', 'Lire un vecteur normal sur une équation de droite'),
    '75a03073': ('75a03073-8b67-47f3-bb4e-c566f200cf0f', 'Synthèse : droite, perpendiculaire, projeté et cercle'),
    '7c0f1c1a': ('7c0f1c1a-e415-499c-97ac-cb6060f99105', "Équation cartésienne d'une droite"),
    '81811b59': ('81811b59-b17c-4d94-bbd4-7f5515b4dd6d', "Équation d'une hauteur d'un triangle"),
    '8cbfcf4b': ('8cbfcf4b-5529-4b6c-bb75-453224840ab3', "Intersection d'une parabole et d'une droite parallèle à un axe"),
    '9bea5ec2': ('9bea5ec2-237f-4ad8-bc21-b4374b85c6f4', "Coordonnées du projeté orthogonal d'un point sur une droite"),
    '9f4c4a19': ('9f4c4a19-1408-412c-ad7b-0c31c8b0ee42', 'Étudier une configuration dans un repère'),
    'a6d7b414': ('a6d7b414-b42d-4378-a3fd-eff48890cc72', 'Équation d’un cercle : centre et point, ou diamètre'),
    'a98fd3cf': ('a98fd3cf-9e7e-4761-be91-c66ea087c34d', "Intersection d'un cercle et d'une droite parallèle à un axe"),
    'bbafb6dd': ('bbafb6dd-72b6-4d13-b435-fbbea6b669ba', 'Synthèse avec le produit scalaire : carré, projeté et cercle'),
    'c2add21a': ('c2add21a-3c8a-4f02-bb87-59755c033510', "Équation de la médiatrice d'un segment"),
    'd7ad48d8': ('d7ad48d8-614c-44e3-905d-b60f6630d2f5', 'Est-ce l’équation d’un cercle ?'),
    'd8a958ba': ('d8a958ba-c6f2-4e6b-b4c9-ee7b370cc03e', "Équation d'une droite par un point et un vecteur directeur"),
    'e710f32f': ('e710f32f-993f-4c49-9b18-f06ace3f1af7', 'Équation de droite : un point et un vecteur normal'),
    'f6c423de': ('f6c423de-acdf-4e7e-a622-feabdb289cce', "Distance d'un point à une droite"),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1), d'après leur lettre
NEUFS_PAR_SERIE = {1: ['A1', 'A2'], 2: ['A3', 'A4'], 4: ['B1', 'B2'], 5: ['B3', 'B4'], 8: ['C1', 'C2'],
                   9: ['C3', 'C4'], 11: ['D1'], 12: ['D2', 'D3']}
QUANTITE = {'A2': 3, 'A3': 3, 'B2': 3}
# Bilans : les neufs évaluables de la partie (composition)
NEUFS_PAR_BILAN = {7: ['A2', 'A3', 'B2', 'B4'], 14: ['C2', 'C4', 'D1', 'D2']}
ETAPES = {'A4', 'B3', 'C3'}  # étapes à ranger : jamais en bilan
SANS_BILAN = ('proofs', 'algorithms')

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/1spe-series-geometrie-reperee/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')),
                                      len(d['variations']))
assert len(neufs) == 15, len(neufs)
assert all(neufs[k][0] for k in neufs), 'id manquant'


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    return item(*EX[m[0]], m[1], m[2] if len(m) > 2 else None)


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    if type_ == 'review':
        titre = f'{COURT} · {p} · Bilan'
    elif g == 'Pour aller plus loin':
        titre = f'{COURT} · {p} · Pour aller plus loin · {t}'
    else:
        titre = f"{COURT} · {g or s['titre']} · {t}"
    items = [existant(m) for m in s['m']]
    for cle in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, carte, nvar = neufs[cle]
        items.append(item(ident, nom, 1 if carte else QUANTITE.get(cle, min(2, nvar))))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte, _ = neufs[cle]
        assert not carte and cle not in ETAPES, cle
        items.append(item(ident, nom, 1))
    assert (type_ == 'review') == (num in NEUFS_PAR_BILAN), num
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés une fois ; chaque série sans doublon de modèle ; aucun bilan ne reprend une
# démonstration, ni un modèle de « Pour aller plus loin »
places = [c for v in NEUFS_PAR_SERIE.values() for c in v]
assert sorted(places) == sorted(neufs), set(neufs) ^ set(places)
interdits = {i['templateId'] for s in series if s['series_type'] in SANS_BILAN or s['group_name'] == 'Pour aller plus loin'
             for i in s['items']}
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not interdits & set(ids), s['title']
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres))

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Calculer pour démontrer : la géométrie repérée',
                            'id': 'aa4c302c-bfd1-4ba3-b970-f155074f486f'},
       'grade': '1_SPE', 'niveauxPreparation': ['2'], 'series': series}
out = W + '/scripts/series/chapitres/1_SPE-geometrie-reperee.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
