"""Fichier des séries de « Modéliser un phénomène explosif : la fonction exponentielle » (1re spé), tiré de la
composition validée (journal `docs/archive/wip/series-1spe-exponentielle-progress.md`, validation 2).

Usage : python3 series-1spe-exponentielle-fichier.py <worktree> <sortie.json>
Modèles publiés : id et titre relevés en prod (MCP, lecture seule, 2026-12-12) ; modèles neufs : leurs fichiers
(id écrit par create-questions).
Notion de chaque série : le rangement de son groupe dans le découpage (validation 1), et non le plus petit nœud
commun à ses modèles. Décision de David (2026-12-12) : l'exponentielle vient après la dérivation, les modèles
d'exponentielle rangés sous Dérivation appartiennent à ce chapitre. Bilan : nœud commun aux groupes de sa tranche.
"""
import glob
import json
import os
import sys

WT, SORTIE = sys.argv[1:3]
LOT = os.path.join(WT, 'scripts/questions/1spe-series-exponentielle')

FE = 'Fonctions > Fonction exponentielle'
NOEUDS = {
    FE: 'ea762fa7-0f08-4ac2-a885-e328dd3d2da1',
    FE + ' > propriétés algébriques': '44206987-801c-459c-bae7-648c7b9a2d84',
    FE + ' > variations': 'c65b77e2-5643-4dc4-9494-03dde1351033',
    FE + ' > courbe': '1695224c-39c5-46cb-9727-c53d04d364ee',
    FE + ' > dérivée': 'c7ec7e0c-9204-4371-8e51-c42cc5f2d160',
    FE + ' > croissance et décroissance exponentielles': '9e567f65-f137-4506-b044-d4fff7be5d9d',
    FE + ' > équations et inéquations': '9283c10f-aefc-4592-be61-71e1718ee07a',
}

# Nœud des modèles publiés (prod, 2026-12-12)
DE = 'Fonctions > Dérivation > '
NOEUD_PUBLIE = {}
for chemin, ks in [
    (FE, '39028797 3907ac69'),
    (FE + ' > propriétés algébriques', '09432575 3762e1e9 56ec6a7c 6137a555 68166a11 98acee83 a4272b10 a540eb67 '
                                       'ac3e6395 bd45ed7f c24d21e1 e6b429b4'),
    (FE + ' > variations', '14e1838e 6a5e58da 6fe11613 7179a3b5 a90f018e b72f757b d73d7929 e572933c'),
    (FE + ' > équations et inéquations', '9a4592bf'),
    (FE + ' > courbe', '5a132ffc a2852ea5 f40e8a4a'),
    (FE + ' > dérivée', '227f2c9c 57e21851 a6d5ec1e'),
    (FE + ' > croissance et décroissance exponentielles', '22141fa4 245b4eb1 33098914 6c83bcee ca8f40c2'),
    (DE + 'tangente', '15d3aaa0 9765d776'),
    (DE + 'opérations sur les dérivées', '2f0add65 496f958d 4c5c5839 cffdd283'),
    (DE + 'variations et extremums', '9a04eb9f a86fc757 c7b5130d f61ddbbb'),
]:
    for k in ks.split():
        NOEUD_PUBLIE[k] = chemin
assert len(NOEUD_PUBLIE) == 44

# Modèles publiés de la composition : id complet et titre (prod, 2026-12-12, tous `published`)
PUBLIES = {
    '09432575': ('09432575-000f-41be-b50a-99b9e938d136', 'Valeur approchée du nombre e'),
    '14e1838e': ('14e1838e-7acc-4c7b-9d2b-888820e0555a', 'Démontrer que exp est strictement positive et croissante'),
    '15d3aaa0': ('15d3aaa0-5eef-4c08-a38c-5b5c8d5ed6e1', 'Tangente à la courbe de exp en un point'),
    '22141fa4': ('22141fa4-f1b9-43d8-88c2-ff2637d0a8a1', 'Évolution exponentielle et suite géométrique'),
    '227f2c9c': ('227f2c9c-3494-412d-bf88-e9b2c48c01a6', 'Dériver une exponentielle de fonction affine'),
    '245b4eb1': ('245b4eb1-11fc-497a-b4cd-0a8934719d2c', 'Décroissance exponentielle'),
    '2f0add65': ('2f0add65-4ac6-4f63-87a6-fc8ba0e6bce6', 'Dériver un produit avec une exponentielle'),
    '33098914': ('33098914-4128-4c9d-8ef8-36b2eef5c61e', "Ordre de grandeur d'une évolution exponentielle"),
    '3762e1e9': ('3762e1e9-c6fa-4c6f-a422-690f8d1c8dff', 'Valeur approchée de e avec Python'),
    '39028797': ('39028797-99c5-44b9-bda7-6a2bca3f2857', 'Approcher e avec la suite (1 + 1/n)^n en Python'),
    '3907ac69': ('3907ac69-1528-4be0-8c81-328271db631b', "Programmer la méthode d'Euler pour l'exponentielle en Python"),
    '496f958d': ('496f958d-4733-45a2-be3c-243dc9f7dd66', "Dériver un produit de fonction affine et d'exponentielle"),
    '4c5c5839': ('4c5c5839-73e4-4966-b40d-9ff2f77be5ce', 'Dériver un quotient avec une exponentielle'),
    '56ec6a7c': ('56ec6a7c-dc66-4729-bc2c-6d1ba3e41851', "Exponentielle de l'opposé"),
    '57e21851': ('57e21851-913c-430d-ae8c-b18b45abe38c', "Démontrer l'unicité de l'exponentielle"),
    '5a132ffc': ('5a132ffc-86bd-4db2-9e06-954e49da0da3', 'Courbe de t ↦ e^(−kt)'),
    '6137a555': ('6137a555-a62d-4382-b509-4a6f7cbd346b', "Quotient d'exponentielles"),
    '68166a11': ('68166a11-b481-44cc-b881-07252a6fb98f', "Signe de l'exponentielle"),
    '6a5e58da': ('6a5e58da-8015-4d0d-9a1f-6c8e8d9cae4d', 'Résoudre une inéquation du type eᵘ < eᶜ'),
    '6c83bcee': ('6c83bcee-0c52-4879-bc80-355d0af6ad7f', 'Reconnaître une évolution exponentielle'),
    '6fe11613': ('6fe11613-789b-43c1-a38b-0d72bcb0d44e', 'Résoudre une équation du type eᵘ = eᶜ'),
    '7179a3b5': ('7179a3b5-580a-4696-a22e-cd5f89c32c29', 'Résoudre une équation du type eᵘ = eᵛ'),
    '9765d776': ('9765d776-cc70-4472-95e9-1c0d05396584', 'Tangente à la courbe de exp en 0'),
    '98acee83': ('98acee83-c7a5-4cd3-b79f-bebfc45b0cff', 'Démontrer que exp(x + y) = exp(x) exp(y)'),
    '9a04eb9f': ('9a04eb9f-18f7-413e-97b7-7ce41a899747', 'Intervalle où f est croissante, f′ de la forme (ax + b)eˣ'),
    '9a4592bf': ('9a4592bf-5e79-4a4a-bb1a-698a715a4a34', "Équations particulières avec l'exponentielle"),
    'a2852ea5': ('a2852ea5-ce64-4010-805b-d00874605510', 'Courbe de t ↦ e^(kt)'),
    'a4272b10': ('a4272b10-cb61-42d1-8127-6c0224fc1d9b', 'Simplifier une expression exponentielle'),
    'a540eb67': ('a540eb67-7d12-41b0-bf6d-988548b96683', 'Développer avec des exponentielles'),
    'a6d5ec1e': ('a6d5ec1e-4683-4001-8366-fc9898a6546f', "Méthode d'Euler pour l'exponentielle en Python"),
    'a86fc757': ('a86fc757-1639-4b22-84bd-af5abcf2b9e0', 'Extremum de x ↦ (x + a)eˣ'),
    'a90f018e': ('a90f018e-74cd-43df-b584-c174c95c5878', 'Équation produit nul avec une exponentielle'),
    'ac3e6395': ('ac3e6395-2d00-4ef5-a23e-50819afd7e50', 'Valeur de e⁰'),
    'b72f757b': ('b72f757b-0113-4908-aa08-c6db1018412a', 'Inéquation produit avec une exponentielle'),
    'bd45ed7f': ('bd45ed7f-0e09-4777-9f66-1b932cd087d0', "Puissance et inverse d'une exponentielle"),
    'c24d21e1': ('c24d21e1-1441-4f0a-90fd-12a0288a234a', "Exponentielle d'une somme"),
    'c7b5130d': ('c7b5130d-15f7-4b80-b678-34c3c13dff40', "Sens de variation d'une fonction exponentielle de paramètre k"),
    'ca8f40c2': ('ca8f40c2-bcb9-4f1d-8647-53e84a04ed79', 'Suite géométrique de raison exponentielle'),
    'cffdd283': ('cffdd283-49ee-4292-b8ca-b6096b8b1ae2', "Dériver une somme d'exponentielle et de polynôme"),
    'd73d7929': ('d73d7929-fd39-4234-963c-80038c22f5a3', 'Résoudre une inéquation du type eᵘ ≤ eᵛ'),
    'e572933c': ('e572933c-bf5c-42fb-a3e5-412f53531acf', 'Résoudre e^(ax+b) = 1'),
    'e6b429b4': ('e6b429b4-e6b4-41a1-b25b-57b66c989ce4', "Produit d'exponentielles"),
    'f40e8a4a': ('f40e8a4a-bddc-43aa-8c2c-ccf7cb5d4ae6', "Reconnaître la courbe d'une fonction exponentielle"),
    'f61ddbbb': ('f61ddbbb-d952-4b9b-9f1e-28335a508b32', "Tableau de variations d'une fonction avec exponentielle"),
}
assert len(PUBLIES) == 44

P1, P2 = 'Définition et propriétés', 'Étude et modélisation'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}

# Rangement de chaque groupe (découpage, validation 1)
RANGEMENT = {
    'Définition et nombre e': FE,
    'Propriétés algébriques': FE + ' > propriétés algébriques',
    'Valeur approchée de e': FE,
    'Signe et variations': FE,
    'Courbe': FE + ' > courbe',
    'Dérivée': FE + ' > dérivée',
    "Méthode d'Euler": FE,
    'Croissance et décroissance exponentielles': FE + ' > croissance et décroissance exponentielles',
}

# (partie, groupe, type, [(publié, quantité)], [modèles neufs]) ; ('BILAN', partie, titre) ferme une tranche
SERIES = [
    (P1, 'Définition et nombre e', 'Cours', [('ac3e6395', 1), ('09432575', 1)], ['A1', 'A2', 'A3']),
    (P1, 'Définition et nombre e', 'Démonstrations', [('57e21851', 4)], []),
    (P1, 'Propriétés algébriques', 'Cours', [('c24d21e1', 2), ('56ec6a7c', 2)], ['B1', 'B2', 'B3']),
    (P1, 'Propriétés algébriques', 'Méthodes', [], ['C1', 'C2', 'C3']),
    (P1, 'Propriétés algébriques', 'Applications',
     [('e6b429b4', 2), ('6137a555', 2), ('bd45ed7f', 2), ('a4272b10', 2), ('a540eb67', 2)], []),
    (P1, 'Propriétés algébriques', 'Démonstrations', [('98acee83', 4)], []),
    (P1, 'Valeur approchée de e', 'Algorithmes', [('3762e1e9', 3), ('39028797', 3)], []),
    ('BILAN', P1, 'Bilan'),
    (P2, 'Signe et variations', 'Cours', [('68166a11', 3)], ['D1', 'D2', 'D3']),
    (P2, 'Signe et variations', 'Applications',
     [('6fe11613', 1), ('7179a3b5', 2), ('e572933c', 1), ('6a5e58da', 2), ('d73d7929', 2), ('9a4592bf', 2),
      ('a90f018e', 1), ('b72f757b', 1)], []),
    (P2, 'Signe et variations', 'Démonstrations', [('14e1838e', 4)], []),
    (P2, 'Courbe', 'Cours', [], ['E1', 'E2', 'E3']),
    (P2, 'Courbe', 'Applications', [('a2852ea5', 3), ('5a132ffc', 3), ('f40e8a4a', 3), ('9765d776', 1)], []),
    ('BILAN', P2, 'Bilan 1'),
    (P2, 'Dérivée', 'Cours', [], ['F1', 'F2', 'F3']),
    (P2, 'Dérivée', 'Méthodes', [], ['G1', 'G2', 'G3']),
    (P2, 'Dérivée', 'Applications',
     [('227f2c9c', 2), ('cffdd283', 1), ('496f958d', 1), ('2f0add65', 1), ('4c5c5839', 2), ('15d3aaa0', 1),
      ('9a04eb9f', 1), ('c7b5130d', 1), ('f61ddbbb', 1), ('a86fc757', 1)], []),
    (P2, "Méthode d'Euler", 'Algorithmes', [('a6d5ec1e', 3), ('3907ac69', 3)], []),
    (P2, 'Croissance et décroissance exponentielles', 'Cours', [], ['H1', 'H2', 'H3']),
    (P2, 'Croissance et décroissance exponentielles', 'Méthodes', [], ['I1', 'I2', 'I3']),
    (P2, 'Croissance et décroissance exponentielles', 'Applications',
     [('ca8f40c2', 2), ('22141fa4', 3), ('245b4eb1', 2), ('6c83bcee', 2), ('33098914', 1)], []),
    (P2, 'Croissance et décroissance exponentielles', 'Problèmes', [], ['J1', 'J2', 'J3']),
    ('BILAN', P2, 'Bilan 2'),
]

NEUFS = {}
for chemin in sorted(glob.glob(os.path.join(LOT, '*.json'))):
    f = json.load(open(chemin, encoding='utf8'))
    lettre = os.path.basename(chemin).split('-')[0]
    NEUFS[lettre] = {'id': f['id'], 'titre': f['title'], 'carte': bool(f.get('options', {}).get('courseCard')),
                     'variations': len(f['variations']), 'noeud': f['rangement']['noeud']}
assert len(NEUFS) == 30


def modele(k):
    if k in NEUFS:
        return NEUFS[k]
    i, t = PUBLIES[k]
    return {'id': i, 'titre': t, 'carte': False, 'noeud': NOEUD_PUBLIE[k]}


def notion(chemins):
    """Plus petit nœud commun ; la branche seule (« Fonctions ») = aucune notion."""
    parts = [c.split(' > ') for c in chemins]
    commun = []
    for niveau in zip(*parts):
        if len(set(niveau)) != 1:
            break
        commun.append(niveau[0])
    return (None, None) if len(commun) < 2 else (commun[-1], NOEUDS[' > '.join(commun)])


utilises = set()
sortie, tranche = [], []
for entree in SERIES:
    if entree[0] == 'BILAN':
        _, partie, titre = entree
        # Un exemplaire de chaque modèle évaluable de la tranche (ni algorithme, ni démonstration, ni carte)
        vus, items, groupes = set(), [], []
        for typ, groupe, its in tranche:
            groupes.append(RANGEMENT[groupe])
            if typ in ('Algorithmes', 'Démonstrations'):
                continue
            for m, _ in its:
                if not m['carte'] and m['id'] not in vus:
                    vus.add(m['id'])
                    items.append((m, 1))
        nom, nid = notion(groupes)
        sortie.append({'title': f'1ère Spé · {partie} · {titre}', 'series_type': 'review', **({'notion': nom} if nom else {}),
                       'notion_node_id': nid, 'group_name': None, 'part_name': partie, 'form': 'interactive',
                       'items': items})
        tranche = []
        continue
    partie, groupe, typ, publies, neufs = entree
    items = [(modele(k), n) for k, n in publies]
    items += [(NEUFS[l], 1 if NEUFS[l]['carte'] else min(2, NEUFS[l]['variations'])) for l in neufs]
    utilises.update(k for k, _ in publies)
    utilises.update(neufs)
    tranche.append((typ, groupe, items))
    st, form = TYPES[typ]
    nom, nid = notion([RANGEMENT[groupe]])
    sortie.append({'title': f'1ère Spé · {groupe} · {typ}', 'series_type': st, **({'notion': nom} if nom else {}),
                   'notion_node_id': nid, 'group_name': groupe, 'part_name': partie, 'form': form, 'items': items})

assert utilises == set(PUBLIES) | set(NEUFS), (set(PUBLIES) | set(NEUFS)) - utilises
for s in sortie:
    s['items'] = [{'modele': m['titre'], 'templateId': m['id'], 'quantity': n, 'delay': 0} for m, n in s['items']]

fichier = {
    'modeleDeChapitre': {'titre': 'Modéliser un phénomène explosif : la fonction exponentielle',
                         'id': 'e1405a47-2aeb-46a5-891f-9cdf6a6a209c'},
    'grade': '1_SPE',
    'niveauxAcceptes': ['1_GEN'],
    'series': sortie,
}
with open(SORTIE, 'w', encoding='utf8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
total = 0
for s in sortie:
    q = sum(it['quantity'] for it in s['items'])
    total += q
    print(f"{s['title']:<72} {s['series_type']:<12} {s.get('notion') or '—':<44} {q:>3} q.")
print(len(sortie), 'séries,', total, 'questions')
