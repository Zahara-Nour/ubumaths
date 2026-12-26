"""Fichier des 18 séries (16 + 2 de Préparation) de « Trouver un sommet : les fonctions du second degré »
(1re générale), d'après la composition validée (2026-12-15) et le lot des 12 modèles neufs (publiés le 2026-12-16).

Usage : python3 docs/wip/questions/series-1gen-second-degre-fichier.py <worktree>
  - composition : series-1gen-second-degre-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-16), ci-dessous ;
  - modèles neufs : scripts/questions/1gen-series-second-degre/ (id écrit par create-questions).
Écrit scripts/series/chapitres/1_GEN-second-degre.json.

Bilan d'une partie : ses modèles existants (composition), puis chaque modèle neuf de la partie, une fois, sauf les
cartes de cours (C1, C4, C5).
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-1gen-second-degre-composition')
S, PREPARATION, NIVEAU = COMPO.S, COMPO.PREPARATION, COMPO.NIVEAU

W = sys.argv[1]
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-16)
NOEUDS = {'parabole': '0bd9281a-de1a-4990-8386-f01fad5e42c3',
          'racines': 'b428ad5b-fde6-4ff5-a8c0-93844c22c1e9',
          'signe': 'c0113c26-326a-42de-b261-1025cde739e1',
          'signe (Généralités sur les fonctions)': '72117e2f-c29a-4ee9-b629-f10338844a9e',
          'Fonctions': 'b138aafc-ad8a-4c13-8865-46fa2684e888'}
# Nom lisible de la notion (la composition distingue les deux « signe »)
NOM_NOTION = {'signe (Généralités sur les fonctions)': 'signe'}
# Modèles existants retenus (prod, publiés, 2026-12-16)
EX = {
    '0113c53d': ('0113c53d-ee4a-4da9-9327-537461ffdc85', "Variations et extremum d'une fonction du second degré"),
    '129067e4': ('129067e4-e97c-458c-9bd7-540383a5dac6', "Allure de la parabole selon le coefficient de x²"),
    '18e26873': ('18e26873-dca0-4c73-bc23-f181e0164a66', "Déterminer les racines d'un polynôme du second degré"),
    '1acb6d47': ('1acb6d47-5d88-4ccf-830f-98dc57d0022c', "Déterminer la nature de l'extremum"),
    '1b1a6d7b': ('1b1a6d7b-d776-491b-b2bc-b2bc9fe629fe', "Déterminer les racines d'un polynôme du second degré"),
    '33dffa7a': ('33dffa7a-8523-440e-99fe-304df3ced8b3', "Signe d'une fonction lu sur sa courbe"),
    '389d8354': ('389d8354-4dba-4046-8cf4-4e3c2ace7949', "Méthode : solutions entre les racines ou à l'extérieur ?"),
    '39154ac5': ('39154ac5-b4b2-4995-a953-ab980156bce1', "Extremums lus sur une courbe"),
    '3cf9da89': ('3cf9da89-4b41-4d82-8f7c-e3f94ea7c249', "Cours : équation produit nul et équation x² = a, vrai ou faux"),
    '493adeb4': ('493adeb4-7eb9-4156-bd1b-79996f54c5e4', "Coordonnées du sommet d'une parabole, par la symétrie"),
    '52633514': ('52633514-0387-4a39-8545-d3e3cda25d00', "Cours : racines et forme factorisée"),
    '5397c20f': ('5397c20f-7b3a-4d56-b441-644607e0138a', "Dresser le tableau de signes d'une fonction lu sur sa courbe"),
    '568c7bee': ('568c7bee-093c-4765-839c-7b94e95d4a67', "Signe d'un trinôme sur un intervalle"),
    '56b1803f': ('56b1803f-f707-49a9-a0b7-3e6b8220f2d7', "Déterminer les coordonnées du sommet"),
    '602bd8d7': ('602bd8d7-589e-4bf5-9b8c-40f113b5e219', "La fonction carré"),
    '6bb5ff09': ('6bb5ff09-34ba-401b-a7d5-8edb76d9dee0', "Signe d'un produit, sans tableau"),
    '71c7933f': ('71c7933f-edca-45b8-9847-b180a8c05196', "Signe de la fonction carré"),
    '7efa9e79': ('7efa9e79-e985-407d-bdec-73dce30ef283', "Associer une parabole à son expression"),
    '82e40d16': ('82e40d16-6069-4bea-b7e6-df3344d26bd3', "Signe d'un polynôme du second degré sous forme factorisée"),
    '88e0b0b9': ('88e0b0b9-e816-496e-82bd-ec82ffef749a', "Cours : la fonction carré"),
    '8a7e39b7': ('8a7e39b7-83c0-4c28-8d90-d1f42dc62c0e', "Allure de la parabole selon le signe de a"),
    '9adefa88': ('9adefa88-5d73-4fea-b64e-538323a3f45f', "Factoriser un polynôme du second degré connaissant ses racines"),
    'a0089728': ('a0089728-f07a-46ba-8109-7550d2ac800d', "Vérifier si un nombre est racine d'un polynôme"),
    'a0592dec': ('a0592dec-cbe4-4dac-823e-377fc24cd1a9', "Vrai ou faux : orientation de la parabole et extremum"),
    'a1cd5403': ('a1cd5403-c607-42d2-a49d-a73d076e1f16', "Variations de la fonction carré"),
    'aab8e41c': ('aab8e41c-4539-4c90-9c1d-6ee41dc7a1cb', "Polynôme s'annulant en deux réels donnés"),
    'afe51ac4': ('afe51ac4-8552-454e-b45e-46f0edbd9416', "Signe d'un trinôme sous forme factorisée"),
    'bb3b8e76': ('bb3b8e76-e6de-4987-94c4-207e4f5acec0', "Résoudre une équation produit nul"),
    'e539088a': ('e539088a-1eee-4259-8e61-b0f6fa514eaf', "Tableau de variation d'une fonction du second degré"),
    'f0163416': ('f0163416-0610-49cc-bf2d-83db744dbf43', "Tableau de signes d'un produit"),
    'f4fd3a1a': ('f4fd3a1a-deab-432d-bb08-cc106d8a0416', "Cours : la fonction carré, vrai ou faux"),
    'f81b8735': ('f81b8735-9b8f-41aa-ada0-08b7415a6076', "Axe de symétrie d'une parabole, sans formule"),
    'f8ccc8b6': ('f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709', "Vrai ou Faux sur les polynômes du second degré"),
    'f900ea05': ('f900ea05-189f-4f48-b891-c815d5447b58', "Extremum d'une fonction du second degré sur un intervalle"),
    'f95f05a0': ('f95f05a0-4c66-409f-9ea3-0f9fcdd98759', "Éléments caractéristiques de ax² + bx + c en résolvant f(x) = c"),
    'fc2ea534': ('fc2ea534-fc93-4564-b957-141019b4cb4b', "Problème : aire maximale d'un enclos"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/1gen-series-second-degre/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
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
        items += [neuf(l, 1) for x in S if x['p'] == p for l in x['ecrire']
                  if l.split(' ')[0] not in COMPO.CARTES]
    else:
        items += [neuf(l, COMPO.NEUFS[l.split(' ')[0]]) for l in s['ecrire']]
    series.append({'title': COMPO.titre(s), 'series_type': type_, 'notion': NOM_NOTION.get(r, r), 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {l.split(' ')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': prep['titre'], 'section': 'Préparation', 'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Trouver un sommet : les fonctions du second degré',
                            'id': '3c92b11e-8268-4bf6-9442-74ea904980f0'},
       'grade': '1_GEN', 'niveauxAcceptes': ['1_SPE', '1_TECHNO', '2'], 'niveauxPreparation': ['2'],
       'series': series}
out = W + '/scripts/series/chapitres/1_GEN-second-degre.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
