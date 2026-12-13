"""Fichier des 25 séries (+ 2 de Préparation) de « Calculer angles et longueurs dans tout triangle : le produit
scalaire » (1re spé), d'après la composition validée et la phase 0 du lot des 18 modèles neufs (journal
`docs/wip/series-1spe-produit-scalaire-progress.md`).

Usage : python3 docs/wip/questions/series-1spe-produit-scalaire-fichier.py <worktree>
  - composition : series-1spe-produit-scalaire-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/1spe-series-produit-scalaire/ (id écrit par create-questions).
Règles : neuf ×2 (au plus son nombre de variations ; F1 ×4, comme la composition), carte ×1 ; bilan = un exemplaire
de chaque existant prévu par la composition + les neufs évaluables listés (à choix ou à case ; ni carte, ni étapes
à ranger). Écrit scripts/series/chapitres/1_SPE-produit-scalaire.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-1spe-produit-scalaire-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '1ère Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'expressions du produit scalaire': '3779c173-0f56-45f8-9c44-0e4b841c5fb1',
    'propriétés': 'b5b42982-2c36-44bf-a658-8a2d4ae6e941',
    'angles et longueurs': '35cfd263-d25e-4680-ae51-471ef852b8ac',
    'lieux de points': '26b15bc5-3885-432e-9cb7-518da9d73fd0',
    'Produit scalaire': '13322c55-ec45-43c5-9c84-3fb034df583e',
}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '044a3ae3': ('044a3ae3-c54a-4521-9265-3997fcc6b0d2', 'Cercle de diamètre [AB]'),
    '09007e44': ('09007e44-463a-4d1f-ad89-c1e3979d9c1a', 'Base orthonormée'),
    '1608d73f': ('1608d73f-d249-4bc2-ae97-1ff921374854', 'Développement de ‖u + v‖²'),
    '18ff9913': ('18ff9913-6be9-4a42-9df2-bdb31751af30', "Aire d'un triangle avec le produit scalaire"),
    '1ef71e63': ('1ef71e63-9a41-4846-b499-a4b5db3f3122', 'Développement de ‖u − v‖²'),
    '22d947f4': ('22d947f4-1093-44d1-8d58-96a976520fb7', 'Calculer une longueur avec Pythagore'),
    '24ca7584': ('24ca7584-1de6-49e7-91df-8717989efc53', 'Produit scalaire en base orthonormée'),
    '2bfbf2fc': ('2bfbf2fc-e7dc-4fd9-ab50-0cb3e7f5d402', 'Vecteurs orthogonaux'),
    '4664114e': ('4664114e-75cb-4907-a97a-2c5be1845e99', 'Calculer avec la loi des sinus'),
    '4f8c7b91': ('4f8c7b91-af59-46f3-8ec3-b2f6e9a72c53', 'Produit scalaire et cosinus'),
    '52a3ad9b': ('52a3ad9b-a6af-4e19-a4fe-dcb4806df355', "Caractérisation de l'orthogonalité"),
    '576e8aed': ('576e8aed-3ea2-4bdd-8584-89d247fd3f03', 'Distance entre deux points'),
    '57c73be1': ('57c73be1-c98c-45a0-8828-94987041ab60', 'Calculer une longueur ou un angle (trigonométrie)'),
    '5a97d95a': ('5a97d95a-8d28-40d6-a64c-79dbad34bc63', 'Coordonnées du vecteur AB'),
    '6058963e': ('6058963e-3c10-4140-94a4-26f008dbe11f', 'Produit scalaire : résoudre un problème géométrique'),
    '6ba40e95': ('6ba40e95-f8d6-4843-b109-f311423b6bcc', 'Symétrie du produit scalaire'),
    '71205949': ('71205949-5fdf-42a3-8761-76b3fef8f33a', "Formule d'Al-Kashi"),
    '721324f9': ('721324f9-6ab3-4f62-b22e-103b9eb71fda', 'Al-Kashi : calculer une longueur'),
    '74363137': ('74363137-8fef-4a59-bb0a-ce1c0908198f', "Norme d'une somme ou d'une différence"),
    '7bf472bc': ('7bf472bc-fcc9-436c-bc49-931990208941', 'Produit scalaire et projection orthogonale'),
    '8bc17308': ('8bc17308-837f-4cec-b474-41060efcaea9', 'Norme en base orthonormée'),
    '9af16245': ('9af16245-83f4-4838-8ca5-6ebc5451dc32', "Critère d'orthogonalité en base orthonormée"),
    '9c7f7ef0': ('9c7f7ef0-8491-4ce9-a52c-80bcf907845f', 'Produit scalaire par projection orthogonale'),
    'a6f0ca3f': ('a6f0ca3f-e981-479d-80f4-3ce032c93b80', 'Ensemble des points M tels que MA·MB = k'),
    'affe59f7': ('affe59f7-3de6-4f30-89ce-33486ed01fcf', 'Produit scalaire à partir de trois normes'),
    'b4a813ae': ('b4a813ae-47d2-46bf-97f5-2a011cb3f67e', 'Produit scalaire par projection sur une figure graduée'),
    'b73923a1': ('b73923a1-ed5a-49b0-ba69-6e389e28cec3', 'Choisir la méthode dans une figure usuelle'),
    'ba8ae428': ('ba8ae428-e22b-4b01-b3d7-9d42af96a6c3', "Produit scalaire avec les normes et l'angle"),
    'bf5dadf6': ('bf5dadf6-ba11-4fbb-a527-014f59e3145a', 'Angle de deux vecteurs'),
    'cf08f061': ('cf08f061-198f-4432-a312-f903ca7cd5bf', "Norme d'un vecteur"),
    'd33f98d5': ('d33f98d5-f76d-40d2-b17d-7113ed420053', "Démontrer que les hauteurs d'un triangle sont concourantes"),
    'd43747e1': ('d43747e1-9d41-431f-b5de-62d365792469', 'Coordonnées et produits scalaires'),
    'd4db2207': ('d4db2207-e392-4b3b-8973-3656a4ab4642', 'Démontrer que les médianes concourent au centre de gravité'),
    'd520539a': ('d520539a-4d14-492d-8d85-a303a6c30798', 'Bilinéarité du produit scalaire'),
    'd787d8c0': ('d787d8c0-6f5a-45d0-84de-73b887f81bc8', 'Produit scalaire avec les normes'),
    'dbd5debf': ('dbd5debf-38d2-48f3-ae13-05701f5b09fc', "Écrire cos, sin ou tan d'un angle"),
    'dbdf02be': ('dbdf02be-9dbe-4b9a-97ff-3ab197135785', "Démontrer l'ensemble des points M tels que MA·MB = 0"),
    'e25be0a4': ('e25be0a4-332a-466d-9972-3bcfd51fff4d', 'Produit scalaire sur un quadrillage'),
    'e8011f4e': ('e8011f4e-72fe-4419-8ba2-6956775ce5f7', "Démontrer la formule d'Al-Kashi"),
    'ed2c1c0b': ('ed2c1c0b-800d-42a8-9026-61299ebb4fca', "Droite d'Euler dans un repère"),
    'f114cc04': ('f114cc04-91c1-45e7-ab55-5c51340ec1e9', 'Produit scalaire dans un parallélogramme'),
    'f2cc01fc': ('f2cc01fc-a317-4052-92d9-2c9f67255a14', 'Orthogonaux ou non ?'),
    'f7c15433': ('f7c15433-a944-4440-bb42-4a2f899e5f06', 'Al-Kashi : calculer un angle'),
    'fe407c88': ('fe407c88-478d-419e-aa02-8b3c8e1a917a', 'Produit scalaire avec les coordonnées'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1), d'après leur lettre
NEUFS_PAR_SERIE = {1: ['A1', 'A2'], 3: ['B1'], 5: ['C1', 'C2'], 7: ['D1'], 8: ['D2', 'D3'], 11: ['E1', 'E2'],
                   13: ['F1'], 15: ['G1'], 16: ['G2', 'G3'], 20: ['H1', 'H2'], 23: ['J1', 'J2']}
QUANTITE = {'F1': 4}
# Bilans : les neufs évaluables à choix ou à case de la partie (composition)
NEUFS_PAR_BILAN = {10: ['A2', 'C1', 'D2'], 19: ['E1', 'F1', 'G2'], 25: ['H1', 'J1', 'J2']}
ETAPES = {'D3', 'G3'}  # étapes à ranger : jamais en bilan
SANS_BILAN = ('proofs', 'algorithms')

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/1spe-series-produit-scalaire/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')),
                                      len(d['variations']))
assert len(neufs) == 18, len(neufs)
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

doc = {'modeleDeChapitre': {'titre': 'Calculer angles et longueurs dans tout triangle : le produit scalaire',
                            'id': '62cbc583-86ab-46a9-8d85-83194574a28c'},
       'grade': '1_SPE', 'niveauxPreparation': ['2', '3', '4'], 'series': series}
out = W + '/scripts/series/chapitres/1_SPE-produit-scalaire.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
