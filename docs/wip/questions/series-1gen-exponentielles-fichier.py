"""Fichier des 21 séries (20 + 1 de Préparation) de « Évoluer en continu au même taux : les fonctions exponentielles »
(1re générale), d'après la composition validée (2026-12-18) et le lot des 11 modèles neufs (publiés le 2026-12-18).

Usage : python3 docs/wip/questions/series-1gen-exponentielles-fichier.py <worktree>
  - composition : series-1gen-exponentielles-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (lecture seule, 2026-12-18), ci-dessous ;
  - modèles neufs : scripts/questions/1gen-series-exponentielles/ (id écrit par create-questions).
Écrit scripts/series/chapitres/1_GEN-exponentielles.json.

Bilan d'une partie : ses modèles existants (composition), puis les modèles neufs de BILAN_NEUFS, une fois chacun.
Carte neuve (K1) : une carte (quantité 1).
"""

import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-1gen-exponentielles-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-18)
NOEUDS = {'fonctions x ↦ aˣ': 'c185c955-8e75-4c4b-b261-0e7915696cab',
          'croissance et décroissance exponentielles': '9e567f65-f137-4506-b044-d4fff7be5d9d'}
# Modèles existants retenus (prod, publiés, 2026-12-18) : id, titre, nombre de variations
EX = {
    'e4e65a69': ('e4e65a69-2710-45d1-9592-1edd100d9067', 'Calculer une valeur de a^x (exposant non entier)', 3),
    '60971c9a': ('60971c9a-82e7-4ed5-a18a-7520b40c38b2', "Écrire sous la forme d'une seule puissance (exposants réels positifs)", 4),
    '2a9c316a': ('2a9c316a-ee3d-44dc-89be-8b3b5c00ac2c', 'Sens de variation de la fonction x ↦ a^x', 5),
    '065eea60': ('065eea60-1d6d-4404-9015-f4624e661ab2', 'Associer une courbe à sa fonction x ↦ a^x', 2),
    '9ead685c': ('9ead685c-6032-4b2b-982d-0cadfcdf40b4', "Placer des points de la courbe d'une fonction exponentielle", 3),
    'fc27769e': ('fc27769e-ad53-4b35-8b97-b0d86acef03a', "Lire sur la courbe d'une fonction exponentielle", 3),
    '3a8ef5f7': ('3a8ef5f7-402f-48a3-9ddc-aca94723bf56', "Puissance d'exposant 1/n", 3),
    'f84e23a3': ('f84e23a3-36c0-4cb0-801f-3807134f307d', "Calculer un taux d'évolution moyen", 4),
    'a439df84': ('a439df84-9d32-4138-bbc1-cf846616e0ca', "Taux d'évolution moyen de plusieurs évolutions successives", 3),
    'ea9bf0ea': ('ea9bf0ea-c795-4419-a9e2-ae02969e8ff9', 'Cours : croissance exponentielle, vrai ou faux', 6),
    '6c83bcee': ('6c83bcee-0c52-4879-bc80-355d0af6ad7f', 'Reconnaître une évolution exponentielle', 8),
    '4de7638a': ('4de7638a-64c5-4e4e-9809-6a222bb903bb', 'Modéliser une évolution par une fonction exponentielle', 4),
    '33098914': ('33098914-4128-4c9d-8ef8-36b2eef5c61e', "Ordre de grandeur d'une évolution exponentielle", 3),
    '1a82af47': ('1a82af47-4609-4627-b1fb-295afa41d32b', "Problème de seuil d'une évolution exponentielle, sur un graphique", 3),
    '3ec2075b': ('3ec2075b-23e4-4120-a4dd-deaea83d90a2', 'Cours : les règles de calcul sur les puissances', 2),
    '50c3bc2f': ('50c3bc2f-57c4-4f71-852b-128dada545a9', 'Cours : le produit ou le quotient de deux puissances', 3),
    '31f959ed': ('31f959ed-0147-4aea-be5b-979e81d9214a', 'Cours : vrai ou faux sur les règles de calcul des puissances', 4),
    '78029184': ('78029184-b834-443c-b7ad-21ea8f095816', 'Méthode : quelle règle de calcul utiliser', 4),
    'a1ae1558': ('a1ae1558-89ca-4a60-8704-8e7e4ebc23ad', "Puissance d'une puissance", 1),
    '8b59ca4b': ('8b59ca4b-9a09-49df-a10c-4f3772176d46', "Coefficient multiplicateur d'une évolution répétée", 4),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/1gen-series-exponentielles/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'])
assert len(neufs) == 11, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Évoluer en continu au même taux : les fonctions exponentielles',
                            'id': '3962d3c0-575d-4db0-af9f-369f490f87f5'},
       'grade': '1_GEN', 'niveauxPreparation': ['3', '2'],
       'series': series}
out = W + '/scripts/series/chapitres/1_GEN-exponentielles.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
