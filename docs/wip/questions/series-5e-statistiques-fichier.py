"""Fichier des 32 séries (+ 1 de Préparation) de « Résumer des données et prévoir le hasard : statistiques et
probabilités » (5e), d'après la composition validée (2026-12-21) et le lot des 24 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-statistiques-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-statistiques-composition.py (id courts, quantités, neufs par clé C1…P4) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-21), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-statistiques/ (id écrit par create-questions), ou le
    dossier donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-statistiques.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-statistiques-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-statistiques'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-21) : le rangement de chaque groupe et le nœud commun des bilans.
NOEUDS = {'Statistiques': 'e00fbb8a-3363-4fdf-9881-420651325080',
          'Représenter des données': 'd5f49f81-c74a-4e91-a2ec-405f6962c296',
          'effectifs et fréquences': 'e1dc7fcc-c4bf-4ad1-af8a-1e8277f264cf',
          'choisir une représentation': 'ef6c2622-e0de-437d-9856-df01cc0a597e',
          'moyenne': '7855ef87-35da-4b40-b1dc-6df8bdf88589',
          'Expériences aléatoires': 'ef42f135-69a9-41ce-a7d5-9b2c5df5d0cb',
          'événements': 'bf76cfc3-c293-417c-a623-2a7cb502072a',
          'équiprobabilité': '52f15108-5231-47e5-96c6-bd133a6617fe',
          'fréquences': 'fee494e2-ff92-4406-bde4-f7debea7ddea'}
# Modèles existants retenus (prod, publiés, 2026-12-21) : id8 → (id, titre)
EX = {
    '06af6d1b': ('06af6d1b-7bf1-47e6-8ad8-96dfad38d29d', 'Vrai ou faux : fréquence et probabilité'),
    '06c07f43': ('06c07f43-dff7-40ba-ae44-2c414e76c8c9', 'Lire un graphique'),
    '087c7c9c': ('087c7c9c-e359-4f9a-8ef8-7cf7b29c1730', 'Calculer une moyenne non entière'),
    '0d7dca16': ('0d7dca16-40f1-4718-8e94-af13433dcf4f', 'Expérience aléatoire, issue, évènement'),
    '101cd4bd': ('101cd4bd-b042-44cc-8065-d27bed53454b', 'Probabilité simple'),
    '218e78e9': ('218e78e9-e0f2-4e97-ac77-481788bcb769', 'Méthode : calculer une probabilité, que divise-t-on ?'),
    '21ebfb57': ('21ebfb57-d44b-4be7-878e-d159fefda924', 'Calculer une fréquence'),
    '273050b8': ('273050b8-866b-45e4-8e78-25d39f585588', 'Compter des effectifs'),
    '324e90e2': ('324e90e2-c378-407e-8c25-494230250e19', 'Représenter des données par un graphique cartésien'),
    '4290259a': ('4290259a-df97-4cd9-a932-a1c22dbf12e7', 'Fréquence'),
    '446c1b41': ('446c1b41-3c6c-4371-a955-817094e16e38', 'Interpréter un tableau'),
    '4e196673': ('4e196673-02f1-43e1-b895-394185bad8d2', 'Lis la courbe (heure par heure, kg, km)'),
    '593cb70b': ('593cb70b-4e39-4a9a-a971-35cc010f5f14', 'Lire un diagramme circulaire'),
    '5d0dc0e5': ('5d0dc0e5-2de4-4528-abd3-a6627f076af1', 'Probabilité : issues équiprobables'),
    '78dcb478': ('78dcb478-bcde-4234-99bf-4f396d1511e6', 'Une probabilité est comprise entre 0 et 1'),
    '79b46762': ('79b46762-3fbe-4992-a365-0b1ae36c400d', 'Construire un diagramme en barres'),
    '818ef381': ('818ef381-a38a-40a5-8760-7fe5f59f6ada', 'Méthode : le dé est-il truqué ?'),
    '8190200a': ('8190200a-4e24-41b2-b53d-e317a1fb1d7e', 'Interpréter une moyenne'),
    '8435e844': ('8435e844-9a25-415e-b34d-b036b2cd5470', 'Cours : lire un tableau, un diagramme, une courbe'),
    '86e43598': ('86e43598-c030-41bb-8f06-3db0bbc51d1b', 'Interpréter un diagramme circulaire'),
    '927b676b': ('927b676b-e483-44f8-9fab-865d8af44202', 'Interpréter un graphique'),
    '98db0948': ('98db0948-cb05-4802-9099-e9395541580f', 'Interpréter un diagramme en barres'),
    '9d601156': ('9d601156-86e1-4b56-ac11-f6cbf96182b4', 'Lis le diagramme en barres (axe de 100, 200 ou 500)'),
    'bc331c81': ('bc331c81-f11e-4289-b411-909be31c4438', 'Vrai ou faux : lire un tableau, un diagramme, une courbe'),
    'c1da3261': ('c1da3261-7fc4-4678-9966-3e47aa03a87c', 'Cours : une probabilité est un nombre de 0 à 1'),
    'c382e240': ('c382e240-277c-44eb-a79d-e6a763daa8bf', 'Lis un tableau (grands nombres, décimaux, double entrée)'),
    'c5aa0dd9': ('c5aa0dd9-10e2-4d9d-93b7-1479c4308be6', 'Lire un tableau'),
    'c73289f0': ('c73289f0-0dbc-44d4-b66b-f88afb4960d4', 'Calculer une moyenne'),
    'ccb8407b': ('ccb8407b-ca23-4329-af89-513b613361ce', 'Choisir une représentation adaptée'),
    'd85ade81': ('d85ade81-efb4-40ec-92f3-4d55f96fb9d1', 'Ranger des données dans un tableau'),
    'd8a1484c': ('d8a1484c-3a3c-46ca-8396-5aaacd8c261f', 'Lis le diagramme circulaire'),
    'dc2b10dc': ('dc2b10dc-7b5d-4020-afa8-437581c9ba52', 'Méthode : les issues ont-elles autant de chances ?'),
    'df574c92': ('df574c92-c53c-48f3-89f8-29b47cc96c02', "Méthode : trouver le pas d'une graduation"),
    'eab9c477': ('eab9c477-5aa1-415a-ba96-eec5c04a7bed', 'Problème : le dé de la classe'),
    'eeba38c7': ('eeba38c7-b5f2-47d5-a3ff-8d6f4bc19221', 'Lire un diagramme en barres'),
    'f4f0d076': ('f4f0d076-e95e-4662-b0a4-d04b0b5416c9', 'Probabilité en décimal ou en pourcentage'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 24, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Résumer des données et prévoir le hasard : statistiques et probabilités',
                            'id': '033b3463-da20-4af4-ae33-d30e08a0f462'},
       'grade': '5', 'niveauxAcceptes': ['6', 'CM2'], 'niveauxPreparation': ['6', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/5-statistiques.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
