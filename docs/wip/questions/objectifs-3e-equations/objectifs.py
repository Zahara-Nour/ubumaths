"""Génère scripts/objectifs/chapitres/3-equations.json depuis les paquets validés (journal du chapitre).

Depuis la racine du worktree : python3 docs/wip/questions/objectifs-3e-equations/objectifs.py
`publies.txt` : « id|titre » des modèles déjà publiés, lus en prod. Ôte aussi du fichier des séries celles que les objectifs remplacent.
"""
import glob, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
SERIES = 'scripts/series/chapitres/3-equations.json'
SORTIE = 'scripts/objectifs/chapitres/3-equations.json'
# (id, titre) des séries en double, accord de David demandé à l'étape 5
REMPLACEES = [
    ('634563e1-9608-49f3-8a25-3672017d242f', '3e · Équation produit nul · Applications'),
    ('b76a6428-66f7-4907-80a7-ee682dfb2f50', '3e · Équation produit nul · Problèmes'),
    ('b6b93bcb-c4f6-4ef5-821f-2fca1655dc15', '3e · Analyse et synthèse · Applications'),
    ('cd669f46-a466-42fd-b4ec-61615a455063', '3e · Analyse et synthèse · Problèmes'),
    ('cef39237-9a19-4188-80a2-8d023778f334', '3e · Par le calcul · Applications'),
    ('fdf1e538-ceab-4b99-83f6-0f99588a86f7', '3e · Par le calcul · Problèmes'),
    ('1e31b64a-ce11-4231-8e99-c4008e3568d5', '3e · Graphiquement · Applications'),
    ('8740a513-68d3-4829-9b9d-0c784f2354ec', '3e · Conditions composées · Algorithmes'),
]
PAQUETS = [
    ('Équations du premier degré', [
        ("Dire si un nombre est solution d'une équation", 'fd20acd6 20d08525', 'ee013e42'),
        ('Résoudre une équation comme 3x + 5 = 11', '53834a24 c81c5852', 'O2a O2b'),
        ('Résoudre une équation comme 5x + 2 = 3x − 8', '8c173562 779ee55a', 'O3a O3b O3c')]),
    ('Équations produit nul', [
        ('Résoudre une équation comme (x − 3)(2x + 5) = 0', 'ae04a28c 39ad8de0', 'ae04a28c 39ad8de0 2296fd79'),
        ("Résoudre une équation qu'il faut d'abord factoriser", '2ab49a6f 380089fb O5b', '5e610a7e 0ebf2e70 O5a O5b'),
        ('Choisir la première étape pour résoudre une équation', 'f5ba9615', 'cfd0b806 8b92bf98 a6f53308 4f77166a')]),
    ('Problèmes et équations', [
        ("Trouver l'équation qui traduit un problème", '7ce8bdcc 5ffeba88', '5ffeba88 8e512f89 5d8fba4c'),
        ("Résoudre un problème à l'aide d'une équation", 'bf8a9d2d 5e2db3d1', '028d1bbc 1d8a686b O8a'),
        ('Écarter les solutions qui ne conviennent pas au problème', '8c9af3f0 f702d75c', 'f702d75c O9a O9b')]),
    ('Inéquations', [
        ("Dire si un nombre est solution d'une inéquation", '22a1c796', '22a1c796'),
        ('Résoudre une inéquation comme 3x ⩾ 12', 'bf0a07dc 24aff7b0', 'O11a O11b'),
        ("Représenter les solutions d'une inéquation sur une droite graduée", 'O12a', '06601c87'),
        ('Résoudre graphiquement une inéquation comme 2x ⩾ 6', '13b63bec 320f5ac7', 'O13a O13b'),
        ("Résoudre un problème à l'aide d'une inéquation", '509369d6', 'O14a O14b')]),
    ('Conditions composées dans un programme', [
        ('Dire si une condition avec « et » ou « ou » est vraie', '6c9c9649 9f9bddbd', 'O15a O15b'),
        ("Trouver le résultat d'un programme avec une condition composée", '9f9bddbd 8b6f9e98', 'O16a O16b'),
        ('Écrire un programme avec une condition composée', 'c3db6174 a63f24b7', 'O17a O17b')]),
]

publies = {}
for ligne in open(f'{ICI}/publies.txt'):
    i, t = ligne.rstrip('\n').split('|', 1)
    publies[i[:8]] = (i, t)
neufs = {}
for f in glob.glob('scripts/questions/3e-objectifs-equations-*/O*.json'):
    d = json.load(open(f))
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])
vus = set()


def modeles(codes):
    vus.update(codes.split())
    return [dict(zip(('templateId', 'modele'), neufs.get(c) or publies[c])) for c in codes.split()]


series = json.load(open(SERIES))
objectifs = [
    {'content': c, 'group_name': g, 'entrainer': modeles(e), 'tester': modeles(t)}
    for g, liste in PAQUETS for c, e, t in liste
]
sortie = {
    'modeleDeChapitre': series['modeleDeChapitre'],
    'section': 'Les exercices',
    'seriesRemplacees': [{'id': i, 'titre': t} for i, t in REMPLACEES],
    'objectifs': objectifs,
}
json.dump(sortie, open(SORTIE, 'w'), ensure_ascii=False, indent='\t')
avant = len(series['series'])
series['series'] = [s for s in series['series'] if s['id'] not in dict(REMPLACEES)]
json.dump(series, open(SERIES, 'w'), ensure_ascii=False, indent='\t')
print(len(objectifs), 'objectifs ;', len(neufs), 'neufs, inutilisés', sorted(set(neufs) - vus), ';',
      len(publies), 'publiés, inutilisés', sorted(set(publies) - vus), '; séries', avant, '→', len(series['series']))
