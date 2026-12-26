"""Écrit scripts/series/chapitres/2-calcul-algebrique.json à partir de la composition validée
(docs/wip/questions/series-seconde-calcul-composition.py, validée par David le 2026-12-13) et des
11 modèles neufs (scripts/questions/2-series-calcul/, publiés le 2026-12-13).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-13.

Usage : python3 docs/wip/questions/series-seconde-calcul-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-calcul-composition.py'
NEUFS = 'scripts/questions/2-series-calcul'
SORTIE = 'scripts/series/chapitres/2-calcul-algebrique.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod
EXISTANTS = {
    '0369c9ac': ('0369c9ac-5e72-4175-b40b-a23617f23615', 'Calculer avec des puissances de 10'),
    '04b1cc7f': ('04b1cc7f-8630-4ff2-981c-95c2f57d1161', "Puissance d'un produit"),
    '0d2edda7': ('0d2edda7-1d90-46ee-b07d-792ebbd43849', 'Vrai ou Faux : racines et opérations'),
    '15368b02': ('15368b02-73cc-4f0d-b978-fa0d0848eb03', "Définition d'une puissance à exposant négatif"),
    '18e2afca': ('18e2afca-3e36-4dfc-b92b-38c9a6f4bb1a', 'Développer (a + b)² et (a − b)²'),
    '1bb39e2d': ('1bb39e2d-4b9c-4fe2-b434-bfc06894f871', 'Affectation en langage naturel et en Python'),
    '204ac445': ('204ac445-03a6-4c17-b4a3-67704cf664fd', 'Préfixes et puissances de 10'),
    '304f7238': ('304f7238-a67b-43ba-b615-c8982f92a8f3', "Isoler une lettre dans une somme d'inverses"),
    '31f959ed': ('31f959ed-0147-4aea-be5b-979e81d9214a', 'Cours : vrai ou faux sur les règles de calcul des puissances'),
    '33d8874a': ('33d8874a-8443-4323-8a87-000f0a8dba41', 'Calculer avec des écritures fractionnaires'),
    '34e569e7': ('34e569e7-7834-456f-8e48-65b2a1183030', "Opposé d'une expression"),
    '36a37542': ('36a37542-6efd-473d-9d2b-37227e1bcc2f', 'Calcul littéral multiplicatif'),
    '37ef27bc': ('37ef27bc-d17f-4dd2-8825-2a655032b676', "Simplifier la racine carrée d'un carré"),
    '3c235b93': ('3c235b93-5ef5-43fd-aedb-01dd6445bc6d', 'Calculer une expression pour une valeur donnée'),
    '3cacefc5': ('3cacefc5-59a1-498e-a453-fc25369110f9', 'Boucle non bornée (while)'),
    '3e4a8f6c': ('3e4a8f6c-55fe-49d1-bf7d-0ae352e1451a', 'Produit de fractions, en simplifiant avant'),
    '3ec2075b': ('3ec2075b-23e4-4120-a4dd-deaea83d90a2', 'Cours : les règles de calcul sur les puissances'),
    '3f4c0e5f': ('3f4c0e5f-d2dc-4004-a471-bab7e6350514', 'Compléter une affectation'),
    '46b95c39': ('46b95c39-fc13-4e8d-a013-50799dbfd666', 'Problème : une fraction du reste'),
    '498d6d3e': ('498d6d3e-f7bc-4146-934e-b35184a99d8d', "Vérifier l'égalité de deux expressions comportant des racines carrées"),
    '4c79b893': ('4c79b893-f663-4e49-9e33-9fd3bacb7e3b', 'Calculs directs avec des racines'),
    '502e4f97': ('502e4f97-26fa-42e1-b247-e9c57b96f664', 'Problème : fraction faite, fraction restante'),
    '50c3bc2f': ('50c3bc2f-57c4-4f71-852b-128dada545a9', 'Cours : le produit ou le quotient de deux puissances'),
    '516273a4': ('516273a4-899d-4e12-8fe6-6cc1fa055442', 'Une racine carrée existe-t-elle ?'),
    '58e55361': ('58e55361-f06b-441f-9372-2a4b4ea03483', 'Méthode : calculer un produit de puissances de même exposant sans calculatrice'),
    '5ddd58db': ('5ddd58db-f08b-44d4-bc9c-67ee47250ace', "Racine d'un carré parfait"),
    '610a25fb': ('610a25fb-c317-4790-857b-6f9dd3b91648', "Choisir la forme adaptée d'une expression"),
    '634b55b8': ('634b55b8-c626-4689-96e0-4fce37a14218', "Écrire sous la forme d'une seule puissance"),
    '69b33e85': ('69b33e85-7007-4b80-babd-2dd5178c73ca', 'Méthode : écrire un calcul de puissances sous une seule puissance, étape par étape'),
    '73514cdb': ('73514cdb-b018-4aa9-b379-586fa8cd1d74', "Puissance d'un quotient"),
    '747d5773': ('747d5773-0e0d-4094-9c3b-11daef5e2463', 'Écrire un nombre comme une puissance'),
    '777c5d31': ('777c5d31-83df-4b8f-90dd-f6baa3fb6b1f', 'Réduire une expression avec des puissances'),
    '78029184': ('78029184-b834-443c-b7ad-21ea8f095816', 'Méthode : quelle règle de calcul utiliser'),
    '7b4a0268': ('7b4a0268-8d79-455c-b8f4-0af1b84a96f3', 'Quotient de fractions'),
    '8c291e87': ('8c291e87-ce64-48e6-aae6-2405b1e17de2', 'Développer et réduire une expression'),
    '8fb1a23a': ('8fb1a23a-6e98-4b58-8745-caf5fec3dc88', "Valeur d'une puissance"),
    '96ede34c': ('96ede34c-259b-43f0-b920-d9e90003576e', 'Rationaliser un dénominateur'),
    '97ca2ef8': ('97ca2ef8-f842-4077-bf86-ab5ba8a30924', 'Cours : vrai ou faux sur les exposants négatifs'),
    '9882dc64': ('9882dc64-40cd-48ce-9681-4e7a3be923c8', 'Entier + fraction plus petite que 1'),
    '9c51a729': ('9c51a729-917d-41e7-b410-9e5a7fae160d', 'Développer et réduire une somme de produits et de carrés'),
    '9d41aaa0': ('9d41aaa0-a54c-4b29-85ba-212aac7e77d4', "Écrire une suite d'instructions en Python"),
    '9fd3475d': ('9fd3475d-e275-4a79-a497-3f663cd1591f', "Puissances de 10 d'exposant négatif et écriture décimale"),
    'a1f649aa': ('a1f649aa-265e-4dfa-8cc4-f88b978c4140', 'Développer avec une identité remarquable : coefficients négatifs ou fractions'),
    'a5f9a809': ('a5f9a809-4f1e-4b40-a340-13540500cf3f', 'Calculs de fractions avec priorités'),
    'a80f1a52': ('a80f1a52-d7ad-414e-ad42-6f0f2fe4e761', 'Écriture scientifique'),
    'aece0612': ('aece0612-6686-46f6-883f-7326cfecd506', 'Somme et différence de fractions'),
    'b1e27739': ('b1e27739-f316-47b0-b820-989d5b94af10', 'Réduire une racine carrée'),
    'b3db9b3c': ('b3db9b3c-67e3-4031-8489-80836c988654', "Choisir le type d'une variable"),
    'b7785962': ('b7785962-b3a1-491b-988d-fcff7707ef29', "Type d'une variable Python"),
    'bb9cff7b': ('bb9cff7b-f2c7-40ce-af3c-249970ad0a9e', "Multiplier $2$ puissances d'un même nombre."),
    'bcc687bb': ('bcc687bb-7552-408e-9577-b5393aedb465', 'Première puissance qui dépasse un seuil, en Python'),
    'bfbd40fc': ('bfbd40fc-0d37-4af1-9c4f-4fe5c793a74c', 'Programmes de calcul équivalents'),
    'bfdb42c0': ('bfdb42c0-5157-458b-b3f9-00e4deac849c', "Séquence d'instructions"),
    'c1c9cfc3': ('c1c9cfc3-ff82-4d7d-9df8-d32853a59bee', "Application numérique d'une formule"),
    'c32ebff9': ('c32ebff9-7e10-400e-bc06-c376f6991ea8', 'Enlever les parenthèses'),
    'c84a1b13': ('c84a1b13-294a-4f13-b4cd-01fda1b981ff', 'Écrire une formule en Python'),
    'd1648508': ('d1648508-035e-4a2f-abce-87592365038f', 'Factoriser une expression du second degré'),
    'd7aa3f33': ('d7aa3f33-53fb-4529-98da-c8a64a3f0281', "Exprimer une variable en fonction de l'autre"),
    'db1834a6': ('db1834a6-3374-47bd-94c9-87c9aa263604', 'Développer avec des racines'),
    'ec690625': ('ec690625-2ca4-443e-ac1f-563c99219df6', 'Isoler une grandeur dans une formule'),
    'eef988e6': ('eef988e6-95ca-4336-8b9c-2ea1afa18054', 'Factoriser a² + 2ab + b² et a² − 2ab + b²'),
    'efd6bdb4': ('efd6bdb4-5347-455d-9293-1ede6b1cebfe', 'Démontrer que √(ab) = √a × √b'),
    'f3665dda': ('f3665dda-3b8e-498f-a46d-2c2e60b97450', 'Écrire une expression en un seul quotient'),
    'f44a9209': ('f44a9209-32b5-467a-a2c2-2569b00f787d', 'Développer $(a+b+c)^2$'),
    'f57c0a5a': ('f57c0a5a-c76f-402d-8c94-49718f112ac2', 'Réduire une expression avec des racines carrées'),
    'f5cc8558': ('f5cc8558-5bca-437a-beef-e79d0f141b88', 'Développer $(a+b)^3$'),
    'f6d63dfa': ('f6d63dfa-94a6-4be7-b19e-367405c574b6', "Signe d'une puissance"),
    'fa0dd978': ('fa0dd978-a74e-4488-bcfd-026aef0288cc', 'Puissances : bases cachées'),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'Puissances : calculs': '0440f40d-9150-4dc7-915d-a473affcbcae',
    'boucle non bornée': '04da83a6-8fb2-4896-b4ae-834eade061c1',
    'Racines carrées : calculs': '256f3dec-faad-4447-889f-553fd4096453',
    'Nombres et calculs': 'ba60d71a-751d-42f2-96ab-ef3d1780351e',
    'Calcul littéral': 'ce9818ba-e994-4b63-bd17-80833260506d',
    'expressions fractionnaires': '93f2261e-b00d-40a2-84f6-8f5663a87795',
    'Variables et instructions': '506c3771-9751-41eb-9608-6a318fc7c280',
}

# Modèles neufs : préfixe du fichier → (id, titre)
NEUF = {}
for f in sorted(glob.glob(os.path.join(NEUFS, '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    NEUF[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])

# Modèles neufs de chaque série (phase 0 validée), placés en tête : (préfixe, quantité)
NEUFS_PAR_SERIE = {
    1: [('M1', 2)],
    5: [('C1', 1)],
    6: [('M2', 3)],
    9: [('M1', 1), ('M2', 1)],
    10: [('C2', 1), ('C3', 2)],
    12: [('M3', 3)],
    14: [('C4', 1), ('C5', 2)],
    15: [('M4', 3)],
    18: [('M5', 3)],
    20: [('M6', 3)],
    24: [('C3', 1), ('C5', 1), ('M3', 1), ('M4', 1), ('M5', 1), ('M6', 1)],
}

TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}


def item(idt, titre, q, variations=None):
    it = {'modele': titre, 'templateId': idt, 'quantity': q, 'delay': 0}
    if variations is not None:
        it['variations'] = variations
    return it


def existant(m):
    k, q = m[0], m[1]
    return item(*EXISTANTS[k], q, m[2] if len(m) > 2 else None)


assert len(S) == 25, len(S)
series = []
for i, s in enumerate(S):
    typ, forme = TYPES[s['t']]
    items = [item(*NEUF[p], q) for p, q in NEUFS_PAR_SERIE.get(i, [])]
    items += [existant(m) for m in s['m']]
    titre = (f"{COURT} · {s['p']} · Bilan" if s['t'] == 'Bilan'
             else f"{COURT} · {s['g']} · {s['t']}")
    serie = {'title': titre, 'series_type': typ, 'notion': s['r'],
             'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
             'form': forme, 'items': items}
    series.append(serie)
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Choisir la bonne écriture : le calcul algébrique',
                         'id': 'b84ee4d9-a6f8-4549-992a-9708bfeb47f4'},
    'grade': '2',
    'niveauxAcceptes': ['3'],
    'niveauxPreparation': ['3'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
for s in series:
    print(f"  {sum(it['quantity'] for it in s['items']):>3}  {s['title']}")
