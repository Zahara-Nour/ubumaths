"""Écrit scripts/series/chapitres/2-vecteurs.json à partir de la composition validée
(docs/wip/questions/series-seconde-vecteurs-composition.py, validée par David le 2026-12-13) et des
16 modèles neufs (scripts/questions/2-series-vecteurs/, publiés le 2026-12-14).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-14.

Usage : python3 docs/wip/questions/series-seconde-vecteurs-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-vecteurs-composition.py'
NEUFS = 'scripts/questions/2-series-vecteurs'
SORTIE = 'scripts/series/chapitres/2-vecteurs.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod (tous publiés)
EXISTANTS = {
    '09007e44': ('09007e44-463a-4d1f-ad89-c1e3979d9c1a', 'Base orthonormée'),
    '11bce2bf': ('11bce2bf-3ec3-46b6-a333-8f5b1e430c89', "Périmètre d'un polygone"),
    '13908afe': ('13908afe-a957-4af1-974c-5e743adcc233', "Démontrer que les médiatrices d'un triangle sont concourantes"),
    '1422eeb1': ('1422eeb1-1915-4c40-841f-5e08cffb89fb', 'Écrire un vecteur avec deux vecteurs non colinéaires'),
    '2228d79e': ('2228d79e-c5db-43e3-b896-26ea11aefbdd', 'Le vecteur nul'),
    '22e8272e': ('22e8272e-9139-4f0d-8b87-6ea1be635ad9', "Lire les coordonnées d'un vecteur sur un repère"),
    '31177044': ('31177044-256b-43e2-8a61-5003dea31b4e', "Aire d'un triangle : $\\frac{1}{2}ab\\sin\\widehat{C}$"),
    '37a1b7ab': ('37a1b7ab-94c8-4ad7-9286-934d10cc7b5f', "Milieu d'un segment et vecteurs"),
    '51192dc4': ('51192dc4-78df-4d5d-b6be-7062f456cef3', 'Représenter la somme de deux vecteurs'),
    '574142b3': ('574142b3-e610-4d4c-8506-8e77f0dfb630', 'Démontrer la formule des coordonnées du milieu'),
    '576e8aed': ('576e8aed-3ea2-4bdd-8584-89d247fd3f03', 'Distance entre deux points'),
    '583398f7': ('583398f7-dc30-4f9d-bf81-7ae39e6a0d91', "Coordonnées d'un vecteur dans une base"),
    '59f818c4': ('59f818c4-e3e0-460c-8635-857236c61b13', "Coordonnées du milieu d'un segment"),
    '5a97d95a': ('5a97d95a-8d28-40d6-a64c-79dbad34bc63', 'Coordonnées du vecteur AB'),
    '6514d084': ('6514d084-b34e-4277-9e13-c1e3e65e0b78', 'Trois points alignés ?'),
    '67c491ca': ('67c491ca-1a70-4737-bf41-6edf4dc7c5d0', "Parallélogramme, trapèze ou ni l'un ni l'autre ?"),
    '6bd8366f': ('6bd8366f-028b-4619-afc1-db1aaa24113f', 'Barycentre de deux ou trois points'),
    '435230fc': ('435230fc-81a6-40c8-bf00-7eb6246c5885', 'Cours : vecteur, vecteurs égaux et opposés'),
    '5acd7521': ('5acd7521-1d0e-4818-b290-20398fe2b4aa', 'Cours : somme de deux vecteurs et translations'),
    '787cc937': ('787cc937-5bc7-435f-9a63-7d4d0f102ea1', 'Somme de deux vecteurs'),
    '7d07b0c2': ('7d07b0c2-dfa7-45a5-997e-0309d14af3bb', "Représentants d'un vecteur"),
    '835b0d8b': ('835b0d8b-c83d-47d0-a9f3-5b6dc7224727', 'Démontrer que deux vecteurs sont colinéaires si et seulement si leur déterminant est nul'),
    '84227334': ('84227334-c406-4d8f-a25a-ca0024599ae3', 'Critère de colinéarité'),
    '8d099a87': ('8d099a87-ac26-4c0c-98fd-39cf18be69f2', "Produit d'un vecteur par un réel"),
    '930711ec': ('930711ec-0bb7-4cf0-bd78-c06140bc41c3', 'Déterminant de deux vecteurs'),
    '9bc52d3e': ('9bc52d3e-417f-42c4-b747-3e0db2997acf', "Quatrième sommet d'un parallélogramme"),
    'ac50c946': ('ac50c946-05f0-464b-a39f-323b3226293a', 'Égalité de deux vecteurs'),
    'b1b7bfc1': ('b1b7bfc1-af33-44c8-93dd-e7f18acf405d', "Démontrer que les hauteurs d'un triangle sont concourantes"),
    'b9f06686': ('b9f06686-9c65-4fe6-bb38-aa787fea30a1', "Coordonnées d'une somme de vecteurs"),
    'bd2b748e': ('bd2b748e-af03-4841-b9d2-5b14f39f9b2e', 'Démontrer que deux vecteurs sont colinéaires si et seulement si leurs coordonnées sont proportionnelles'),
    'cf08f061': ('cf08f061-198f-4432-a312-f903ca7cd5bf', "Norme d'un vecteur"),
    'd157dfb2': ('d157dfb2-3666-484d-93f9-9fe46a0e2fcf', 'Relation de Chasles'),
    'd4db2207': ('d4db2207-e392-4b3b-8973-3656a4ab4642', 'Démontrer que les médianes concourent au centre de gravité'),
    'da5554a9': ('da5554a9-71e7-46e7-92d6-b42f808a791f', 'Vecteurs colinéaires, sur la figure'),
    'dd286c93': ('dd286c93-c5f2-4938-92d8-c27855745c79', 'Représenter un vecteur dont on connaît les coordonnées'),
    'f26e24b9': ('f26e24b9-abe3-45ca-84ee-dfeea372a5ef', "Coordonnées du produit d'un vecteur par un réel"),
    'f53ad892': ('f53ad892-dba0-49b4-badb-0a3b6add8973', 'Deux droites parallèles ?'),
    'f60d5079': ('f60d5079-b957-4876-a490-5a76545b6f2e', "Nature d'un triangle ou d'un parallélogramme"),
    'ff3bd841': ('ff3bd841-6d22-40f6-a4e3-4ddc7e017905', 'Vecteurs égaux, opposés, nul'),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'égalité de vecteurs': '5cc5fd1c-d2c0-4cb9-9c5d-7caaebb65142',
    'somme et relation de Chasles': '145027b5-b412-43a2-9e90-a2b86d82438d',
    'Vecteurs': 'c3205350-1c8b-404c-bf3c-a0b59bf69318',
    'coordonnées': '2ad3ea7d-8da3-4604-9e81-494df29935b8',
    'milieu et distance': 'afb47328-0a7c-44c8-9428-80111f5caee4',
    'colinéarité': '5fed3dde-0161-484e-9f71-97a74d00bf8d',
    'Géométrie': '808d6f9c-1b5d-4796-86dd-0bdb185b34f1',
}

# Modèles neufs : préfixe du fichier → (id, titre)
NEUF = {}
for f in sorted(glob.glob(os.path.join(NEUFS, '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    NEUF[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])

# Modèles neufs de chaque série (phase 0 validée), placés en tête : (préfixe, quantité)
NEUFS_PAR_SERIE = {
    0: [('C1', 1), ('C2', 2)],
    2: [('C3', 1), ('C4', 2)],
    4: [('C5', 1), ('C6', 2)],
    6: [('C2', 1), ('C4', 1), ('C6', 1)],
    8: [('C7', 1), ('C8', 2)],
    10: [('C9', 1), ('C10', 2)],
    11: [('M1', 3)],
    13: [('C11', 1), ('C12', 2)],
    16: [('C13', 1), ('C14', 2)],
    19: [('M2', 3)],
    21: [('C8', 1), ('C10', 1), ('M1', 1), ('C12', 1), ('C14', 1), ('M2', 1)],
}

TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}


def item(idt, titre, q, variations=None):
    it = {'modele': titre, 'templateId': idt, 'quantity': q, 'delay': 0}
    if variations is not None:
        it['variations'] = variations
    return it


def existant(m):
    k, q = m[0], m[1]
    return item(*EXISTANTS[k], q, m[2] if len(m) > 2 else None)


assert len(S) == 23, len(S)
assert len(NEUF) == 16, len(NEUF)
series = []
for i, s in enumerate(S):
    typ, forme = TYPES[s['t']]
    items = [item(*NEUF[p], q) for p, q in NEUFS_PAR_SERIE.get(i, [])]
    items += [existant(m) for m in s['m']]
    if s['t'] == 'Bilan':
        titre = f"{COURT} · {s['p']} · Bilan"
    elif s['g'] == 'Pour aller plus loin':
        titre = f"{COURT} · {s['p']} · Pour aller plus loin · {s['t']}"
    else:
        titre = f"{COURT} · {s['g']} · {s['t']}"
    serie = {'title': titre, 'series_type': typ, 'notion': s['r'],
             'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
             'form': forme, 'items': items}
    series.append(serie)
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Décrire un déplacement : les vecteurs',
                         'id': '9eb23326-de05-4de3-9adf-12c17027565a'},
    'grade': '2',
    'niveauxAcceptes': ['3'],
    'niveauxPreparation': ['3'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
for s in series:
    print(f"  {sum(it['quantity'] for it in s['items']):>3}  {s['title']}")
