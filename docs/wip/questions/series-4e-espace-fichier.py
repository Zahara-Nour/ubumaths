"""Fichier des séries (dont 1 de Préparation) de « Construire en pointe : pyramides et cônes » (4e),
d'après la composition validée (2026-12-23) et le lot des 18 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-espace-fichier.py <worktree> [<dossier du lot>]
  - composition : series-4e-espace-composition.py (id courts, quantités, neufs par clé C1…P2) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-23), ci-dessous ; ceux de 5e ne servent
    qu'à la Préparation : niveauxPreparation ['5'] ;
  - modèles neufs : scripts/questions/4e-series-espace/ (id écrit par create-questions), ou le dossier
    donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-espace.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-espace-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4e-series-espace'
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-23) : le rangement de chaque groupe, et des bilans.
NOEUDS = {'propriétés': 'ae67e98f-5588-45e0-a23e-cd6eece43dc8',
          'perspective cavalière': '5becbd79-dfa5-4993-8183-f0b54ac23357',
          'Solides': 'e567352e-4416-438b-a4a3-bc2d817f8231',
          'pyramide et cône': '9d1e864d-b530-4d3e-9677-2d71c566d46c'}
# Modèles existants retenus (prod, publiés, 2026-12-23) : id8 → (id, titre)
EX = {
    '0ea43bcd': ('0ea43bcd-661b-41f9-a034-81a5f3ebe90d', 'Reconnaître une pyramide, un cône'),
    '235df57a': ('235df57a-25f4-4701-b787-8ced5e050d81', "Passer d'une représentation à l'autre"),
    '2fbb68a4': ('2fbb68a4-a536-4b7a-8c27-acef4fac6af2', "Cours : l'aire d'un disque"),
    '35002b15': ('35002b15-46dc-4813-aa6e-d241762d1b69', "Volume d'un cône"),
    '355bd41a': ('355bd41a-1589-4c25-be09-5f062bada81a', 'Convertir dans une autre unité'),
    '47971d3d': ('47971d3d-cc14-4880-8b1b-09f80f703d2a', "Volume d'un cylindre : valeur exacte"),
    '55ac0791': ('55ac0791-39a4-46e9-bd7b-9527a2515d14', 'Cours : le volume du prisme droit'),
    '58f04074': ('58f04074-dcf6-448f-b862-dc1486988794', 'Calculer une longueur dans un solide avec Pythagore'),
    '6a770d04': ('6a770d04-b763-4887-95a9-336709a92fba', "Volume d'une pyramide"),
    '8db109a5': ('8db109a5-ea7a-41e6-9a6d-62caed1160de', "Aire d'un disque : valeur exacte"),
    '9cc1336b': ('9cc1336b-bb55-4995-884a-446e53727f16', 'Lire des perspectives cavalières'),
    '9dea9199': ('9dea9199-078b-4458-8ef5-2f160174d5e1', "Volume d'un prisme droit"),
    'a8732c13': ('a8732c13-65f6-4087-a109-bb77462e133b', 'Cours : la perspective cavalière'),
    'b9a77de1': ('b9a77de1-40cd-4527-ac17-df02d700cd38', "Cours : le patron d'un solide"),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 18, len(neufs)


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


def cle_de(texte):
    # « C1. Carte … » (série du groupe) ou « C2 » (bilan)
    return texte.split('.')[0].strip()


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    if type_ == 'review':
        titre = f'{COURT} · {p} · Bilan'
    elif g == 'Pour aller plus loin':
        titre = f'{COURT} · {p} · {g} · {t}'
    else:
        titre = f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    for texte, q in s['ecrire']:
        ident, nom, carte = neufs[cle_de(texte)]
        assert not (carte and type_ == 'review'), (texte, titre)
        assert carte == (q == 0), (texte, q)
        items.append(item(ident, nom, 1 if carte else q))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun titre en double
places = {cle_de(texte) for s in S for texte, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres))

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Construire en pointe : pyramides et cônes',
                            'id': 'c29f19a2-13fb-497d-b161-4f466c49135f'},
       'grade': '4', 'niveauxPreparation': ['5'],
       'series': series}
out = W + '/scripts/series/chapitres/4-espace.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
