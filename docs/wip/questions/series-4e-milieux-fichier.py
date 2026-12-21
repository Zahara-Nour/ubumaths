"""Fichier des 13 séries (+ 1 de Préparation) de « Démontrer avec les milieux : droite des milieux et cercle
circonscrit » (4e), d'après la composition validée (2026-12-21) et le lot des 14 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-milieux-fichier.py <worktree> [<dossier du lot>]
  - composition : series-4e-milieux-composition.py (id courts, quantités, neufs par clé C1…A4) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-21), ci-dessous ; a6b11e5f et 6827dc2a
    sont de 5e (emprunt validé avec la composition) : niveauxAcceptes ['5'] ;
  - modèles neufs : scripts/questions/4e-series-milieux/ (id écrit par create-questions), ou le dossier
    donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-milieux.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-milieux-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4e-series-milieux'
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-21) : le rangement de chaque groupe, et des bilans.
NOEUDS = {'droite des milieux': '08368588-4a6f-4483-aefa-8afab0fcd80c',
          'triangles': '892e4d01-7dce-4e31-9242-046c28a418e9'}
# Modèles existants retenus (prod, publiés, 2026-12-21) : id8 → (id, titre)
EX = {
    '3a73b395': ('3a73b395-6d9c-450c-a052-900a3544f0d1', 'Méthode : prouver un rectangle, un losange ou un carré'),
    '3ec74bbc': ('3ec74bbc-fe33-4362-a3ad-184a6bac2649', "Milieu d'un segment"),
    '5969f1a7': ('5969f1a7-1f27-43d8-b7e5-f5376f5f6f8c', 'Cours : le cercle circonscrit à un triangle'),
    '6827dc2a': ('6827dc2a-3656-4d83-8aee-ffc617e82f5e', 'Problème : à égale distance de trois arbres'),
    '6a0a7937': ('6a0a7937-9feb-40ed-b269-becfdb4ba0f4', 'Longueurs dans un rectangle ou un losange'),
    '75713f0c': ('75713f0c-f3d9-4c89-af22-9d6f3a4f5ee0', 'Triangle inscrit dans un demi-cercle'),
    '7b64a012': ('7b64a012-8fa8-4a3b-b737-79f5d43ead66', "Cours : le milieu d'un segment"),
    '81613010': ('81613010-d227-46f0-abda-baad09a0b305', 'Cours : rectangle, losange et carré'),
    'a6b11e5f': ('a6b11e5f-7f37-480c-a386-82fc28800c22', 'Méthode : où est le centre du cercle circonscrit ?'),
    'a95aedfd': ('a95aedfd-e91e-4eb4-91e6-3a440ecaa1d5', 'Construire un rectangle sans équerre'),
    'bdcc75c5': ('bdcc75c5-697a-44ae-824a-41ed7dd8ba81', 'Droite des milieux'),
    'ec11ca90': ('ec11ca90-97a1-43b3-b36f-65a0e2f17fc8', 'Le cercle circonscrit à un triangle'),
    'f7d802ae': ('f7d802ae-0dfa-4bd9-ad31-44bfd9f68254', 'Centre du cercle circonscrit'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 14, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Démontrer avec les milieux : droite des milieux et cercle circonscrit',
                            'id': '202454c5-e192-44c3-a71f-9e31fd5d17d6'},
       'grade': '4', 'niveauxAcceptes': ['5'], 'niveauxPreparation': ['5', '6'],
       'series': series}
out = W + '/scripts/series/chapitres/4-milieux.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
