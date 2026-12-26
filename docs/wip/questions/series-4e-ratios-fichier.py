"""Fichier des 17 séries (+ 1 de Préparation) de « Comparer par un rapport : ratios et grandeurs quotients » (4e),
d'après la composition validée (2026-12-21) et le lot des 19 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-ratios-fichier.py <worktree> [<dossier du lot>]
  - composition : series-4e-ratios-composition.py (id courts, quantités, neufs par clé C1…P5) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-22), ci-dessous ; ae994710 est de 5e
    (emprunt validé avec la composition) : niveauxAcceptes ['5'] ;
  - modèles neufs : scripts/questions/4e-series-ratios/ (id écrit par create-questions), ou le dossier
    donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-ratios.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-ratios-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4e-series-ratios'
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-22) : le rangement de chaque groupe, et des bilans.
NOEUDS = {'Vitesse': 'f294eccf-0283-4e82-afc8-8a9947ea57e9',
          'ratio': '38228cd1-5020-4e7e-b715-72856672d35b',
          'Situations de proportionnalité': '4c009853-c441-4457-9496-e7c20b5b45b7'}
# Modèles existants retenus (prod, publiés, 2026-12-22) : id8 → (id, titre)
EX = {
    '0c5f6039': ('0c5f6039-2a38-4418-b08b-3c890a784f90', 'Partage proportionnel'),
    '1843ccd9': ('1843ccd9-0469-4e52-873a-da7cf5c0e52c', 'Cours : « prix au kilo », « par minute », « par personne »'),
    '1dd4d0ea': ('1dd4d0ea-26d6-40a8-b804-e4dbf412c710', 'Convertir des vitesses'),
    '1f44f932': ('1f44f932-d96c-41d9-aba8-079f41cd7040', 'Convertir dans une grandeur quotient'),
    '21c79ea0': ('21c79ea0-cb67-445b-b515-a698de63425e', 'Égalités de rapports'),
    '2f031150': ('2f031150-8033-4912-a964-190e90ee3eb8', 'Cours : reconnaître la proportionnalité avec les quotients'),
    '342cff76': ('342cff76-193d-4610-be08-e99faca5e9e3', 'Comparer avec un rapport'),
    '3cfccd63': ('3cfccd63-1627-4ba5-9243-033aabb651a0', "Résoudre un problème par le retour à l'unité"),
    '44a3062b': ('44a3062b-4e55-44e8-b40d-ac7218b58cb7', 'Calculer une quatrième proportionnelle'),
    '570a6e6b': ('570a6e6b-5a4c-448e-bbf2-0eff29c4e0ba', 'Reconnaître la proportionnalité par les quotients'),
    '6b44d220': ('6b44d220-2485-4d2c-aa35-70e74abec66e', 'Calculer une vitesse moyenne'),
    '8658f28c': ('8658f28c-d3d5-4424-9c9a-60a06833af3d', 'Cours : le coefficient de proportionnalité'),
    '961e9745': ('961e9745-b01f-416d-9c5d-bf467ab4705e', 'Calculer une vitesse moyenne en km/h'),
    'a1096194': ('a1096194-777d-405b-8729-c8649847fc92', 'Compléter un tableau avec le coefficient de proportionnalité'),
    'ae994710': ('ae994710-45a4-4f8c-98b7-cac8d702c9b3', 'Problème : quelle offre est la moins chère ?'),
    'd960edfb': ('d960edfb-120f-44ba-a118-cfbcd629caf3', 'Comprendre « prix au kilo » et « par minute »'),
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

doc = {'modeleDeChapitre': {'titre': 'Comparer par un rapport : ratios et grandeurs quotients',
                            'id': '526e6420-98d8-400d-9f8b-01b0e0ccb960'},
       'grade': '4', 'niveauxAcceptes': ['5'], 'niveauxPreparation': ['5', '6'],
       'series': series}
out = W + '/scripts/series/chapitres/4-ratios.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
