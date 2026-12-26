"""Fichier des 19 séries (18 + 1 de Préparation) de « Répéter une expérience : l'indépendance » (1re générale),
d'après la composition validée (2026-12-17) et le lot des 7 modèles neufs (publiés le 2026-12-18).

Usage : python3 docs/wip/questions/series-1gen-independance-fichier.py <worktree>
  - composition : series-1gen-independance-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (lecture seule, 2026-12-18), ci-dessous ;
  - modèles neufs : scripts/questions/1gen-series-independance/ (id écrit par create-questions).
Écrit scripts/series/chapitres/1_GEN-independance.json.

Bilan d'une partie : ses modèles existants (composition), puis les modèles neufs de BILAN_NEUFS, une fois chacun.
Cartes neuves (C1, C2) : une carte (quantité 1).
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-1gen-independance-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-18)
NOEUDS = {'Probabilités conditionnelles': '87b911ae-e40a-4459-b9cc-a6fd1115c8b2',
          'arbres pondérés': 'fa23577f-a1a8-45da-bff7-c073fed2e3f3',
          'indépendance': '96c1d264-f14d-4d20-b385-bfc5b4fc131b',
          'épreuves indépendantes successives': '7f3ef718-852b-456a-bd02-ae574e6a69dc'}
# Modèles existants retenus (prod, publiés, 2026-12-18) : id, titre, nombre de variations
EX = {
    '114abeb8': ('114abeb8-7b9c-4d46-9d1f-dbffb5e0ffed', 'Cours : indépendance et évènements contraires', 3),
    '1317fe6f': ('1317fe6f-4f23-4658-96f8-599f05d3c222', "Méthode : d'un énoncé à l'arbre, quel premier niveau ?", 3),
    '1cfc575d': ('1cfc575d-e122-406d-9b4e-60556d3260a5', "Probabilité d'un chemin dans un arbre pondéré", 4),
    '209861fb': ('209861fb-4b54-4b30-8a54-c264d024d258', 'Méthode : calculer une probabilité « inverse » (étapes)', 2),
    '21f42c7f': ('21f42c7f-82bc-4204-b294-cb9658bcfd8e', 'Indépendance de deux événements', 2),
    '22332630': ('22332630-20c6-4f63-9929-5c455c62a62d', 'Probabilité lue sur le tableau', 2),
    '23b6bb77': ('23b6bb77-a9b6-4276-afe3-199aee6b2548', 'Méthode : quelle probabilité est demandée ?', 4),
    '247fddd1': ('247fddd1-1467-46db-888a-0871b02617c5', 'Évènement contraire', 7),
    '253004ec': ('253004ec-e083-4bfb-b5bd-f10a170db144', "Cours : probabilité d'un chemin dans un arbre pondéré", 3),
    '2745226e': ('2745226e-c500-47f1-9f17-281aeace0a50', 'Méthode : dans un tableau croisé, quelle division ?', 3),
    '289a085b': ('289a085b-f715-4efe-8765-13ee57d30ce8', 'Probabilité conditionnelle et intersection : P(A ∩ B) = P(A) × P_A(B)', 6),
    '2c0bc696': ('2c0bc696-a8ad-4fd0-be34-b61637a6b620', "Probabilités dans un tableau d'effectifs", 4),
    '2c116f4d': ('2c116f4d-d7ef-4d8c-8114-9f113a983c4c', "Contrôle qualité : d'où vient la pièce défectueuse ?", 3),
    '2d926c62': ('2d926c62-980a-4f7b-b176-14da96433a43', 'Cours : énoncer la définition de la probabilité conditionnelle', 2),
    '2f4f4ae0': ('2f4f4ae0-9bfc-43ae-84d3-e2f2c941af46', "Probabilité lue sur l'arbre", 2),
    '31096bae': ('31096bae-515c-40e9-8305-000c28258afb', 'Traduire un énoncé en notations de probabilités', 5),
    '36010981': ('36010981-8f6b-4b95-bc86-4fcbf87be4ac', "Probabilité d'une réunion d'événements indépendants", 2),
    '38fe4cd5': ('38fe4cd5-90ad-446d-a2cc-936faa2dde13', 'Arbre de deux épreuves indépendantes', 2),
    '4016b05c': ('4016b05c-f6cf-4fe1-a1e8-19067a57a931', 'Tableau croisé : probabilités conditionnelles sachant A', 3),
    '406224a9': ('406224a9-22e5-4f95-b70d-65be50c5885f', 'Méthode : un pourcentage, quelle probabilité ?', 5),
    '42bb2d66': ('42bb2d66-4559-4a1b-8124-de6977fbb0b1', 'Arbre de trois épreuves de Bernoulli', 2),
    '462d5ee0': ('462d5ee0-b8f9-40b3-9087-3194b3b20bb7', 'Méthode : que calculer avec P(A) et P(A ∩ B) ?', 3),
    '4bd92a32': ('4bd92a32-9a02-4420-a5e0-3975562135dc', 'Marche aléatoire sur une droite graduée', 3),
    '526ea067': ('526ea067-42c0-4eae-82a6-678a503374ca', 'Cours : définition de la probabilité conditionnelle', 3),
    '56a8a031': ('56a8a031-4d22-41fa-a156-1962f2c7e903', 'Cours : vrai ou faux sur les épreuves indépendantes (3e)', 4),
    '5ba712bc': ('5ba712bc-fda7-4d3c-80ee-b2aa8de6cc4f', 'Formule des probabilités totales', 4),
    '69a05f98': ('69a05f98-9dd9-4ce5-b23e-5376e85fbbaf', "Probabilité « inverse » à partir d'un arbre", 4),
    '6d12829c': ('6d12829c-d1fd-42b5-b2c6-1d4259a7258f', "Cours : l'indépendance en mots", 3),
    '6dd2f133': ('6dd2f133-e203-4cf6-a422-6a0e716203f3', "Construire un arbre pondéré à partir d'un énoncé", 2),
    '72267870': ('72267870-9303-4a64-8368-f9f1582ad63d', "Carte : réunion et intersection d'évènements", 1),
    '73bbca44': ('73bbca44-243c-42d8-bc56-a8b1a530ff21', 'Cours : « et », « parmi », « sachant »', 4),
    '77d6fedc': ('77d6fedc-1643-4451-a685-2451dc1616cb', 'Parmi les… : modéliser un tableau croisé ou un sondage', 3),
    '82e6baff': ('82e6baff-f309-47a6-be10-c43acb9a92e0', 'Compléter le tableau de deux épreuves', 2),
    '832ca79c': ('832ca79c-006d-41bf-b2e0-e435abf1b0f6', "Cours : ce que porte une branche d'un arbre pondéré", 3),
    '8513366b': ('8513366b-a697-4d90-a072-e5f5ce496e9e', 'Méthode : que calculer avec P(A) et P_A(B) ?', 3),
    '85f4e5b0': ('85f4e5b0-8be9-4e1a-a10e-4f8dd49e27c0', 'Cours : vrai ou faux sur la probabilité conditionnelle', 4),
    '94b22887': ('94b22887-26db-491d-aa5e-ca3f828eafb7', 'Faux positifs : P_M(T) ou P_T(M)', 2),
    '964ccd10': ('964ccd10-626b-4460-94e8-a83402b4888a', "Cours : vrai ou faux sur la réunion et l'intersection", 4),
    '9d7c4d98': ('9d7c4d98-c7fe-4c2e-8993-d162294e1dde', "Compléter une branche d'un arbre pondéré", 3),
    'a9c71276': ('a9c71276-30e3-406f-8082-248cce389824', 'Test de dépistage', 2),
    'ab35bb06': ('ab35bb06-4828-4574-969b-25364b1d3c04', "Indépendance lue sur un tableau d'effectifs", 3),
    'ad1e88e2': ('ad1e88e2-3ccb-4f7b-9845-46a7009e0f14', 'Cours : formule du produit', 4),
    'b28f4a68': ('b28f4a68-de95-4437-9e5a-c423fce38ead', 'Construire un arbre pondéré', 1),
    'b535b8fd': ('b535b8fd-1ae5-414d-b20d-964936a307f2', 'Succession de plusieurs épreuves indépendantes', 3),
    'cd2ffd9b': ('cd2ffd9b-287b-4409-9384-9060b5ad3fe0', 'Probabilité de A ou B, de A et B', 7),
    'cf548ea1': ('cf548ea1-2333-42f8-8d6c-e5af54f2b492', "Tableau croisé : intersection et probabilité d'un événement", 2),
    'd5780995': ('d5780995-4cd1-49f9-af54-45edca0a27b8', 'Deux épreuves indépendantes : « au moins une fois »', 2),
    'd7507e78': ('d7507e78-4041-441a-82fc-40de926f92cc', 'Probabilité conditionnelle sur un arbre', 3),
    'd8c9cb60': ('d8c9cb60-e9c5-4f38-a8d9-b5c2b83de908', "Probabilités d'une répétition (n ⩽ 4)", 3),
    'e4f23d67': ('e4f23d67-02c1-417d-b595-c8a9940e1563', 'Cours : probabilité conditionnelle dans un tableau croisé', 3),
    'e88df3bb': ('e88df3bb-117f-4a9a-aa9e-aa6af3fb5160', 'Cours : comment justifier que deux évènements sont indépendants', 3),
    'ebe7e788': ('ebe7e788-3fdc-4d48-8429-ecc959f35349', "Tester l'indépendance de deux événements", 3),
    'f11b9fd9': ('f11b9fd9-defb-41a2-99ec-c9efe185716f', 'Cours : la règle du nœud dans un arbre pondéré', 3),
    'f1a41dfa': ('f1a41dfa-7d8e-42df-817f-fa401c1f0594', 'Cours : probabilité du contraire sachant A', 2),
    'f2ed0ea0': ('f2ed0ea0-e285-49fc-93df-9e388cc36eb0', 'Répéter une épreuve de Bernoulli', 2),
    'f3e68e4b': ('f3e68e4b-9855-4e91-bc0d-7363b7650b86', 'Tableau croisé : probabilité de A sachant B', 1),
    'f601bd17': ('f601bd17-4dcc-42fa-b14b-6ed5e32f8607', 'Cours : indépendants ou incompatibles ?', 4),
    'fe6f5606': ('fe6f5606-df06-43c5-882f-afbe0430be0a', "Compléter l'arbre de deux épreuves", 2),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/1gen-series-independance/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'])
assert len(neufs) == 7, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    ident, titre, nv = EX[id8]
    if v:
        assert all(0 <= k < nv for k in v[0]), (titre, v[0], nv)
    else:
        assert q <= nv, (titre, q, nv)
    return item(ident, titre, q, v[0] if v else None)


def neuf(cle, q):
    return item(*neufs[cle], max(q, 1))


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    items = [existant(m) for m in s['m']]
    if type_ == 'review':
        items += [neuf(c, 1) for c in COMPO.BILAN_NEUFS[p]]
    else:
        items += [neuf(c, COMPO.NEUFS[c]) for c in COMPO.neufs_de(s)]
    series.append({'title': COMPO.titre(s), 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {c for s in S for c in COMPO.neufs_de(s)}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': prep['titre'], 'section': 'Préparation', 'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': "Répéter une expérience : l'indépendance",
                            'id': '2410d7cc-4c64-4937-b38f-fce28f6cb667'},
       'grade': '1_GEN', 'niveauxAcceptes': ['1_SPE', '2', '3'], 'niveauxPreparation': ['2', '3'],
       'series': series}
out = W + '/scripts/series/chapitres/1_GEN-independance.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
