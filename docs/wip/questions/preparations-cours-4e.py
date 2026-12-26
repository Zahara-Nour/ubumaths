"""Ajoute des cartes de Cours du collège aux Préparations de 3e, 2de et 1re (validé par David le 2026-12-23).

Usage : python3 docs/wip/questions/preparations-cours-4e.py $PWD   (relance sans effet)
"""
import json, sys

R = sys.argv[1] + '/scripts/series/chapitres/'
C = {
    'pyr': ("Cours : le volume d'une pyramide", 'c1c8f6ee-ee2b-4f02-adff-3cd332df2c4e'),
    'cone': ("Cours : le volume d'un cône", '659aa541-4ed8-4ea9-95fc-c487fc39be17'),
    'puiss': ("Carte : la définition d'une puissance", '7f0b4870-0309-40b9-8bf1-e47190d70733'),
    'mult': ('Carte : multiplier des puissances', '383a034e-e2eb-4122-a70d-d4970d28d914'),
    'dix': ('Carte : les puissances de 10', '26faa0a5-18d1-485c-bd31-c2f95065b6a3'),
    'inv': ("Carte : l'inverse d'un nombre", 'cc4196f2-9b1d-4f3d-83cb-7b08ab79ccb9'),
    'somme': ('Carte : somme ou produit', '1155fc26-fb27-42c7-a0eb-4fb22f35200a'),
    'red': ('Carte : réduire une expression', '51323225-a919-4642-8ae3-bb3696c6e858'),
    'rac': ("Cours : la racine carrée d'un nombre (carte)", '62812376-ae70-4fb9-9234-9f528c8ba21b'),
    'form': ('Cours : une formule qui relie deux grandeurs (carte)', 'b7d93332-8926-448c-9762-bd092c165226'),
    'tab': ('Cours : formule, tableau et graphique (carte)', '2a739ed3-6723-47bf-bad8-ad191f868a18'),
    'prob': ("Cours : la probabilité d'un évènement", '38f4e971-24fe-4255-a2b1-804e24c7dbfc'),
    'contr': ("Cours : la probabilité de l'évènement contraire", '8e25b3bb-f8ff-4d74-8375-1b6166934e3c'),
    'moy': ("Cours : la moyenne pondérée d'une série (carte)", '9dc7c5b6-312e-441a-9ff6-fe067375c1b4'),
    'med': ("Cours : la médiane d'une petite série (carte)", '81861649-3b7e-465d-b9b1-247192212fb7'),
    'trig': ('Carte : cosinus, sinus et tangente dans le triangle rectangle', '1044ba78-db92-45f5-9af9-6bcb36f8708d'),
    'pyth': ('Cours : le théorème de Pythagore (carte)', 'df0ecc71-9391-473e-be9c-bc54b9c185cb'),
}
# (fichier, fin du titre de la série, cartes, position)
A = [
    ('3-espace', 'Volumes du collège', ['pyr', 'cone'], 2),
    ('3-puissances', "Puissances d'exposant positif", ['puiss', 'mult', 'dix'], 0),
    ('3-puissances', "Inverse d'un nombre", ['inv'], 0),
    ('3-calcul-litteral', 'Somme ou produit ?', ['somme'], 0),
    ('3-calcul-litteral', 'Réduire une somme', ['red'], 0),
    ('2-nombres-reels', 'Racines carrées et rationnels', ['rac'], 0),
    ('2-notion-de-fonction', 'Formules et grandeurs', ['form', 'tab'], 0),
    ('2-probabilites', 'Évènements et probabilités (4e, 3e)', ['prob', 'contr'], 0),
    ('2-statistiques', 'Moyenne, médiane et quartiles (4e, 3e)', ['moy', 'med'], 0),
    ('1_GEN-ajustement', 'Proportions et moyennes', ['moy'], 1),
    ('1_SPE-produit-scalaire', 'Cosinus et Pythagore dans un triangle rectangle', ['trig', 'pyth'], 0),
]
for f, fin, cartes, pos in A:
    p = f'{R}{f}.json'
    d = json.load(open(p))
    [s] = [s for s in d['series'] if s.get('section') and s['title'].endswith(fin)]
    deja = {i['templateId'] for i in s['items']}
    neufs = [
        {'modele': C[c][0], 'templateId': C[c][1], 'quantity': 1, 'delay': 0}
        for c in cartes
        if C[c][1] not in deja
    ]
    s['items'][pos:pos] = neufs
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent='\t')
    print(f, '|', s['title'], ': +', len(neufs))
