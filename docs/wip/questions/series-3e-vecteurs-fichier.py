"""Fichier des 16 séries (+ 1 de Préparation) de « Décrire un glissement : translations et vecteurs » (3e),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 19 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-vecteurs-fichier.py <worktree>
  - composition : series-3e-vecteurs-composition.py (id courts, quantités, variations, modèles à écrire, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-vecteurs/ (id écrit par create-questions).
Pas de « Pour aller plus loin » (prolongements du BO hors de l'arbre).
Écrit scripts/series/chapitres/3-vecteurs.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-vecteurs-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {
    'Translations': '34971ab0-5b2c-4dfd-bb9c-674a2877d9a3',
    'égalité de vecteurs': '5cc5fd1c-d2c0-4cb9-9c5d-7caaebb65142',
    'somme et relation de Chasles': '145027b5-b412-43a2-9e90-a2b86d82438d',
    'Vecteurs': 'c3205350-1c8b-404c-bf3c-a0b59bf69318',
}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '0150ef82': ('0150ef82-b5bf-4a87-8fa9-8144e4f3e284', "Effet d'une translation"),
    '787cc937': ('787cc937-5bc7-435f-9a63-7d4d0f102ea1', 'Somme de deux vecteurs'),
    '95bea43b': ('95bea43b-c956-47f0-b66b-31c93a79fde6', "Côtés opposés et diagonales d'un parallélogramme"),
    '9920615f': ('9920615f-cf91-46f6-a2ae-1daf52fd5f90', 'Définir le parallélogramme'),
    'b23f88b2': ('b23f88b2-db8a-4934-90c4-438c5a3c6bb9', 'Est-ce un parallélogramme ?'),
    'c8306505': ('c8306505-e030-4d65-8a56-3271669f28b5', 'Translation et parallélogramme'),
    'd157dfb2': ('d157dfb2-3666-484d-93f9-9fe46a0e2fcf', 'Relation de Chasles'),
    'e7ef2835': ('e7ef2835-a2c6-4666-b288-a56c2570e7a5', 'Ce que conserve une translation'),
    'fc22e0ae': ('fc22e0ae-99fb-472c-9c83-7667ab45e8e7', "Placer le 4e sommet d'un parallélogramme"),
    'ff3bd841': ('ff3bd841-6d22-40f6-a4e3-4ddc7e017905', 'Vecteurs égaux, opposés, nul'),
}
# Modèles neufs de chaque série et leur quantité : lus dans « ecrire » de la composition
# (« C1. … » → C1 ; une carte a la quantité 0 dans la composition, 1 dans la série).
NEUFS_PAR_SERIE = {n: [(e[0][:2], max(e[1], 1)) for e in s['ecrire']]
                   for n, s in enumerate(S, 1) if s['t'] != 'Bilan'}
# Bilan : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {n: [e[0] for e in s['ecrire']] for n, s in enumerate(S, 1) if s['t'] == 'Bilan'}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-vecteurs/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 19, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    return [item(*EX[e[0]], e[1], e[2] if len(e) > 2 else None) for e in m]


def serie(s, neufs_serie=(), neufs_bilan=()):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g or p} · {t}'
    # Carte du cours en tête de série, puis les modèles publiés, puis les autres neufs
    cartes = [item(neufs[c][0], neufs[c][1], q) for c, q in neufs_serie if neufs[c][2]]
    items = cartes + items_existants(s['m'])
    for cle, q in neufs_serie:
        ident, nom, carte = neufs[cle]
        if not carte:
            items.append(item(ident, nom, q))
    for cle in neufs_bilan:
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    if g is None and type_ != 'review':
        # Sans nom de groupe, la page montre le nœud en minuscule (« blocs personnalisés ») : nom
        # du groupe donné, titre et rangement inchangés.
        g = r[0].upper() + r[1:]
    return {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
            'group_name': g, 'part_name': p, 'form': forme, 'items': items}


series = [serie(s, NEUFS_PAR_SERIE.get(n, []), NEUFS_PAR_BILAN.get(n, [])) for n, s in enumerate(S, 1)]

# Tous les neufs placés ; chaque série sans doublon de modèle ; bilan sans algorithme
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places
algos = {i['templateId'] for s in series if s['series_type'] == 'algorithms' for i in s['items']}
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not algos & set(ids), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items_existants(prep['m'])})

doc = {'modeleDeChapitre': {'titre': 'Décrire un glissement : translations et vecteurs',
                            'id': '8a50c265-45bf-4a78-830b-c321b00a7e70'},
       'grade': '3', 'niveauxAcceptes': ['4'], 'niveauxPreparation': ['5'],
       'series': series}
out = W + '/scripts/series/chapitres/3-vecteurs.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
