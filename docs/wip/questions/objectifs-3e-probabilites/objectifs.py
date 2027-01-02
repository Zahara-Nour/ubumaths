"""Génère scripts/objectifs/chapitres/3-probabilites.json depuis les paquets validés (journal du chapitre).

Depuis la racine du worktree : python3 docs/wip/questions/objectifs-3e-probabilites/objectifs.py
`publies.txt` : « id|titre » des modèles déjà publiés, lus en prod. Ôte aussi du fichier des séries celles que les objectifs remplacent.
"""
import glob, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
SERIES = 'scripts/series/chapitres/3-probabilites.json'
SORTIE = 'scripts/objectifs/chapitres/3-probabilites.json'
# (id, titre) des séries en double, accord de David demandé à l'étape 5
REMPLACEES = [
    ('1aa73e42-df8a-4d25-baf3-37786884552f', '3e · A ou B, A et B · Applications'),
    ('15fb2015-1fdc-4f03-a51c-f85568f88a47', '3e · A ou B, A et B · Problèmes'),
    ('6a750170-82ba-4229-9972-b64134a84bec', '3e · Stabilisation des fréquences · Applications'),
    ('de64fe55-95cc-4961-b71a-2b5d0687528b', '3e · Simuler des épreuves indépendantes · Applications'),
    ('93a0fa43-39af-4ee4-b5c0-a28bc876418c', '3e · Simuler avec un programme · Algorithmes'),
]
# (énoncé, modèles de « M'entraîner », modèles de « Me tester »)
PAQUETS = [
    ('« A et B », « A ou B »', [
        ('Calculer la probabilité de « A ou B » quand je connais celles de A, de B et de « A et B »', 'O1a O1b O1c', 'O1a O1b O1c'),
        ('Retrouver la probabilité de « A et B », ou celle de A, quand je connais les autres', 'O2a O2b O2c', 'O2a O2b O2c'),
        ('Calculer la probabilité de « A ou B, mais pas les deux »', 'O3a O3b', 'O3a O3b'),
        ('Calculer la probabilité de « A et B » ou de « A ou B » en comptant les issues', 'bbbb824e O4a O4b', 'O4a O4b'),
        ("Calculer la probabilité de « A et B » ou de « A ou B » dans un tableau d'effectifs", 'd6143143 O5a O5b O5c', 'O5a O5b O5c')]),
    ('Deux épreuves à la suite', [
        ("Trouver le nombre d'issues d'une expérience à deux épreuves", 'O6a O6b', 'O6a O6b'),
        ('Calculer une probabilité dans une expérience à deux épreuves', 'b28ed4fa 805fc434 O7a O7b O7c', 'O7a O7b O7c'),
        ("Calculer la probabilité d'obtenir « au moins un… » en deux épreuves", 'O8a O8b', 'O8a O8b'),
        ('Dire si deux épreuves sont indépendantes', '56a8a031 O9a O9b', 'O9a O9b')]),
    ('Fréquence et probabilité', [
        ('Estimer une probabilité à partir de résultats observés', 'd6d14b59', 'd6d14b59'),
        ("Choisir l'estimation la plus fiable", '302655b9 84f79eda a3952700 8b97db2e', '8b97db2e'),
        ('Prévoir environ combien de fois un évènement se produira', '5015bd66 a57e03f2', '5015bd66 a57e03f2'),
        ("Dire si des résultats observés font douter d'une probabilité annoncée", '818ef381 O13a O13b', 'O13a O13b')]),
    ('Simuler avec un programme', [
        ('Choisir le tirage au hasard qui simule une expérience', '57d6c759 O14a O14b', 'O14a O14b'),
        ('Dire quelle expérience simule un programme Scratch', '9f4ddef8 O15a O15b', 'O15a O15b'),
        ('Compléter un programme Scratch qui simule une expérience et compte un évènement', '2e131398 982e0271 O16a O16b', 'O16a O16b'),
        ("Trouver de quelle probabilité s'approche la fréquence affichée par une simulation", '10e7dfde O17a O17b', 'O17a O17b'),
        ('Écrire un programme qui simule une expérience aléatoire', 'O18a O18b O18c', 'O18a O18b O18c')]),
]

publies = {}
for ligne in open(f'{ICI}/publies.txt'):
    i, t = ligne.rstrip('\n').split('|', 1)
    publies[i[:8]] = (i, t)
neufs = {}
for f in glob.glob('scripts/questions/3e-objectifs-probabilites-*/O*.json'):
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
