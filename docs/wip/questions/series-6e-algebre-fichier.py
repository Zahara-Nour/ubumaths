"""Fichier des 18 séries (+ 1 de Préparation) de « Trouver le nombre caché : schémas en barre et motifs » (6e),
d'après la composition validée (2026-12-15) et la phase 0 du lot des 17 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-algebre-fichier.py <worktree>
  - composition : series-6e-algebre-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-algebre/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-nombre-cache-schemas-et-motifs.json.

Bilan d'une partie : ses modèles existants (composition), puis chaque modèle neuf évaluable de la partie, une fois
(les cartes de cours n'y vont pas ; la série Algorithmes n'a pas de neuf).
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-algebre-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {'nombre inconnu': 'b71cd23f-5064-411e-82e7-f1784df56d66',
          'suites de motifs': 'c330a893-8601-416f-8608-e2282da79fed',
          'Préalgorithmique': '3854295b-677f-44bc-9eb2-9b5c717c81c8'}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '048246da': ('048246da-8b6a-422c-b449-20ebe6e85286', "Ce nombre est-il dans la suite ?"),
    '2af325bb': ('2af325bb-4e7f-42c2-bb93-c9902bc133d7', "Schéma en barres : parts égales et un reste"),
    '37dd213b': ('37dd213b-d85f-4774-8e78-b04bd92f774a', "Motif évolutif : les trois étapes suivantes"),
    '399342ff': ('399342ff-6732-450e-82a8-7a934cc04ace', "Schéma en barres : somme et différence"),
    '39bafe0e': ('39bafe0e-3b01-49d8-97d9-a723136a34cf', "Motif évolutif : trouver la régularité"),
    '3ffa86cd': ('3ffa86cd-4aa8-46d8-90aa-cec9e81ae256', "Motif évolutif : le calcul pour l'étape n"),
    '4048d9c5': ('4048d9c5-3e97-4aad-ae20-75d89a4a63fe', "Deux nombres inconnus : billets et devinettes"),
    '4c967bde': ('4c967bde-dc18-457f-867e-de54f9cc7aae', "Schéma en barres : deux achats pour deux prix"),
    '54fd68a7': ('54fd68a7-a2c2-4273-a649-951c7b7f72f2', "Écrire une formule simple dans un tableur"),
    '660db94b': ('660db94b-8871-41c8-9b38-9ff2a8dd7d3f', "Schéma en barres : compléter l'énoncé"),
    '974dd27b': ('974dd27b-89e8-4b3c-9e3b-612d4e08b2f3', "Motif évolutif : construire l'étape suivante"),
    '9e0a8c36': ('9e0a8c36-f362-497e-9fb0-7e294d791b9d', "Choisir le calcul qui résout le problème"),
    'a06458ad': ('a06458ad-94cb-468a-91ed-84eed2dffa45', "Balances : la masse de deux objets"),
    'a8ec4c14': ('a8ec4c14-04c7-4ebe-9a0c-60234ca6784f', "Répéter à la main une séquence d'instructions"),
    'a9c37578': ('a9c37578-1364-47f4-9cf1-b047b6c29a68', "Schéma en barres : choisir le schéma d'un énoncé"),
    'b28c7f78': ('b28c7f78-5841-4098-955e-16a3df8dca48', "Balance : la masse d'un objet"),
    'b407006d': ('b407006d-6e2b-4503-9f45-4d60b73f107c', "Motif répétitif : la forme d'un rang lointain"),
    'b47f2699': ('b47f2699-d908-49bb-aa13-d4ba6ccc350d', "Suite de nombres : les trois termes suivants"),
    'c4011427': ('c4011427-3b47-4837-9c98-2fe4b0b93cb1', "Schéma en barres : le nombre choisi"),
    'd79ea0bc': ('d79ea0bc-e25b-4408-9919-50608a10a7ac', "Schéma en barres : « n fois plus »"),
    'd962df2c': ('d962df2c-671e-4443-988e-a69b2b8a8bc9', "Problèmes algébriques : symboles et schémas"),
    'e97ca3dd': ('e97ca3dd-6e83-429b-a81c-3f23d55b9a7c', "Schéma en barres : trois parts avec des écarts"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-algebre/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 17, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q, v[0] if v else None)


def quantite(ligne):
    """Quantité d'un neuf : « ×N » de la composition, 1 sinon ; une carte n'en a pas."""
    q = re.search(r'×(\d)\s+—', ligne)
    return int(q.group(1)) if q else 1


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    if type_ == 'review':
        for x in S:
            if x['p'] != p or x['t'] == 'Algorithmes':
                continue
            for ligne in x['ecrire']:
                ident, nom, carte = neufs[ligne.split('.')[0]]
                if not carte:
                    items.append(item(ident, nom, 1))
    else:
        for ligne in s['ecrire']:
            cle = ligne.split('.')[0]
            ident, nom, carte = neufs[cle]
            assert carte == ('Carte' in ligne.split('. ', 1)[1][:6]), cle
            items.append(item(ident, nom, 1 if carte else quantite(ligne)))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {l.split('.')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Trouver le nombre caché : schémas en barre et motifs',
                            'id': '86186bbc-e4c4-44c4-9286-0e20be399acc'},
       'grade': '6', 'niveauxAcceptes': ['CM2'], 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-nombre-cache-schemas-et-motifs.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
