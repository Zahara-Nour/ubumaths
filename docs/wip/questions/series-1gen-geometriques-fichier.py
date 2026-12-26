"""Fichier des 17 séries (16 + 1 de Préparation) de « Évoluer au même taux : les suites géométriques »
(1re générale), d'après la composition validée (2026-12-16, corrigée le même jour) et le lot des 9 modèles neufs
(publiés le 2026-12-17).

Usage : python3 docs/wip/questions/series-1gen-geometriques-fichier.py <worktree>
  - composition : series-1gen-geometriques-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (lecture seule, 2026-12-17), ci-dessous ;
  - modèles neufs : scripts/questions/1gen-series-geometriques/ (id écrit par create-questions).
Écrit scripts/series/chapitres/1_GEN-geometriques.json.

Bilan d'une partie : ses modèles existants (composition), puis les modèles neufs de BILAN_NEUFS, une fois chacun.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-1gen-geometriques-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-17)
NOEUDS = {'Suites': 'bfe69202-e5bb-4f9b-9f5e-6ce92f176542',
          'Suites géométriques': 'c90700c5-6111-437b-b66f-fdc76f3b1720',
          'terme général': 'c89e6615-e4f2-447e-baba-ac49c14dee5a',
          'représentation graphique': '320aaed2-0b03-4c5b-829e-8d85af280187',
          "Modèles d'évolution": '2e8fffa8-99c2-4048-a96a-a3311925645f',
          'seuil': 'a751dbea-ec1a-4e53-b0fc-14299cf28f91'}
# Modèles existants retenus (prod, publiés, 2026-12-17) : id, titre, nombre de variations
EX = {
    '01c36f90': ('01c36f90-5c4b-4ea4-9fb0-d2de97122c2f', "Cours : accroissement constant, taux constant", 1),
    '0b5c3db6': ('0b5c3db6-cb37-40fc-8247-12e3ace03a46', "Déterminer la raison d'une suite géométrique à termes positifs", 4),
    '0b686e01': ('0b686e01-725c-448d-9e10-b295cf9b4128', "Seuil d'une suite géométrique avec un tableau de valeurs", 7),
    '13388e8f': ('13388e8f-e662-4f28-97b6-934afaeead31', "Placer les premiers termes d'une suite géométrique", 5),
    '1a82af47': ('1a82af47-4609-4627-b1fb-295afa41d32b', "Problème de seuil d'une évolution exponentielle, sur un graphique", 3),
    '20ecab00': ('20ecab00-054c-4b8a-a68e-55755edafc03', "Cours : définition d'une suite géométrique", 1),
    '27d77564': ('27d77564-e109-4681-8a64-13a3ee1729cd', "Valeur d'un placement à intérêts composés", 2),
    '28d1c03e': ('28d1c03e-add8-46d1-affe-87ae04598041', "Cours : sens de variation d'une suite géométrique", 4),
    '36abc642': ('36abc642-aa7a-44a2-8597-4246fc62069c', "Composer deux évolutions successives", 5),
    '4057b985': ('4057b985-53e1-4849-bca2-005881e0c74b', "Comparer une évolution linéaire et une évolution exponentielle", 3),
    '4f8f420a': ('4f8f420a-c93b-4d99-8fe2-acfac2d38cbe', "Associer une formule à un nuage de points", 3),
    '5394f049': ('5394f049-d2f5-4b46-a7e9-6e0c964c77f6', "Cours : formule du terme général d'une suite géométrique", 3),
    '54a012bf': ('54a012bf-b4ca-4248-aee0-010159e1fefe', "Méthode : modéliser une situation par une suite (étapes)", 2),
    '569e0140': ('569e0140-d5da-440f-a4c3-07bae4e6b30b', "Sens de variation d'une suite géométrique", 5),
    '5dadd081': ('5dadd081-d6ba-4df6-be07-d42f4a27ade2', "Cours : arithmétique ou géométrique ? (situation)", 2),
    '6473806d': ('6473806d-671a-4a3b-a226-dc5315c96340', "Méthode : évolution à taux fixe, suite géométrique, étapes", 2),
    '6c83bcee': ('6c83bcee-0c52-4879-bc80-355d0af6ad7f', "Reconnaître une évolution exponentielle", 8),
    '70ace26c': ('70ace26c-f114-484c-96f2-9030d39cd923', "Méthode : modéliser des relevés, différences ou quotients ?", 3),
    '7314d829': ('7314d829-b61a-4bf8-8a6a-0df9770bb60c', "Problème de seuil d'une évolution exponentielle, par le calcul", 3),
    '8222c89c': ('8222c89c-aadc-44d4-8d61-3cb179e45638', "Méthode : trouver un seuil, par le calcul ou par un algorithme ?", 3),
    '8b59ca4b': ('8b59ca4b-9a09-49df-a10c-4f3772176d46', "Coefficient multiplicateur d'une évolution répétée", 4),
    '8f3f3640': ('8f3f3640-e068-4737-9b7a-395b9c8f05c4', "Cours : évolutions successives, vrai ou faux", 5),
    '92120570': ('92120570-1a05-4caa-a0da-5e4d3e20e897', "Rang à partir duquel une suite dépasse une autre", 3),
    '93f113af': ('93f113af-e4a5-4344-869d-94187669f345', "Cours : vrai ou faux sur le sens de variation d'une suite géométrique", 4),
    'ab45b11e': ('ab45b11e-3deb-4369-b0d8-4041887a9602', "Cours : coefficient multiplicateur et taux, vrai ou faux", 5),
    'aeb1389d': ('aeb1389d-0805-4421-9b25-1fcb4e4f4670', "Évolution en pourcentage et suite géométrique", 4),
    'b6753dff': ('b6753dff-47c1-40c6-8001-aebdf1e436d0', "Évolution à taux constant", 4),
    'bb7ea1ae': ('bb7ea1ae-e8dc-4ada-8305-384584d81e71', "Cours : croissance linéaire ou exponentielle", 4),
    'bce85a8f': ('bce85a8f-b47b-4f16-ad84-13c83e9a0f1b', "Cours : vrai ou faux sur le terme général d'une suite géométrique", 3),
    'c42c5055': ('c42c5055-0ad4-476a-96e2-ed284f15bbf4', "Cours : évolution d'une grandeur, variation absolue, coefficient, taux", 1),
    'c4372fd8': ('c4372fd8-eb9d-4d62-a01a-7ab7618eed4b', "Appliquer une évolution en pourcentage", 3),
    'c4887e49': ('c4887e49-2337-4ac7-a2c9-369434868b65', "Terme général d'une suite géométrique à termes positifs", 3),
    'c90fa022': ('c90fa022-9493-4812-adb7-c785babee9d4', "Intérêts simples ou composés : nature de la suite", 3),
    'cd8ec0e7': ('cd8ec0e7-d454-44ce-9139-9c4e0a7e9252', "Cours : coefficient multiplicateur d'une évolution", 3),
    'd2067413': ('d2067413-da43-42bb-a24c-642d2a3cc5e8', "Reconnaître une suite arithmétique ou géométrique sur un nuage de points", 6),
    'e0f3ac2f': ('e0f3ac2f-3f35-44e6-ac10-4058e12b1481', "Calculer un terme d'une suite géométrique (récurrence)", 2),
    'e5bcf304': ('e5bcf304-ea9f-4add-971f-21678964a97b', "Méthode : montrer qu'une suite n'est pas géométrique", 3),
    'e8f08a19': ('e8f08a19-b417-4183-9cd3-fab7f3810211', "Lire sur le nuage de points d'une suite géométrique", 6),
    'f15045ec': ('f15045ec-2ecd-41b5-8196-077bf3d7b3a1', "Calculer un terme d'une suite géométrique (forme explicite)", 2),
    'f39405e8': ('f39405e8-e6e7-41c2-8ee0-0cdc7e4affe4', "Cours : terme général d'une suite géométrique (carte)", 1),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/1gen-series-geometriques/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'])
assert len(neufs) == 9, len(neufs)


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
    return item(*neufs[cle], q)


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

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun modèle de série Algorithmes dans un bilan
places = {c for s in S for c in COMPO.neufs_de(s)}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': prep['titre'], 'section': 'Préparation', 'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Évoluer au même taux : les suites géométriques',
                            'id': 'c26b9e6b-1987-47a0-bb5f-8656d2a41e23'},
       'grade': '1_GEN', 'niveauxAcceptes': ['1_SPE', '1_TECHNO', 'T_TECHNO', '2'], 'niveauxPreparation': ['2'],
       'series': series}
out = W + '/scripts/series/chapitres/1_GEN-geometriques.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
