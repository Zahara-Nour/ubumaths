"""Fichier des 15 séries (+ 1 de Préparation) de « Faire un demi-tour : la symétrie centrale » (5e),
d'après la composition validée (2026-12-19) et le lot des 19 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-symetrie-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-symetrie-composition.py (id courts, quantités, neufs par clé C1…P2 ; quantité 0 =
    carte de cours de la Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-symetrie/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-symetrie-centrale.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-symetrie-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-symetrie'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19)
NOEUDS = {'Symétrie centrale': 'cf45bf17-a4f0-490f-8ef9-a80e3f5fbb1e',
          'Angles': '97a91bc8-2594-4024-bd7c-6eccc491e92e',
          'perpendiculaires et parallèles': '98347c35-969c-47a9-8645-3cad75d32a33'}
# Modèles existants retenus (prod, publiés, 2026-12-19) : id8 → (id, titre)
EX = {
    '017b381a': ('017b381a-9ecf-451d-a4b5-3713260102ed', 'Définir la symétrie centrale'),
    '0d4760f8': ('0d4760f8-5fe1-40de-bb88-ace85b268625', 'Construire le symétrique par rapport à un point'),
    'b05fcd29': ('b05fcd29-73ce-4b7f-8223-109ce7fd48a2', 'Propriétés de la symétrie centrale'),
    'ddf4a07c': ('ddf4a07c-1a2b-43a9-9a31-83e797e0efbd', "Les angles de l'équerre"),
    'a69eb7f7': ('a69eb7f7-599b-4962-9751-5be7b8cd850d', 'Angles et droites parallèles'),
    'aac77fdb': ('aac77fdb-a502-41a2-9937-0d7042129cab', 'Reconnaître des angles alternes-internes ou correspondants'),
    'd5e7c9f6': ('d5e7c9f6-c28e-4a23-9d91-927a1a8a5a27', "Cours : le symétrique d'un point par rapport à une droite"),
    '4855cf55': ('4855cf55-aba0-4351-8444-d6d39e13f4d6', "Cours : vrai ou faux sur le symétrique d'un point"),
    '9e83ea34': ('9e83ea34-494f-4fd5-b270-8e5f3d087d1d', "Le symétrique d'un point par rapport à une droite"),
    'ec5f54a1': ('ec5f54a1-4fcb-440d-846c-18a41f2490fe', 'Cours : ce que conserve la symétrie axiale'),
    'e9b966de': ('e9b966de-109a-4238-baaf-5b6782c72b5c', 'Propriétés de la symétrie axiale'),
    'a12524c2': ('a12524c2-1317-48a3-aea3-4d99152da793', 'Méthode : une longueur ou un angle par symétrie'),
    '9afeabba': ('9afeabba-805f-42f3-9c91-13ddab87d4b1', 'Cours : angles adjacents, opposés par le sommet, supplémentaires'),
    'c8741112': ('c8741112-74d0-47e5-8131-e31eec8cf93f', 'Le vocabulaire des angles'),
    '816e2b9a': ('816e2b9a-44fb-4016-8704-a90e5d143ad9', "Méthode : quel calcul pour l'angle qui reste dans un angle droit ou plat"),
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
        assert q <= len(variations), (titre, q, variations)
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

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {cle for s in S for cle, _, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Faire un demi-tour : la symétrie centrale',
                            'id': 'c1265c44-be1d-4490-830d-7f29c7c9dfe7'},
       'grade': '5', 'niveauxPreparation': ['6'],
       'series': series}
out = W + '/scripts/series/chapitres/5-symetrie-centrale.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
