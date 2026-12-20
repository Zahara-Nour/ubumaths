"""Fichier des 20 séries (+ 1 de Préparation) de « Raisonner sur des parts : proportionnalité et pourcentages » (5e),
d'après la composition validée (2026-12-19) et le lot des 28 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-proportionnalite-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-proportionnalite-composition.py (id courts, quantités, neufs par clé C1…P3) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-proportionnalite/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-proportionnalite.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-proportionnalite-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-proportionnalite'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19) : le rangement de chaque groupe, et des bilans (un seul nœud par partie).
NOEUDS = {'caractérisation': '026bc8f6-abd3-42fb-87e8-43eac50c6ca4',
          'Situations de proportionnalité': '4c009853-c441-4457-9496-e7c20b5b45b7',
          'coefficient de proportionnalité': '71f16931-3821-4a2b-bdb3-ed785d2aedae',
          'calculs de pourcentages': 'a013145c-68ee-4c45-aba0-2fa403973841'}
# Modèles existants retenus (prod, publiés, 2026-12-19) : id8 → (id, titre)
EX = {
    '057a1424': ('057a1424-a50a-41d2-9164-a67e721d3f40', 'Résoudre un problème par la linéarité additive'),
    '06df72fd': ('06df72fd-21ad-4c0e-9f3b-13dcfa03a015', 'Reconnaître des situations de proportionnalité'),
    '0875dd5f': ('0875dd5f-5b54-44ab-afc7-f29bfba7e6f0', "Méthode : multiplier ou diviser avec l'échelle d'une carte"),
    '0e4284e3': ('0e4284e3-1275-4758-aeba-5194a6b406ba', "Calculer le pourcentage d'une quantité"),
    '33d2cad7': ('33d2cad7-dbc4-43e5-80df-a95fd7bd6e48', 'Compléter un tableau de proportionnalité'),
    '35754c24': ('35754c24-2abf-4c9b-bebd-17b889f33d80', 'Exprimer une proportion en pourcentage (tout diviseur de 100)'),
    '3838457d': ('3838457d-87ce-4b1e-a19e-a59ad2cd0c98', 'Représenter une situation de proportionnalité par un tableau'),
    '3cfccd63': ('3cfccd63-1627-4ba5-9243-033aabb651a0', "Résoudre un problème par le retour à l'unité"),
    '496ac62e': ('496ac62e-9ff1-44e5-b85d-0a16752cfcda', 'Reconnaître si un tableau est un tableau de proportionnalité'),
    '521bb830': ('521bb830-e068-4ec8-8116-54344551a8c5', "Méthode : montrer qu'une situation n'est pas de proportionnalité"),
    '52b7b516': ('52b7b516-54cc-423f-b73b-620a6f25787e', 'Cours : un pourcentage'),
    '570a6e6b': ('570a6e6b-5a4c-448e-bbf2-0eff29c4e0ba', 'Reconnaître la proportionnalité par les quotients'),
    '5ae1954a': ('5ae1954a-0113-49dd-98e2-b2078eae0264', 'Représenter une proportionnalité par un graphique'),
    '5c8a6da6': ('5c8a6da6-f99b-4d61-94cc-7147605ec7c6', 'Exprimer une proportion en pourcentage (tout multiple de 100)'),
    '6191801f': ('6191801f-cac0-4155-bcb3-98cede936c24', 'Nuage de points et proportionnalité'),
    '892540a1': ('892540a1-af39-4f66-b9b0-3d6d930f5d48', "Calculer le pourcentage d'une quantité"),
    '8a3191ce': ('8a3191ce-0c5a-488e-ad3f-d59d97cd6245', 'Déterminer le coefficient de proportionnalité'),
    '8fd459da': ('8fd459da-05ef-4053-a52e-5bd2f2ac1a44', "Définition d'un pourcentage"),
    '950cfa36': ('950cfa36-7eb8-44ba-9912-21c5e42d3bd9', "Calculer 1 % d'une quantité"),
    '9567cb1d': ('9567cb1d-40ab-4d89-8239-c102328c3af3', 'Reconnaître la proportionnalité sur un graphique'),
    'ade95ae4': ('ade95ae4-5374-4bb3-b31b-02b61e3c1ccc', 'Exprimer une proportion en pourcentage'),
    'c1ff646a': ('c1ff646a-30be-49f4-9165-ed48a36f3995', 'Méthode : savoir si un tableau est un tableau de proportionnalité'),
    'cd20df0e': ('cd20df0e-b6f1-4eef-8bd8-6cc0a2368d70', 'Méthode : exprimer une proportion en pourcentage'),
    'd01e97d6': ('d01e97d6-e65b-4526-8444-493bc46bc860', 'Reconnaître si un tableau est un tableau de proportionnalité'),
    'd960edfb': ('d960edfb-120f-44ba-a118-cfbcd629caf3', 'Comprendre « prix au kilo » et « par minute »'),
    'da43d9e0': ('da43d9e0-9e55-4661-a65d-9b30ecbf66e2', 'Méthode : calculer un pourcentage usuel de tête'),
    'dabfc4a5': ('dabfc4a5-3ce0-4bba-b21d-00e84f130062', 'Cours : trois procédures pour la proportionnalité'),
    'e289a547': ('e289a547-cf8e-4c24-95d3-5fdef24c2dc2', 'Vrai ou faux : reconnaître une situation de proportionnalité'),
    'e862989b': ('e862989b-eb2b-4976-bf19-e9d17d2c8ac7', 'Vrai ou faux : appliquer un pourcentage'),
    'ef08a256': ('ef08a256-64ee-49d4-aad7-d87a8a9d7d02', 'Utiliser un pourcentage : réduction'),
    'f2ffb9fd': ('f2ffb9fd-04b4-484e-afce-e05787e9e054', 'Appliquer un pourcentage en le décomposant'),
    'f6b91980': ('f6b91980-c64d-4d04-99f5-bdd89d68e5a6', 'Vrai ou faux : proportion et pourcentage'),
    'f9e9637c': ('f9e9637c-b62f-4758-baf4-0b28de4a5dc6', "Comprendre le sens d'un pourcentage"),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 28, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Raisonner sur des parts : proportionnalité et pourcentages',
                            'id': 'a703e2b8-7f74-4138-bda0-3cdc2a49183b'},
       'grade': '5', 'niveauxAcceptes': ['6'], 'niveauxPreparation': ['6'],
       'series': series}
out = W + '/scripts/series/chapitres/5-proportionnalite.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
