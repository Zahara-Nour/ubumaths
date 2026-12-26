"""Écrit scripts/series/chapitres/2-probabilites.json à partir de la composition validée
(docs/wip/questions/series-seconde-probabilites-composition.py, validée par David le 2026-12-16) et des
7 modèles neufs (scripts/questions/2-series-probabilites/).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-17.

Usage : python3 docs/wip/questions/series-seconde-probabilites-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-probabilites-composition.py'
NEUFS = 'scripts/questions/2-series-probabilites'
SORTIE = os.environ.get('SORTIE', 'scripts/series/chapitres/2-probabilites.json')
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod (tous publiés) le 2026-12-17
EXISTANTS = {
    '0a1ff14f': ('0a1ff14f-ac73-4b9e-ab4c-a4d465c78e76', "Cardinal d'une réunion"),
    '1317fe6f': ('1317fe6f-4f23-4658-96f8-599f05d3c222', "Méthode : d'un énoncé à l'arbre, quel premier niveau ?"),
    '1ade63d6': ('1ade63d6-83b2-4e9d-9a55-337e3e758134', 'Observer la loi des grands nombres en Python'),
    '1b8ae7a8': ('1b8ae7a8-c66c-4856-b099-f945290b520c', "Loi d'un dé truqué"),
    '1cfc575d': ('1cfc575d-e122-406d-9b4e-60556d3260a5', "Probabilité d'un chemin dans un arbre pondéré"),
    '23b6bb77': ('23b6bb77-a9b6-4276-afe3-199aee6b2548', 'Méthode : quelle probabilité est demandée ?'),
    '23ceafb0': ('23ceafb0-61ea-4ce8-9e38-7a3e1f1a0dd1', "Construire un tableau croisé d'effectifs"),
    '247fddd1': ('247fddd1-1467-46db-888a-0871b02617c5', 'Évènement contraire'),
    '253004ec': ('253004ec-e083-4bfb-b5bd-f10a170db144', "Cours : probabilité d'un chemin dans un arbre pondéré"),
    '2745226e': ('2745226e-c500-47f1-9f17-281aeace0a50', 'Méthode : dans un tableau croisé, quelle division ?'),
    '289a085b': ('289a085b-f715-4efe-8765-13ee57d30ce8', 'Probabilité conditionnelle et intersection : P(A ∩ B) = P(A) × P_A(B)'),
    '2c0bc696': ('2c0bc696-a8ad-4fd0-be34-b61637a6b620', "Probabilités dans un tableau d'effectifs"),
    '2d926c62': ('2d926c62-980a-4f7b-b176-14da96433a43', 'Cours : énoncer la définition de la probabilité conditionnelle'),
    '302655b9': ('302655b9-3be3-485c-9d68-0a5fcf49dad4', 'Stabilisation des fréquences'),
    '31096bae': ('31096bae-515c-40e9-8305-000c28258afb', 'Traduire un énoncé en notations de probabilités'),
    '38fe4cd5': ('38fe4cd5-90ad-446d-a2cc-936faa2dde13', 'Arbre de deux épreuves indépendantes'),
    '4016b05c': ('4016b05c-f6cf-4fe1-a1e8-19067a57a931', 'Tableau croisé : probabilités conditionnelles sachant A'),
    '406224a9': ('406224a9-22e5-4f95-b70d-65be50c5885f', 'Méthode : un pourcentage, quelle probabilité ?'),
    '462d5ee0': ('462d5ee0-b8f9-40b3-9087-3194b3b20bb7', 'Méthode : que calculer avec P(A) et P(A ∩ B) ?'),
    '526ea067': ('526ea067-42c0-4eae-82a6-678a503374ca', 'Cours : définition de la probabilité conditionnelle'),
    '52796a6c': ('52796a6c-7be5-49f7-a01b-489c646db95e', 'Urne numérotée : dénombrer, retrouver un effectif'),
    '5676627b': ('5676627b-3989-438c-9c54-5002c0cd7e21', "Complémentaire d'un ensemble fini"),
    '6ddd7dfc': ('6ddd7dfc-891d-4173-b33e-b52049325622', 'Deux tirages sans remise'),
    '6df4332a': ('6df4332a-e12f-4b17-a619-d67517f8504e', 'Carte : la stabilisation des fréquences'),
    '6f76aeac': ('6f76aeac-4b39-484b-9d2d-56512002dab8', "Se servir d'une probabilité estimée par une fréquence"),
    '72267870': ('72267870-9303-4a64-8368-f9f1582ad63d', "Carte : réunion et intersection d'évènements"),
    '73bbca44': ('73bbca44-243c-42d8-bc56-a8b1a530ff21', 'Cours : « et », « parmi », « sachant »'),
    '776c4918': ('776c4918-08a1-4208-a898-8af3f4cccf79', 'A privé de B'),
    '77d6fedc': ('77d6fedc-1643-4451-a685-2451dc1616cb', 'Parmi les… : modéliser un tableau croisé ou un sondage'),
    '78dcb478': ('78dcb478-bcde-4234-99bf-4f396d1511e6', 'Une probabilité est comprise entre 0 et 1'),
    '7953dcfc': ('7953dcfc-bedc-465e-9abe-b8db19647d7e', 'Loi des grands nombres'),
    '82607a3c': ('82607a3c-e94d-4b1f-9dd5-14657299ae8a', 'Répéter en Python une fonction qui renvoie un nombre aléatoire'),
    '832ca79c': ('832ca79c-006d-41bf-b2e0-e435abf1b0f6', "Cours : ce que porte une branche d'un arbre pondéré"),
    '84f79eda': ('84f79eda-d97f-4b24-975e-c4dd25f62dbc', 'Méthode : estimer une probabilité par une fréquence'),
    '8513366b': ('8513366b-a697-4d90-a072-e5f5ce496e9e', 'Méthode : que calculer avec P(A) et P_A(B) ?'),
    '85f4e5b0': ('85f4e5b0-8be9-4e1a-a10e-4f8dd49e27c0', 'Cours : vrai ou faux sur la probabilité conditionnelle'),
    '92efdd46': ('92efdd46-a36b-4f98-bf7b-67f3820c5e1f', 'Programmer en Python une expérience aléatoire'),
    '94b22887': ('94b22887-26db-491d-aa5e-ca3f828eafb7', 'Faux positifs : P_M(T) ou P_T(M)'),
    '994437aa': ('994437aa-6626-4a78-8b6b-f195bb985e9b', 'Notations Ā et E \\ A'),
    '9d7c4d98': ('9d7c4d98-c7fe-4c2e-8993-d162294e1dde', "Compléter une branche d'un arbre pondéré"),
    'abd1eeb7': ('abd1eeb7-24dd-4f51-bb29-0c85223cd553', 'Contraire, réunion, intersection'),
    'ad1e88e2': ('ad1e88e2-3ccb-4f7b-9845-46a7009e0f14', 'Cours : formule du produit'),
    'b13443bb': ('b13443bb-49d2-48c9-8ea5-00501dfa06f4', 'Cours : vrai ou faux sur la stabilisation des fréquences'),
    'b28f4a68': ('b28f4a68-de95-4437-9e5a-c423fce38ead', 'Construire un arbre pondéré'),
    'b90cefd3': ('b90cefd3-8921-4f56-b763-a6235f367c29', 'Cours : inverser le conditionnement'),
    'cd2ffd9b': ('cd2ffd9b-287b-4409-9384-9060b5ad3fe0', 'Probabilité de A ou B, de A et B'),
    'cf548ea1': ('cf548ea1-2333-42f8-8d6c-e5af54f2b492', "Tableau croisé : intersection et probabilité d'un événement"),
    'd7507e78': ('d7507e78-4041-441a-82fc-40de926f92cc', 'Probabilité conditionnelle sur un arbre'),
    'e4f23d67': ('e4f23d67-02c1-417d-b595-c8a9940e1563', 'Cours : probabilité conditionnelle dans un tableau croisé'),
    'f11b9fd9': ('f11b9fd9-defb-41a2-99ec-c9efe185716f', 'Cours : la règle du nœud dans un arbre pondéré'),
    'f1a41dfa': ('f1a41dfa-7d8e-42df-817f-fa401c1f0594', 'Cours : probabilité du contraire sachant A'),
    'f3e68e4b': ('f3e68e4b-9855-4e91-bc0d-7363b7650b86', 'Tableau croisé : probabilité de A sachant B'),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'Expériences aléatoires': 'ef42f135-69a9-41ce-a7d5-9b2c5df5d0cb',
    'événements': 'bf76cfc3-c293-417c-a623-2a7cb502072a',
    'Échantillonnage': '392180f1-d2ad-492b-bec2-6a70380a9818',
    'fluctuation': '791e7312-fbcd-4fa7-a0c0-54e82300f638',
    'simulation': 'cf1c1205-9b37-4732-b98e-bec326c137a3',
    'Probabilités conditionnelles': '87b911ae-e40a-4459-b9cc-a6fd1115c8b2',
    'tableaux croisés': '621ae782-ed58-4869-83b7-39fec3edb215',
    'arbres pondérés': 'fa23577f-a1a8-45da-bff7-c073fed2e3f3',
    'inversion du conditionnement': 'b99215bd-1094-4ae1-94b0-e163661fd8bb',
}

# Modèles neufs : préfixe du fichier → (id, titre)
NEUF = {}
for f in sorted(glob.glob(os.path.join(NEUFS, '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    NEUF[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])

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


assert len(S) == 30, len(S)
assert len(NEUF) == 7, len(NEUF)
series = []
for s in S:
    typ, forme = TYPES[s['t']]
    # Modèles neufs en tête (« ecrire » de la composition), puis l'existant
    items = [item(*NEUF[p], q) for p, q, _ in s['ecrire']]
    items += [existant(m) for m in s['m']]
    if s['t'] == 'Bilan':
        titre = f"{COURT} · {s['p']} · Bilan"
    else:
        titre = f"{COURT} · {s['g']} · {s['t']}"
    series.append({'title': titre, 'series_type': typ, 'notion': s['r'],
                   'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
                   'form': forme, 'items': items})
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Ne pas se laisser piéger par un test : les probabilités conditionnelles',
                         'id': 'bdd185ce-4efd-42dd-8d02-ee05c68b4548'},
    'grade': '2',
    'niveauxAcceptes': ['3'],
    'niveauxPreparation': ['3', '4'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
for s in series:
    print(f"  {sum(it['quantity'] for it in s['items']):>3}  {s['title']}")
print('  total', sum(it['quantity'] for s in series for it in s['items']))
