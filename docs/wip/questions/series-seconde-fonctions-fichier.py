"""Écrit scripts/series/chapitres/2-notion-de-fonction.json à partir de la composition validée
(docs/wip/questions/series-seconde-fonctions-composition.py, validée par David le 2026-12-13) et des
16 modèles neufs (scripts/questions/2-series-fonctions/, publiés le 2026-12-13).

Ids des modèles existants et des nœuds : relevés en prod (lecture seule) le 2026-12-13.

Usage : python3 docs/wip/questions/series-seconde-fonctions-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-fonctions-composition.py'
NEUFS = 'scripts/questions/2-series-fonctions'
SORTIE = 'scripts/series/chapitres/2-notion-de-fonction.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod
EXISTANTS = {
    'cb545bd7': ('cb545bd7-befe-4bec-94f2-1fe37328b73b', 'Produire une formule'),
    '406fd9a8': ('406fd9a8-ad71-4c24-ab35-5029ddc1b18b', 'Résoudre graphiquement une équation f(x) = g(x)'),
    'cc88ebd3': ('cc88ebd3-411a-4a86-80f9-084b9840f863', 'Déterminer graphiquement des images'),
    '7c7b7593': ('7c7b7593-a9c3-409f-bb1d-eaa9d6dacd84', 'Calculer une image ou un antécédent avec une formule'),
    'd820232a': ('d820232a-62a0-422f-9c08-33b279258af1', 'Image et antécédent'),
    '6897aa8b': ('6897aa8b-6685-4a6a-95ff-25c155e1578d', 'Traduire f(a) = b avec image et antécédent'),
    'ddc60d24': ('ddc60d24-ddce-473b-8e23-58af62ec8b78', "Coordonnées d'un point de la courbe"),
    '9723b1e4': ('9723b1e4-ff05-4b08-961a-5207bc879cce', "Ensemble de définition d'un quotient"),
    'e678f1d0': ('e678f1d0-9b29-4829-a3fa-96420eb9cff2', 'Formule, tableau et graphique'),
    '8d46dd50': ('8d46dd50-34ea-4504-b92f-d269a84f0179', 'Appeler une fonction Python'),
    'db8b5dc8': ('db8b5dc8-2d2d-41ed-9af5-a4f5551c6aaa', 'Un couple appartient-il à A × B ?'),
    'fa0c8afd': ('fa0c8afd-e769-4717-ae69-a8c96f9cca27', 'Employer « en fonction de »'),
    'da04078f': ('da04078f-0afb-4ca3-910e-45cb480e3b48', 'Fonction Python à un ou plusieurs arguments'),
    '6ad254b4': ('6ad254b4-69c3-49db-9541-fa921964cefc', 'Formule, tableau de valeurs, courbe'),
    'e4784c78': ('e4784c78-13d5-49ac-b50b-b07efca03d19', 'Lire une fonction Python plus complexe'),
    '42c19a19': ('42c19a19-4533-4dc5-81a3-2dba70b5cdb4', "Point d'une courbe : image et antécédent"),
    '0eb2056b': ('0eb2056b-1888-4206-adde-9a6fbb684594', "Point au-dessus, sur ou en dessous d'une courbe"),
    '7efd2e76': ('7efd2e76-f27c-4b9c-b8f0-71dfa86265e2', 'Résoudre graphiquement une inéquation f(x) < g(x)'),
    '6afa0305': ('6afa0305-d8cd-4847-88e9-36ab8c21a26e', 'Écrire une fonction simple en Python'),
    '2d014bcb': ('2d014bcb-a938-4674-b221-33225a7ef903', 'Modéliser une situation par une fonction affine'),
    '95ee57c8': ('95ee57c8-4e16-4554-add5-cb8f72ee6f28', 'Résoudre graphiquement une inéquation f(x) < k sur une courbe'),
    '17809937': ('17809937-5109-4af9-87a6-988f33bb33fc', 'Déterminer graphiquement des antécédents'),
    '345beb60': ('345beb60-d98f-4392-8470-cfe1414a6e03', "Lire l'ensemble de définition sur une courbe"),
    'bcfbf5f8': ('bcfbf5f8-367e-4927-8041-489acaeb9831', 'Un point est-il sur la courbe ? (par le calcul)'),
    'af6aa5ef': ('af6aa5ef-764d-4c7b-9c18-16cbdbd36050', 'Calculer f(n + 1)'),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'Généralités sur les fonctions': 'acb6a17e-fce8-4647-86bc-972dfdad0c8f',
    'Fonctions Python': '6b00cf7d-3928-4080-a857-e5a3fff307c0',
    'images et antécédents': '233d6b1b-cfd9-4fd6-9655-209506598322',
    'ensemble de définition': 'f097a63d-e748-4282-99b0-a06239c4b97d',
    'appartenance à une courbe': '21894096-a555-414a-b94f-9a77cf5bdfa8',
    'équations et inéquations f(x) = k': 'f3e4bee0-dc79-4d45-9ad2-540640df7c3b',
}

# Modèles neufs : préfixe du fichier → (id, titre)
NEUF = {}
for f in sorted(glob.glob(os.path.join(NEUFS, '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    NEUF[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])

# Modèles neufs de chaque série (phase 0 validée), placés en tête : (préfixe, quantité)
NEUFS_PAR_SERIE = {
    0: [('A1', 1), ('A2', 2)],
    1: [('B3', 2), ('B4', 2)],
    3: [('C5', 1), ('C6', 2)],
    5: [('D7', 1)],
    6: [('E8', 3)],
    9: [('A2', 1), ('B3', 1), ('B4', 1), ('C6', 1), ('E8', 1)],
    10: [('F9', 1), ('F10', 2)],
    11: [('G11', 2), ('G12', 2)],
    12: [('H13', 1), ('H14', 1)],
    13: [('I15', 2), ('I16', 2)],
    14: [('F10', 1), ('G11', 1), ('G12', 1), ('H13', 1), ('H14', 1), ('I15', 1), ('I16', 1)],
}

TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}


def item(idt, titre, q):
    return {'modele': titre, 'templateId': idt, 'quantity': q, 'delay': 0}


series = []
for i, s in enumerate(S):
    typ, forme = TYPES[s['t']]
    items = [item(*NEUF[p], q) for p, q in NEUFS_PAR_SERIE.get(i, [])]
    items += [item(*EXISTANTS[k], q) for k, q in s['m']]
    titre = (f"{COURT} · {s['p']} · Bilan" if s['t'] == 'Bilan'
             else f"{COURT} · {s['g']} · {s['t']}")
    series.append({'title': titre, 'series_type': typ, 'notion': s['r'],
                   'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
                   'form': forme, 'items': items})
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [item(*EXISTANTS[k], q) for k, q in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Décrire une dépendance : la notion de fonction',
                         'id': 'cba078c0-df82-4a8c-bc3f-8be528108081'},
    'grade': '2',
    'niveauxAcceptes': ['3'],
    'niveauxPreparation': ['5', '4', '3'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
for s in series:
    print(f"  {sum(it['quantity'] for it in s['items']):>3}  {s['title']}")
