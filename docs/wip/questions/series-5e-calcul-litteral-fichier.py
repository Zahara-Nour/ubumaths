"""Fichier des 35 séries (+ 1 de Préparation) de « Écrire une règle pour tous les nombres : le calcul littéral »
(5e), d'après la composition validée (2026-12-21) et le lot des 33 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-calcul-litteral-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-calcul-litteral-composition.py (id courts, quantités, neufs par clé C1…P7) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-21), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-calcul-litteral/ (id écrit par create-questions), ou le
    dossier donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-calcul-litteral.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-calcul-litteral-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-calcul-litteral'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-21) : le rangement de chaque groupe ; « Calcul littéral » est aussi le nœud
# commun des bilans (substitution, réduction, développement, factorisation sont ses sous-notions).
NOEUDS = {'Calcul littéral': 'ce9818ba-e994-4b63-bd17-80833260506d',
          'substitution': '2c5a0016-5e1d-47da-b482-298ef55fe954',
          'réduction': '59d5a739-5752-479f-a98d-221acc3ae3f6',
          'développement': 'f5dfa3d0-00e2-48aa-97ac-f4e20559e203',
          'factorisation': '2c0359a2-edd8-4827-9dcc-b36e5de3d43f'}
# Modèles existants retenus (prod, publiés, 2026-12-21) : id8 → (id, titre)
EX = {
    '027d1e21': ('027d1e21-9904-4684-99a9-7f118be80df9', 'Calculer une expression avec un carré ou un cube'),
    '050c8807': ('050c8807-34ea-44fa-8bf0-a4f682d03b91', "Formule de l'aire d'un triangle"),
    '08a3f943': ('08a3f943-6c02-448b-b157-32b19c568e76', 'Réduire un produit'),
    '0d55c1de': ('0d55c1de-d67f-472f-97aa-7680fae761b4', 'La formule du périmètre du rectangle'),
    '13d31ece': ('13d31ece-3fe2-4db3-b860-e13caccebe10', "L'égalité est-elle vraie pour cette valeur ?"),
    '1e68327e': ('1e68327e-c5eb-47ba-88b0-c3af2e9525ba', 'Factoriser ax + bx'),
    '26d4c7c5': ('26d4c7c5-2025-417a-9cbb-c98b7217158a', 'Utiliser la distributivité'),
    '2f556139': ('2f556139-902b-4d03-853b-ad07d8fafc61', 'Développer avec un facteur décimal'),
    '378f7535': ('378f7535-ea7f-44ef-98ea-bb7d9c3c105f', 'Réduire une somme'),
    '39bafe0e': ('39bafe0e-3b01-49d8-97d9-a723136a34cf', 'Motif évolutif : trouver la régularité'),
    '3ffa86cd': ('3ffa86cd-4aa8-46d8-90aa-cec9e81ae256', "Motif évolutif : le calcul pour l'étape n"),
    '43c4f21f': ('43c4f21f-9ccd-45cf-94c3-7615285b3bce', 'Démontrer avec le calcul littéral'),
    '4cf28652': ('4cf28652-900a-4cd3-8b22-f421b8226361', 'Écrire une formule en blocs'),
    '533bb8d0': ('533bb8d0-4964-42cb-b1c4-340fcfeec547', "La formule de l'aire du carré"),
    '57bf8629': ('57bf8629-cfce-4060-848e-32da91823010', 'Programme de calcul en étapes'),
    '5a9211c9': ('5a9211c9-520a-45e6-8723-b5becbf090ee', 'Cours : le motif évolutif'),
    '61ffb696': ('61ffb696-de5f-4c8f-a09d-7298682b5a0c', "Écrire une formule de périmètre ou d'aire"),
    '6aef6255': ('6aef6255-ece6-456a-a90f-c249a60a48d6', "La formule de l'aire du rectangle"),
    '6f196b0c': ('6f196b0c-bb7f-47b0-a842-de67922c3566', 'Calculer en substituant les variables'),
    '7410800b': ('7410800b-83d3-40a3-8a2d-dc4b16a4679d', "Simplifier à l'aide d'un carré ou d'un cube"),
    '8263693b': ('8263693b-e6a9-49a1-b2b3-4462d0a64acd', "Pour quelle valeur l'égalité est-elle vraie ?"),
    '8af22815': ('8af22815-8c2a-4413-bad8-168028fcb30a', 'Réduire une expression'),
    '9231b54b': ('9231b54b-4e3d-4eef-9382-f27f18544c66', 'Factoriser'),
    '9356e80e': ('9356e80e-54a5-4a3d-b581-77d4f5c4dd4c', 'Réduire une somme'),
    '9815bed5': ('9815bed5-0680-42da-8e41-5840cfae89f8', 'Écrire une formule'),
    '98f54315': ('98f54315-c96d-49de-acbf-c81ed73cb6df', 'Exécuter un programme de calcul'),
    'ac5d0413': ('ac5d0413-2eee-4bed-998b-d540701667a0', 'Réduire une somme'),
    'c18da717': ('c18da717-bf32-4034-8ab4-5558ef1511b9', 'Trouver un contre-exemple'),
    'd0e52256': ('d0e52256-07bd-40b5-bfbf-4f768c232ef8', 'Calculer en substituant une valeur'),
    'd4679e2d': ('d4679e2d-e8dc-4577-b7c4-1ef739189f8e', 'Développer'),
    'e1f18ff5': ('e1f18ff5-bf48-4354-a1e5-c8ed17acd925', 'Calculer une expression avec un carré ou un cube'),
    'e66089e0': ('e66089e0-b7bd-49fe-a968-9a8df3d325fd', 'Trouver un facteur commun'),
    'eca43ba8': ('eca43ba8-85bd-4a8e-8434-67490428e3ee', 'Que représente cette formule ?'),
    'ee9256c0': ('ee9256c0-476f-47e9-a217-8e58821ea6ec', 'Somme ou produit ?'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 33, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        if q > len(variations):
            print(f'  ⚠ {titre} : {q} questions sur {len(variations)} variation(s) retenue(s)')
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q or 1, v[0] if v else None)


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · Bilan' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    for cle, q, _ in s['ecrire']:
        ident, nom, carte = neufs[cle]
        assert not (carte and type_ == 'review'), (cle, titre)
        items.append(item(ident, nom, 1 if carte else q))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun titre en double
places = {cle for s in S for cle, _, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres))

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Écrire une règle pour tous les nombres : le calcul littéral',
                            'id': 'f9a03ec7-8286-4446-a991-322675913099'},
       'grade': '5', 'niveauxAcceptes': ['4'], 'niveauxPreparation': ['6', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/5-calcul-litteral.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
