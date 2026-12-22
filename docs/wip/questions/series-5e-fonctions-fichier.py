"""Fichier des 24 séries (+ 1 de Préparation) de « Relier deux grandeurs : la notion de fonction » (5e), d'après la
composition validée (2026-12-22) et le lot des 19 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-fonctions-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-fonctions-composition.py (id courts, quantités, neufs par clé C1…P2) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-22), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-fonctions/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-fonctions.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-fonctions-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-fonctions'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-22) ; les bilans des deux parties sont sur « Généralités sur les fonctions »
# (pas de nœud commun avec « caractérisation »).
NOEUDS = {'Généralités sur les fonctions': 'acb6a17e-fce8-4647-86bc-972dfdad0c8f',
          'Variables et instructions': '506c3771-9751-41eb-9608-6a318fc7c280',
          'caractérisation': '026bc8f6-abd3-42fb-87e8-43eac50c6ca4'}
# Modèles existants retenus (prod, publiés, 2026-12-22) : id8 → (id, titre)
EX = {
    '18f9ad8a': ('18f9ad8a-ab1f-40e2-b540-f23935c72bd5', "Cours : vrai ou faux sur le graphique d'une proportionnalité"),
    '2b3be6d7': ('2b3be6d7-e950-4211-912d-6ac42ff79246', "Placer les points d'un tableau de valeurs"),
    '2cc9db57': ('2cc9db57-609f-4b07-9749-3ca403d9d2a3', 'Écrire une formule reliant deux grandeurs'),
    '40a9edf0': ('40a9edf0-b946-49c6-9246-478f99060806', 'Caractériser graphiquement la proportionnalité'),
    '4e196673': ('4e196673-02f1-43e1-b895-394185bad8d2', 'Lis la courbe (heure par heure, kg, km)'),
    '5e4f9ecf': ('5e4f9ecf-54c1-4096-8b01-e24ff6cfd496', "Tableau de valeurs à partir d'une formule"),
    '6191801f': ('6191801f-cac0-4155-bcb3-98cede936c24', 'Nuage de points et proportionnalité'),
    '6aef6255': ('6aef6255-ece6-456a-a90f-c249a60a48d6', "La formule de l'aire du rectangle"),
    '6f3c6c5f': ('6f3c6c5f-97ed-4a95-9c86-8410543a7216', 'Lire un graphique cartésien'),
    '7be2717d': ('7be2717d-a527-4f92-98df-c867ccb4ad8d', 'Carte : écrire une formule avec une lettre'),
    '832df844': ('832df844-77ad-49d1-812b-2eb4fea55f62', 'Interpréter un graphique cartésien'),
    '8435e844': ('8435e844-9a25-415e-b34d-b036b2cd5470', 'Cours : lire un tableau, un diagramme, une courbe'),
    '87e396e4': ('87e396e4-dd51-43a5-b209-2ba406005ff6', 'Lire un tableau de valeurs'),
    '9567cb1d': ('9567cb1d-40ab-4d89-8239-c102328c3af3', 'Reconnaître la proportionnalité sur un graphique'),
    '98f54315': ('98f54315-c96d-49de-acbf-c81ed73cb6df', 'Exécuter un programme de calcul'),
    'a3422df8': ('a3422df8-36be-4dc7-9442-60865d0d796e', 'Cours : proportionnalité et graphique'),
    'a434bd68': ('a434bd68-a6e8-43b4-9c36-77114bce678b', "Place les points d'un relevé dans un repère"),
    'b9e88a6e': ('b9e88a6e-40ea-43fa-b763-ad0c12c16d5f', "Entrées et sorties d'un programme"),
    'c382e240': ('c382e240-277c-44eb-a79d-e6a763daa8bf', 'Lis un tableau (grands nombres, décimaux, double entrée)'),
    'c3d20985': ('c3d20985-ae60-407c-a5f6-d5da48dcf7ec', 'Interpréter un tableau de valeurs'),
    'd88cabf0': ('d88cabf0-e7bc-40ca-a2aa-da921ff01f82', 'Que dit la courbe ? (montée, plus forte hausse, arrêt)'),
    'ef117fcd': ('ef117fcd-d836-4f38-a72b-f3d6ef81f8c2', 'Produire un tableau de valeurs'),
    'fa0c8afd': ('fa0c8afd-e769-4717-ae69-a8c96f9cca27', 'Employer « en fonction de »'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 19, len(neufs)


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
    series.append({'title': prep['titre'], 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Relier deux grandeurs : la notion de fonction',
                            'id': '8637466b-6e87-4113-b3fc-de5164e6e1c6'},
       'grade': '5', 'niveauxPreparation': ['6', 'CM2', 'CM1'],
       'series': series}
out = W + '/scripts/series/chapitres/5-fonctions.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
