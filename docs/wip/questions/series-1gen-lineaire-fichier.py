"""Fichier des 24 séries (23 + 1 de Préparation) de « Ajouter la même quantité : la variation linéaire »
(1re générale), d'après la composition validée (2026-12-15) et la phase 0 du lot des 12 modèles neufs.

Usage : python3 docs/wip/questions/series-1gen-lineaire-fichier.py <worktree>
  - composition : series-1gen-lineaire-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/1gen-series-lineaire/ (id écrit par create-questions).
Écrit scripts/series/chapitres/1_GEN-variation-lineaire.json.

Bilan d'une partie : ses modèles existants (composition), puis chaque modèle neuf de la partie, une fois (aucun
neuf n'est une carte de cours).
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-1gen-lineaire-composition')
S, PREPARATION, NIVEAU = COMPO.S, COMPO.PREPARATION, COMPO.NIVEAU

W = sys.argv[1]
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {'Suites arithmétiques': '7ed1251c-fd0a-4319-8715-aeac8e2dee22',
          'terme général': '51c396af-438d-4b70-9e45-0dc7ffb39549',
          'représentation graphique': '320aaed2-0b03-4c5b-829e-8d85af280187',
          'Suites': 'bfe69202-e5bb-4f9b-9f5e-6ce92f176542',
          'expression et droite': '7e573da7-10dc-4ada-88bb-95d6efd9922b',
          "coefficient directeur et ordonnée à l'origine": 'e3f91bf9-e5d6-4edd-821c-ab6f973b7476',
          'Fonctions affines': '01303d39-dbe9-4183-b3bf-ed703598aec1',
          "Modèles d'évolution": '2e8fffa8-99c2-4048-a96a-a3311925645f',
          'seuil': 'a751dbea-ec1a-4e53-b0fc-14299cf28f91'}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '05edc72b': ('05edc72b-5253-454c-91d6-b001fa50e12c', "Motif : relation explicite"),
    '0af4bf32': ('0af4bf32-b97e-493d-bea4-917b6bbdf6f2', "Deviner le terme général à partir d'une liste des premiers termes"),
    '0e64a8b0': ('0e64a8b0-92c1-4c74-be3f-5894d7b7eba6', "Cours : sens de variation d'une suite arithmétique"),
    '103cf8d9': ('103cf8d9-a014-44d0-a4a0-08d94749a60e', "Valeur d'un placement à intérêts simples"),
    '1315d326': ('1315d326-1a4b-4abc-af93-f8ab9aeecc66', "Déterminer la raison d'une suite arithmétique"),
    '15ddcc75': ('15ddcc75-6c66-4ad1-a9e9-cd843241d006', "Déterminer une image par une fonction affine"),
    '216555e7': ('216555e7-9f28-4992-b0f4-416bc418e7da', "Tracer la représentation graphique d'une fonction affine"),
    '2e6b5733': ('2e6b5733-11ef-4cc8-bb4e-576e1c29bf17', "Méthode : montrer qu'une suite n'est pas arithmétique"),
    '337d31c3': ('337d31c3-5d6b-4bd0-b9da-f025ddb26145', "Calculer un terme d'une suite arithmétique"),
    '373fc5b4': ('373fc5b4-63af-409d-a1b9-1320ae9b3b75', "Terme général d'une suite arithmétique"),
    '37c78d5e': ('37c78d5e-347c-46ba-a70c-21d99917d75e', "Méthode : relation de récurrence ou formule explicite ?"),
    '3b107d4d': ('3b107d4d-297e-432a-81be-af9e0690a2af', "Méthode : quels points pour tracer la droite d'une fonction affine ?"),
    '3d2b0f2b': ('3d2b0f2b-bc86-43e3-ad35-e19d846d4ce6', "Cours : fonction affine, coefficient directeur et ordonnée à l'origine"),
    '45da9678': ('45da9678-f16d-4168-9e19-aefcd4197edb', "De l'énoncé à l'expression de la suite"),
    '51a8db37': ('51a8db37-292e-4e12-8688-a71cddecc576', "Lire l'expression d'une fonction affine sur sa droite"),
    '54a012bf': ('54a012bf-b4ca-4248-aee0-010159e1fefe', "Méthode : modéliser une situation par une suite (étapes)"),
    '5cb7f6ce': ('5cb7f6ce-8c71-4874-9b42-cd9afd4a1c29', "Sens de variation d'une suite arithmétique"),
    '61e2ac1f': ('61e2ac1f-c21d-46ce-b5e2-57a72b9680af', "Reconnaître une suite arithmétique à partir de ses premiers termes"),
    '65e96f31': ('65e96f31-31fe-4c2b-b894-e689b998b849', "Terme général d'une suite arithmétique"),
    '6dbcc10a': ('6dbcc10a-9b41-459a-96c4-67782b1e190b', "Cours : la fonction affine"),
    '7247dbb0': ('7247dbb0-eeb4-49f0-9c54-4b6ce26f2db8', "Calculer un terme d'une suite arithmétique"),
    '74333045': ('74333045-1969-4a61-85d2-6627e2956f3b', "Cours : formule du terme général d'une suite arithmétique"),
    '75439740': ('75439740-73da-4257-8896-6b64a9332e21', "Résoudre une inéquation ax + b > 0"),
    '7703e625': ('7703e625-8a3e-48bd-b4d3-245201766457', "Calculer un terme"),
    '7c0ee046': ('7c0ee046-124a-4f90-a84a-9a41042804f7', "Déterminer le sens de variation d'une fonction affine"),
    '7d6cf480': ('7d6cf480-b062-4e45-a593-2e85fbeb28b3', "Pente d'une droite passant par deux points"),
    '817d257f': ('817d257f-dcc6-4c31-92ca-57b0d20665da', "Associer un nuage de points à une suite arithmétique"),
    '84509189': ('84509189-a3be-40d0-9790-3b0658c9ccb6', "Cours : coefficient directeur et ordonnée à l'origine, vrai ou faux"),
    '86db3cc4': ('86db3cc4-5386-470f-9e49-a19792245c85', "Cours : quelle méthode pour une suite arithmétique ?"),
    '89594aa7': ('89594aa7-17b2-45cb-9991-0483d311796f', "Motif : nombre d'éléments à une étape"),
    '8d4e5302': ('8d4e5302-a133-441d-a618-69abb9cb4b63', "Lire le premier terme et la raison sur un graphique"),
    '8ed02829': ('8ed02829-51de-40e2-af77-8fa47d01ea98', "Calculer un terme d'une suite arithmétique"),
    '912d267f': ('912d267f-4bbf-4f33-9812-1da3f077f3b4', "Méthode : comment trouver m ou p ?"),
    '9414e0a3': ('9414e0a3-073c-4cd2-89c4-0d769fe60825', "Lire les coefficients d'une fonction affine sur son expression"),
    '96668141': ('96668141-c1a7-4996-bb59-b39f6c106b45', "Placer les premiers termes d'une suite arithmétique"),
    '98962cae': ('98962cae-001d-4b0a-af06-ea69703cf06d', "Cours : vrai ou faux sur les suites arithmétiques"),
    '98c3f740': ('98c3f740-1fae-440f-a5d1-142a85029a36', "Évolution à accroissement constant"),
    'a8b51d16': ('a8b51d16-261f-4acd-a2c2-933d3ea9bab5', "Calculer un terme d'une suite arithmétique"),
    'ab668c94': ('ab668c94-7f69-4cb9-9d50-cdeec974af6c', "Mettre un problème en inéquation"),
    'b0992067': ('b0992067-bf43-4366-9869-4257a97266ae', "Cours : représentation graphique d'une suite arithmétique"),
    'bb7ea1ae': ('bb7ea1ae-e8dc-4ada-8305-384584d81e71', "Cours : croissance linéaire ou exponentielle"),
    'bd27e002': ('bd27e002-ca19-444e-948b-f8ed4fc8bbb5', "Suite arithmétique et fonction affine"),
    'bd86ee42': ('bd86ee42-a529-43fb-ae24-a3d15265f719', "Méthode : lire a et b sur la droite d'une fonction affine"),
    'c23840b6': ('c23840b6-f01c-4d33-ac40-4c5f9c2b6eab', "Déterminer la raison d'une suite arithmétique"),
    'c6a30a08': ('c6a30a08-357b-4766-9e1d-b31a9aadf644', "Cours : vrai ou faux sur la droite d'une fonction affine"),
    'c90fa022': ('c90fa022-9493-4812-adb7-c785babee9d4', "Intérêts simples ou composés : nature de la suite"),
    'cd169e7f': ('cd169e7f-0d79-4893-82eb-68c7944bef7e', "Cours : définition d'une suite arithmétique"),
    'd2943133': ('d2943133-ebf7-424d-946a-8fed6cfa76be', "Reconnaître une suite arithmétique à partir de sa forme explicite"),
    'd3e06ee8': ('d3e06ee8-c863-46ab-834a-573c5e03d730', "Cours : vrai ou faux sur le terme général d'une suite arithmétique"),
    'd60b13b6': ('d60b13b6-ad3d-430e-8fd6-96058a616b10', "Cours : terme général d'une suite arithmétique (carte)"),
    'dc5d7cb6': ('dc5d7cb6-5d9a-41ca-89c3-83f4d6750613', "Tracer une droite donnée par un point et sa pente"),
    'ddb2bf4e': ('ddb2bf4e-114c-4e84-9f46-4ac275755a38', "Coefficient directeur et taux d'accroissement"),
    'e17ce5be': ('e17ce5be-7beb-4773-b267-7910d6c8a86b', "Lire sur la représentation graphique d'une fonction affine"),
    'eb9517ed': ('eb9517ed-85ed-4702-b8d0-e155f5a5d474', "Seuil d'une suite arithmétique par le calcul"),
    'f63408c5': ('f63408c5-ec96-4a17-92bc-15796e0b9a61', "Reconnaître une suite arithmétique à partir de sa relation de récurrence"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/1gen-series-lineaire/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    assert not d.get('options', {}).get('courseCard'), cle
    neufs[cle] = (d['id'], d['title'])
assert len(neufs) == 12, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q, v[0] if v else None)


def neuf(ligne, q):
    return item(*neufs[ligne.split(' ')[0]], q)


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    items = [existant(m) for m in s['m']]
    if type_ == 'review':
        items += [neuf(l, 1) for x in S if x['p'] == p for l in x['ecrire']]
    else:
        items += [neuf(l, COMPO.quantite_neuf(l)) for l in s['ecrire']]
    series.append({'title': COMPO.titre(s), 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {l.split(' ')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': prep['titre'], 'section': 'Préparation', 'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Ajouter la même quantité : la variation linéaire',
                            'id': '33488b06-ef58-4d3c-9c89-6e6e63759c65'},
       'grade': '1_GEN', 'niveauxAcceptes': ['1_SPE', '1_TECHNO', '2', '3'], 'niveauxPreparation': ['3', '2'],
       'series': series}
out = W + '/scripts/series/chapitres/1_GEN-variation-lineaire.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
