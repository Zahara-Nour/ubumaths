"""Fichier des 29 séries de « Chercher une loi dans un nuage de points : l'ajustement » (Tle comp.),
d'après la composition validée (2026-12-13) et la phase 0 du lot des 20 modèles neufs.

Usage : python3 docs/wip/questions/series-tcomp-ajustement-fichier.py <worktree>
  - composition : series-tcomp-ajustement-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (MCP, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/tcomp-series-ajustement/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_COMP-ajustement.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-ajustement-composition')
S, CARTES = COMPO.S, COMPO.CARTES

W = sys.argv[1]
COURT = 'Term Comp'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {
    'Statistique à deux variables': '492d0ee4-d488-4a34-877d-6c569bbd881d',
    'nuage de points': 'e3b66731-139d-42ef-9ba5-71cfa5bcc03c',
    'point moyen': '18fac696-97b0-4c0f-9577-2491f4fb0262',
    'ajustement affine': '61aaeaa9-33cf-4147-bc08-ce66e50c5ec4',
    'coefficient de corrélation': 'e42dc1fd-380d-468c-81ef-cd6bdb186df5',
    'changement de variable': 'aed5064f-d478-4fd7-a15d-5386e73b63bc',
    'déciles et rapport interdécile': '22819fae-c673-4631-86be-20272ae1e654',  # Statistiques > Indicateurs
}
# Modèles existants retenus (prod, tous publiés, aucun en carte, 2026-12-14) : id8 -> (id, titre, nombre de variations)
EX = {
    '007822c5': ('007822c5-baf3-49d7-afcc-40fad51bc13c', "Effectuer un changement de variable et représenter le nuage", 4),
    '17f35a67': ('17f35a67-b665-4c4c-9ebf-f0b413ca43d9', "Ajustement par changement de variable z = ln(y)", 4),
    '1c65d58e': ('1c65d58e-8596-4e11-b917-6c8a86d8ef0f', "Statistique à deux variables : coordonnées du point moyen", 3),
    '2d014bcb': ('2d014bcb-a938-4674-b221-33225a7ef903', "Modéliser une situation par une fonction affine", 3),
    '337d4c9f': ('337d4c9f-9774-4101-ba24-451e4a5cdc6a', "Déterminer les déciles D1 et D9", 6),
    '43f1fd84': ('43f1fd84-e598-416a-9df0-1fbeda3ffeba', "Chercher le couple (a ; b) qui minimise la somme des carrés", 4),
    '49fac266': ('49fac266-f622-4ef5-8a2b-5638ca5a4c99', "Ajustement affine : interpréter le coefficient directeur et l'ordonnée à l'origine", 2),
    '4f328c8c': ('4f328c8c-16c8-40b0-b192-bc2eaa94a867', "Le point moyen d'un nuage de points", 3),
    '50bf587d': ('50bf587d-30e5-42c5-a214-cf0b69895bea', "Quel changement de variable redresse le nuage ?", 3),
    '582f94b1': ('582f94b1-b49b-470d-a9ee-00f658ad271d', "Démontrer la droite des moindres carrés", 5),
    '68ee10e5': ('68ee10e5-d587-493e-b2cb-75b0e124708b', "Conjecturer une relation linéaire entre de nouvelles variables", 3),
    '7461bb44': ('7461bb44-6811-4f56-9397-6fb3ff82c1b9', "Lire un nuage de points", 4),
    '7d6cf480': ('7d6cf480-b062-4e45-a593-2e85fbeb28b3', "Pente d'une droite passant par deux points", 5),
    '7f308eb4': ('7f308eb4-40f9-408e-9c71-012464d0f79d', "Équation réduite d'une droite", 4),
    '80850db7': ('80850db7-d658-4789-b273-bb73635e245d', "Ajustement affine après un changement de variable", 4),
    '82ba1365': ('82ba1365-0c8f-4d04-bce2-4c314748e291', "Interpréter un quartile", 2),
    '860f59fc': ('860f59fc-a82c-47d8-8639-6bdfdeadfa45', "Coefficient de corrélation : interpréter r", 2),
    '8725107f': ('8725107f-da05-4044-a574-0fa76af92500', "Déterminer une fonction affine par deux images", 5),
    'a4de4154': ('a4de4154-a681-48b9-802a-f5f1b9df6fb9', "Moyenne après l'ajout ou le retrait d'une valeur", 5),
    'a573d517': ('a573d517-be46-442b-a298-03469d286e79', "Droite de régression donnée par la calculatrice : estimer une valeur", 3),
    'a6cc7712': ('a6cc7712-b21a-4d85-9cfe-52b0eda74faf', "Nuage de points : sens et intensité de la liaison (coefficient de corrélation)", 3),
    'ba0925ce': ('ba0925ce-e338-4a87-91f5-270c55329e0b', "Linéarité de la moyenne", 3),
    'd0970fef': ('d0970fef-774d-4727-8f32-e118b732d9da', "Le rapport interdécile D9 / D1", 5),
    'e65efb64': ('e65efb64-9fc9-4d2c-8e3b-8585bd52130a', "Déterminer une droite de régression", 4),
    'ef8ade24': ('ef8ade24-f79c-4bd8-b51c-77852ed0496c', "Interpolation ou extrapolation ?", 4),
    'f3cb0c7a': ('f3cb0c7a-5fa9-4578-ba55-769581dcc64b', "Représenter une série à deux variables par un nuage de points", 3),
    'f5585668': ('f5585668-2ec1-45d1-a279-d82f45903926', "Lire l'équation réduite d'une droite sur un graphique", 5),
    'f88cc70d': ('f88cc70d-a12d-4481-8943-f0532fabd647', "Somme des carrés des écarts à une droite", 3),
}
# Modèles neufs de chaque série, repérée par (groupe, type), et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    ('Nuage de points', 'Cours'): [('N1', 1)],
    ('Point moyen', 'Cours'): [('N2', 1), ('N3', 3)],
    ('Corrélation', 'Cours'): [('N4', 1), ('N5', 3)],
    ('Corrélation', 'Problèmes'): [('N6', 3)],
    ('Droite des moindres carrés', 'Cours'): [('N7', 1), ('N8', 3)],
    ('Droite des moindres carrés', 'Méthodes'): [('N9', 2)],
    ('Interpoler, extrapoler', 'Cours'): [('N10', 1)],
    ('Interpoler, extrapoler', 'Méthodes'): [('N11', 3)],
    ('Interpoler, extrapoler', 'Problèmes'): [('N12', 3)],
    ('Changement de variable', 'Cours'): [('N13', 1), ('N14', 2)],
    ('Changement de variable', 'Méthodes'): [('N15', 2)],
    ('Changement de variable', 'Problèmes'): [('N16', 3)],
    ('Déciles', 'Cours'): [('N17', 1)],
    ('Déciles', 'Méthodes'): [('N18', 2)],
    ('Rapport interdécile', 'Cours'): [('N19', 1)],
    ('Rapport interdécile', 'Problèmes'): [('N20', 3)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte) — phase 0
NEUFS_PAR_BILAN = {COMPO.P1: ['N3', 'N5', 'N6'], COMPO.P2: ['N8', 'N9', 'N11', 'N12', 'N14', 'N15', 'N16'],
                   COMPO.P3: ['N18', 'N20']}
# Questions par modèle dans un bilan (composition validée : deux pour la partie 3, plus courte)
Q_BILAN = {COMPO.P3: 2}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tcomp-series-ajustement/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    nv = len(d['variations'])
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')), nv)
assert len(neufs) == 20, len(neufs)
assert all(n[0] for n in neufs.values())


def item(ident, titre, q, nv, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        assert all(0 <= v < nv for v in variations), (titre, variations)
        it['variations'] = variations
    else:
        assert q <= nv, (titre, q, nv)
    return it


def existant(m, q=None):
    id8, quantite = m[0], m[1]
    variations = m[2] if len(m) > 2 else None
    ident, titre, nv = EX[id8]
    return item(ident, titre, quantite if q is None else q, nv, variations)


series = []
partie_ex = []  # (modèle, type) des séries de la partie en cours (pour son bilan)
places = set()
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    if t == 'Préparation':
        series.append({'title': f'{COURT} · Préparation · {g}', 'section': 'Préparation',
                       'items': [existant(m) for m in s['m']]})
        continue
    type_, forme = TYPES[t]
    if t == 'Bilan':
        # un exemplaire de chaque modèle évaluable de la partie : ni carte, ni algorithme, ni démonstration
        # un modèle présent aussi dans une série Algorithmes ou Démonstrations de la partie en est exclu
        # (bacd052e : variation 2 en Python ; le script refuse ce modèle dans un bilan)
        exclus = {m[0] for m, typ in partie_ex if typ in ('Algorithmes', 'Démonstrations')}
        items, vus = [], set()
        for m, typ in partie_ex:
            if m[0] not in CARTES and m[0] not in exclus and m[0] not in vus:
                vus.add(m[0])
                items.append(existant(m, Q_BILAN.get(p, 1)))
        for cle in NEUFS_PAR_BILAN[p]:
            ident, nom, carte, nv = neufs[cle]
            assert not carte, cle
            items.append(item(ident, nom, Q_BILAN.get(p, 1), nv))
        partie_ex = []
    else:
        items = [existant(m) for m in s['m']]
        partie_ex += [(m, t) for m in s['m']]
        for cle, q in NEUFS_PAR_SERIE.get((g, t), []):
            ident, nom, carte, nv = neufs[cle]
            items.append(item(ident, nom, 1 if carte else q, nv) if carte else item(ident, nom, q, nv))
            places.add(cle)
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 29, len(series)

doc = {'modeleDeChapitre': {'titre': "Chercher une loi dans un nuage de points : l'ajustement",
                            'id': '032b7a56-c274-4140-8dec-555f481c11e1'},
       'grade': 'T_COMP', 'niveauxAcceptes': ['T_TECHNO'], 'niveauxPreparation': ['2'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-ajustement.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
