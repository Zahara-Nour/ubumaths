"""Fichier des séries (dont 1 de Préparation) de « Faire évoluer une quantité : les pourcentages » (4e),
d'après la composition validée (2026-12-22) et le lot des 16 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-pourcentages-fichier.py <worktree> [<dossier du lot>]
  - composition : series-4e-pourcentages-composition.py (id courts, quantités, neufs par clé C1…P3) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-23), ci-dessous ; ceux de 5e ne servent
    qu'à la Préparation : niveauxPreparation ['5'] ;
  - modèles neufs : scripts/questions/4e-series-pourcentages/ (id écrit par create-questions), ou le dossier
    donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-pourcentages.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-pourcentages-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4e-series-pourcentages'
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-23) : le rangement de chaque groupe, et des bilans.
NOEUDS = {'calculs de pourcentages': 'a013145c-68ee-4c45-aba0-2fa403973841',
          'variations en pourcentage': '4eb20dcf-a706-4d5b-a639-45816d694ef2'}
# Modèles existants retenus (prod, publiés, 2026-12-23) : id8 → (id, titre)
EX = {
    '4f599434': ('4f599434-9927-4420-bf62-f8047ca65bec', 'Calculer avec des pourcentages'),
    '5a6e1af9': ('5a6e1af9-7528-416e-852d-93c977b6b7fb', 'Problème : une augmentation en pourcentage'),
    '5c9f9111': ('5c9f9111-64c4-4742-91b1-90c0b6ccf31d', 'Comparer des pourcentages de quantités'),
    '60f64b55': ('60f64b55-6ceb-4d9e-9b67-b0649270795b', 'Cours : exprimer une proportion quelconque en pourcentage'),
    '723c3b0b': ('723c3b0b-1fce-4c9b-8f50-bed8d03a0849', 'Reconnaître les calculs qui donnent p % de N'),
    '76f5f143': ('76f5f143-14c0-4181-8e8c-525aa4f99292', 'Diminution et coefficient multiplicateur'),
    '950cfa36': ('950cfa36-7eb8-44ba-9912-21c5e42d3bd9', "Calculer 1 % d'une quantité"),
    'ad17d4e6': ('ad17d4e6-68d0-4bf0-861c-8feb65ccffed', 'Cours : appliquer un pourcentage quelconque'),
    'ade95ae4': ('ade95ae4-5374-4bb3-b31b-02b61e3c1ccc', 'Exprimer une proportion en pourcentage'),
    'ccb51039': ('ccb51039-cf8d-4edf-8d8e-9288e8fa11e2', 'Augmentation et coefficient multiplicateur'),
    'd727be44': ('d727be44-bd71-4697-ba1e-c56167b8ac63', 'Le coefficient multiplicateur'),
    'dfc918af': ('dfc918af-fb5d-46f9-ae7e-d9e431758008', 'Appliquer un pourcentage quelconque'),
    'ef08a256': ('ef08a256-64ee-49d4-aad7-d87a8a9d7d02', 'Utiliser un pourcentage : réduction'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 16, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Faire évoluer une quantité : les pourcentages',
                            'id': '15d159d6-b864-4c51-a3ca-3b0a578f899d'},
       'grade': '4', 'niveauxPreparation': ['5'],
       'series': series}
out = W + '/scripts/series/chapitres/4-pourcentages.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
