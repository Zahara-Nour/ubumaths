"""Fichier des séries de « La dérivation » (1re spé), tiré de la composition validée.

Usage : python3 fichier-series.py <worktree> <sortie.json>
Ids et titres des modèles publiés : export de la prod (derivation-export/) ; modèles neufs : leurs fichiers
(id écrit par create-questions, nœud dans `rangement`).
"""
import glob
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
WT, SORTIE = sys.argv[1:3]
LOT = os.path.join(WT, 'scripts/questions/1spe-series-derivation')

NOEUDS = {
    'Fonctions': None,
    'Fonctions > Dérivation': 'ccfd8ed9-1edf-411b-a540-f41afd66103a',
    'Fonctions > Dérivation > taux de variation': 'db29cbb6-64c2-4b18-b5f6-0a76531574a8',
    'Fonctions > Dérivation > nombre dérivé': 'b6c274da-6978-4c64-965f-b69d00024d9b',
    'Fonctions > Dérivation > dérivabilité en un point': '3cfed021-5c0a-4150-8b81-2558a8561682',
    'Fonctions > Dérivation > tangente': 'e7f414da-e4fa-49cb-9b96-b1b2e0f1068d',
    'Fonctions > Dérivation > approximation affine': '2a86a152-3e07-4da7-ada4-7c0b32639dc4',
    'Fonctions > Dérivation > fonctions dérivées': '9f11f79d-6065-4361-a40f-df8d9dd52a9a',
    'Fonctions > Dérivation > opérations sur les dérivées': 'a4c971ee-ce04-4d1b-bf4f-22653977b4b7',
    'Fonctions > Dérivation > variations et extremums': '2e77d4d9-646d-495e-b379-b662f7947a4f',
    'Fonctions > Dérivation > position relative de deux courbes': '9c161ddf-c87a-4238-93fd-d1be1eacea85',
    'Fonctions > Second degré': 'd5dc9b32-c6e7-4a02-959a-b659ba2cc494',
    'Fonctions > Second degré > variations': '8445a032-09ce-4eb3-bf34-703bfc97fa5b',
    'Fonctions > Second degré > parabole': '0bd9281a-de1a-4990-8386-f01fad5e42c3',
}

# Nœud des modèles publiés (relevé en prod le 2026-12-11)
D = 'Fonctions > Dérivation > '
NOEUD_PUBLIE = {}
for chemin, ks in [
    (D + 'taux de variation', '286a68a8 3020b065 4803228a 8a384698 9f072622 de73e71d'),
    (D + 'nombre dérivé', '46913a48 904fb546 d58208eb e9fe1a28'),
    (D + 'dérivabilité en un point', 'b359cd25 f7938cd3'),
    (D + 'tangente', '05387201 2286c302 382171b6 49060516 5643abd0 9e377c97 d1cf9d7c ed8444bb edb094bd f52395d1'),
    (D + 'approximation affine', '2067f7a4 5be4ac71 be57bd36'),
    (D + 'fonctions dérivées', '7201f3b2 9b89e676 a16a9bba a181f10b a86442c1 b05ec37a d2bca2d8 e2908d60 ff36ebdf'),
    (D + 'opérations sur les dérivées', '0140fdfa 1666b8e9 16ee6f33 74d77343 8997f7c6 9755a856 cda8e0d2 f1440b52'),
    (D + 'variations et extremums', '03b3d9b3 17f64f63 2b382069 318ea542 3fa3af6c 47843e39 61c4a8ed 75b2aa08 '
                                    '782bf7f8 80c43412 83b1f614 8f08fca1 b7b0c27b bb554c62'),
    (D + 'position relative de deux courbes', '1e097d3d'),
    ('Fonctions > Second degré > variations', '0113c53d f900ea05'),
    ('Fonctions > Second degré > parabole', '1acb6d47 8a7e39b7'),
]:
    for k in ks.split():
        NOEUD_PUBLIE[k] = chemin
CARTES_PUBLIEES = {'bb554c62', '318ea542', '03b3d9b3'}

P1, P2, P3 = 'Nombre dérivé', 'Fonction dérivée', 'Variations et extremums'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}

# (partie, groupe, type, [(publié, quantité)], [lettres des modèles neufs])
SERIES = [
    (P1, 'Taux de variation', 'Cours', [], ['A1', 'A2', 'A3']),
    (P1, 'Taux de variation', 'Applications', [('286a68a8', 3), ('9f072622', 2), ('8a384698', 2), ('de73e71d', 2)], []),
    (P1, 'Taux de variation', 'Algorithmes', [('3020b065', 3), ('4803228a', 2)], []),
    (P1, 'Nombre dérivé', 'Cours', [], ['B1', 'B2', 'B3', 'B4']),
    (P1, 'Nombre dérivé', 'Méthodes', [], ['C1', 'C2', 'C3']),
    (P1, 'Nombre dérivé', 'Applications', [('46913a48', 3), ('904fb546', 3), ('d58208eb', 3)], []),
    (P1, 'Nombre dérivé', 'Problèmes', [('e9fe1a28', 3)], ['D1', 'D2']),
    (P1, 'Dérivabilité en un point', 'Cours', [('b359cd25', 2)], ['E1']),
    (P1, 'Dérivabilité en un point', 'Démonstrations', [('f7938cd3', 4)], []),
    ('BILAN', P1, 'Bilan 1', None, None),
    (P1, 'Tangente', 'Cours', [('5643abd0', 4), ('382171b6', 2)], ['F1']),
    (P1, 'Tangente', 'Méthodes', [], ['G1', 'G2', 'G3', 'G4']),
    (P1, 'Tangente', 'Applications',
     [('f52395d1', 2), ('05387201', 2), ('d1cf9d7c', 2), ('ed8444bb', 2), ('edb094bd', 2)], []),
    (P1, 'Tangente', 'Démonstrations', [('9e377c97', 4)], []),
    (P1, 'Approximation affine', 'Cours', [], ['H1', 'H2']),
    (P1, 'Approximation affine', 'Applications', [('be57bd36', 3), ('5be4ac71', 3), ('2067f7a4', 3)], []),
    ('BILAN', P1, 'Bilan 2', None, None),
    (P2, 'Dérivées des fonctions usuelles', 'Cours',
     [('a181f10b', 2), ('a16a9bba', 2), ('7201f3b2', 2), ('ff36ebdf', 1), ('d2bca2d8', 3), ('9b89e676', 3)],
     ['I1', 'I2']),
    (P2, 'Dérivées des fonctions usuelles', 'Applications', [('a86442c1', 3)], ['J1']),
    (P2, 'Dérivées des fonctions usuelles', 'Démonstrations', [('b05ec37a', 4), ('e2908d60', 4)], []),
    (P2, 'Opérations sur les dérivées', 'Cours', [], ['K1', 'K2', 'K3', 'K4', 'K5']),
    (P2, 'Opérations sur les dérivées', 'Méthodes', [], ['L1', 'L2', 'L3']),
    (P2, 'Opérations sur les dérivées', 'Applications',
     [('1666b8e9', 2), ('74d77343', 2), ('9755a856', 1), ('8997f7c6', 2), ('0140fdfa', 1), ('f1440b52', 2),
      ('cda8e0d2', 1)], []),
    (P2, 'Opérations sur les dérivées', 'Démonstrations', [('16ee6f33', 4)], []),
    ('BILAN', P2, 'Bilan', None, None),
    (P3, 'Variations et extremums', 'Cours', [('17f64f63', 3), ('bb554c62', 1), ('318ea542', 1), ('03b3d9b3', 1)],
     ['M1', 'M2', 'M3']),
    (P3, 'Variations et extremums', 'Méthodes', [], ['N1', 'N2', 'N3']),
    (P3, 'Variations et extremums', 'Applications',
     [('782bf7f8', 2), ('2b382069', 2), ('80c43412', 2), ('8f08fca1', 2), ('83b1f614', 1), ('61c4a8ed', 1),
      ('47843e39', 2), ('75b2aa08', 2)], []),
    (P3, 'Optimisation', 'Problèmes', [('b7b0c27b', 4)], ['O1', 'O2']),
    (P3, 'Inégalités et position de deux courbes', 'Méthodes', [], ['P1', 'P2']),
    (P3, 'Inégalités et position de deux courbes', 'Applications', [('3fa3af6c', 2), ('1e097d3d', 3)], []),
    (P3, 'Second degré et dérivation', 'Applications',
     [('0113c53d', 2), ('f900ea05', 2), ('8a7e39b7', 3), ('1acb6d47', 2)], []),
    (P3, 'Méthode de Newton', 'Algorithmes', [('2286c302', 3), ('49060516', 3)], []),
    ('BILAN', P3, 'Bilan', None, None),
]


def publie(k):
    f = json.load(open(os.path.join(ICI, 'derivation-export', k + '.json'), encoding='utf8'))
    assert f['status'] == 'published', k
    return {'id': f['id'], 'titre': f['title'], 'noeud': NOEUD_PUBLIE[k], 'carte': k in CARTES_PUBLIEES}


NEUFS = {}
for chemin in sorted(glob.glob(os.path.join(LOT, '*.json'))):
    f = json.load(open(chemin, encoding='utf8'))
    lettre = os.path.basename(chemin).split('-')[0]
    NEUFS[lettre] = {'id': f['id'], 'titre': f['title'], 'noeud': f['rangement']['noeud'],
                     'carte': bool(f.get('options', {}).get('courseCard')),
                     'variations': len(f['variations'])}
assert len(NEUFS) == 41


def notion(chemins):
    """Plus petit nœud commun ; la branche seule (« Fonctions ») = aucune notion."""
    parts = [c.split(' > ') for c in chemins]
    commun = []
    for niveau in zip(*parts):
        if len(set(niveau)) != 1:
            break
        commun.append(niveau[0])
    chemin = ' > '.join(commun)
    return (None, None) if len(commun) < 2 else (commun[-1], NOEUDS[chemin])


series, par_partie, bilan_tranche = [], {}, {}
tranche = 0
for partie, groupe, typ, publies, neufs in SERIES:
    if partie == 'BILAN':
        tranche += 1
        continue
    items = [(publie(k), n) for k, n in publies]
    items += [(NEUFS[l], 1 if NEUFS[l]['carte'] else min(2, NEUFS[l]['variations'])) for l in neufs]
    par_partie.setdefault(tranche, []).append((typ, items))
    series.append((partie, groupe, typ, items))

sortie_series = []
i_serie, tranche = 0, 0
for partie, groupe, typ, publies, neufs in SERIES:
    if partie == 'BILAN':
        # Un exemplaire de chaque modèle évaluable de la tranche (ni algorithme, ni démonstration, ni carte)
        vus, items = set(), []
        for t, its in par_partie[tranche]:
            if t in ('Algorithmes', 'Démonstrations'):
                continue
            for m, _ in its:
                if not m['carte'] and m['id'] not in vus:
                    vus.add(m['id'])
                    items.append((m, 1))
        nom, nid = notion([m['noeud'] for m, _ in items])
        sortie_series.append({'title': f'1ère Spé · {groupe} · {typ}', 'series_type': 'review',
                              **({'notion': nom} if nom else {}), 'notion_node_id': nid, 'group_name': None,
                              'part_name': groupe, 'form': 'interactive', 'items': items})
        tranche += 1
        continue
    partie_, groupe_, typ_, items = series[i_serie]
    i_serie += 1
    st, form = TYPES[typ]
    nom, nid = notion([m['noeud'] for m, _ in items])
    sortie_series.append({'title': f'1ère Spé · {groupe} · {typ}', 'series_type': st,
                          **({'notion': nom} if nom else {}), 'notion_node_id': nid, 'group_name': groupe,
                          'part_name': partie, 'form': form, 'items': items})

for s in sortie_series:
    s['items'] = [{'modele': m['titre'], 'templateId': m['id'], 'quantity': n, 'delay': 0} for m, n in s['items']]

fichier = {
    'modeleDeChapitre': {'titre': 'La dérivation', 'id': 'ce84363c-18c1-43ac-a4da-fca91a9326c8'},
    'grade': '1_SPE',
    'niveauxAcceptes': ['1_TECHNO'],
    'series': sortie_series,
}
json.dump(fichier, open(SORTIE, 'w', encoding='utf8'), ensure_ascii=False, indent='\t')
open(SORTIE, 'a').write('\n')
total = 0
for s in sortie_series:
    q = sum(it['quantity'] for it in s['items'])
    total += q
    print(f"{s['title']:<70} {s['series_type']:<12} {s.get('notion') or '—':<34} {q:>3} q.")
print(len(sortie_series), 'séries,', total, 'questions')
