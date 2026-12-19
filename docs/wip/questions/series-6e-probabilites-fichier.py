"""Fichier des 23 séries (+ 1 de Préparation) de « Mesurer la chance : données et probabilités » (6e),
d'après la composition validée (2026-12-15) et la phase 0 du lot des 30 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-probabilites-fichier.py <worktree>
  - composition : series-6e-probabilites-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-probabilites/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-donnees-et-probabilites.json.

Bilan d'une partie : ses modèles existants (composition), puis chaque modèle neuf évaluable de la partie, une fois
(les cartes de cours n'y vont pas).
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-probabilites-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {'Représenter des données': 'd5f49f81-c74a-4e91-a2ec-405f6962c296',
          'tableaux': '5b23f7ba-e6fc-43c1-b8c2-44f522bd4aeb',
          'Expériences aléatoires': 'ef42f135-69a9-41ce-a7d5-9b2c5df5d0cb',
          'probabilité simple': 'a96ca5c4-229b-48af-87ae-119c7e7610f0',
          'équiprobabilité': '52f15108-5231-47e5-96c6-bd133a6617fe',
          'fréquences': 'fee494e2-ff92-4406-bde4-f7debea7ddea'}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    'c382e240': ('c382e240-277c-44eb-a79d-e6a763daa8bf', "Lis un tableau (grands nombres, décimaux, double entrée)"),
    '04cccd58': ('04cccd58-2b24-4525-acf7-fdd48af4b9a7', "Lire un emploi du temps"),
    '9d601156': ('9d601156-86e1-4b56-ac11-f6cbf96182b4', "Lis le diagramme en barres (axe de 100, 200 ou 500)"),
    'd8a1484c': ('d8a1484c-3a3c-46ca-8396-5aaacd8c261f', "Lis le diagramme circulaire"),
    '4e196673': ('4e196673-02f1-43e1-b895-394185bad8d2', "Lis la courbe (heure par heure, kg, km)"),
    '6cabd2db': ('6cabd2db-ade8-4e08-b1bb-715d0eaa5a99', "Construire un tableau pour présenter des données"),
    'b371908d': ('b371908d-14fc-44a5-a286-d32cc55e6cd5', "Filtrer les données d'un tableau"),
    '78dcb478': ('78dcb478-bcde-4234-99bf-4f396d1511e6', "Une probabilité est comprise entre 0 et 1"),
    '101cd4bd': ('101cd4bd-b042-44cc-8065-d27bed53454b', "Probabilité simple"),
    'cc4bd4ba': ('cc4bd4ba-a833-4bc7-aa16-2a2b81d9b36d', "Tirer au hasard : une sorte, ne pas, ou"),
    '4290259a': ('4290259a-df97-4cd9-a932-a1c22dbf12e7', "Fréquence"),
    '5081e180': ('5081e180-a313-4003-b57a-3f51316b93d5', "Toutes les issues possibles"),
    'c8ea1f9a': ('c8ea1f9a-f793-4b6b-9acd-e35e82c1227d', "Les issues qui réalisent l'évènement"),
    '07fdaf1b': ('07fdaf1b-0faf-47ba-90a9-89fece48b2ac', "… chances sur …"),
    '0f60db1a': ('0f60db1a-077f-42a4-a3be-2306fb0d2cbd', "Qu'est-ce qui est le plus probable ?"),
    '400f5c43': ('400f5c43-7880-4bbb-b98f-f5be4feb076d', "Le hasard n'a pas de mémoire"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-probabilites/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 30, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Mesurer la chance : données et probabilités',
                            'id': 'f6b65087-fd5c-4ab2-99b6-66b4b69598c0'},
       'grade': '6', 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-donnees-et-probabilites.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
