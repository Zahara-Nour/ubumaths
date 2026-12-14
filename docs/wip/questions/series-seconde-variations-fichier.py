"""Écrit scripts/series/chapitres/2-variations-extremums.json à partir de la composition validée
(docs/wip/questions/series-seconde-variations-composition.py) et des 16 modèles neufs
(scripts/questions/2-series-variations/, publiés le 2026-12-14).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-14.
Les modèles neufs d'une série (champ « ecrire » de la composition) vont en tête pour les Cours, les
Méthodes et les Bilans, à la fin pour les Applications et les Problèmes.

Usage : python3 docs/wip/questions/series-seconde-variations-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-variations-composition.py'
NEUFS = 'scripts/questions/2-series-variations'
SORTIE = 'scripts/series/chapitres/2-variations-extremums.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod (tous publiés)
EXISTANTS = {
    '0d0e88f5': ('0d0e88f5-3825-418f-b12b-d6e541fbecba', 'Lire un coefficient directeur entier'),
    '0d43f797': ('0d43f797-8217-4dfe-a2be-9ee040f1ca35', 'Reconnaître une fonction affine'),
    '15ddcc75': ('15ddcc75-6c66-4ad1-a9e9-cd843241d006', 'Déterminer une image par une fonction affine'),
    '272665a9': ('272665a9-d1d5-4dcd-9051-303bf671d35a', 'Signes de m et p lus sur une droite'),
    '2d014bcb': ('2d014bcb-a938-4674-b221-33225a7ef903', 'Modéliser une situation par une fonction affine'),
    '2d29792b': ('2d29792b-f7d7-4950-90db-9530ca3b02c4', 'Vocabulaire des fonctions affines'),
    '3810a06c': ('3810a06c-a433-41f6-9fbc-533c2acfaf4f', 'Relier courbe et tableau de variations'),
    '39154ac5': ('39154ac5-b4b2-4995-a953-ab980156bce1', 'Extremums lus sur une courbe'),
    '3cacefc5': ('3cacefc5-59a1-498e-a453-fc25369110f9', 'Boucle non bornée (while)'),
    '4f887f53': ('4f887f53-263e-4ef3-b497-b3b50d83ec59', 'Comparer des images par le sens de variation'),
    '51a8db37': ('51a8db37-292e-4e12-8688-a71cddecc576', "Lire l'expression d'une fonction affine sur sa droite"),
    '5a0a2ea8': ('5a0a2ea8-545e-435d-addb-47b6180cb04f', 'Écrire une boucle non bornée en Python'),
    '6670b161': ('6670b161-4120-44a4-a6fd-22c8db71d2a1', 'Fonction affine : variations, signe et droite'),
    '6fc38e87': ('6fc38e87-cafa-4ef7-bda8-c4c8e2caab28', "Démontrer le sens de variation d'une fonction affine"),
    '75fe996a': ('75fe996a-ba8e-4e72-a1c3-536078b8254e', "Résoudre l'équation $f(x)=k$"),
    '7c0ee046': ('7c0ee046-124a-4f90-a84a-9a41042804f7', "Déterminer le sens de variation d'une fonction affine"),
    '7d6cf480': ('7d6cf480-b062-4e45-a593-2e85fbeb28b3', "Pente d'une droite passant par deux points"),
    '7f82d15a': ('7f82d15a-1c46-4bd5-81bc-a9f5e21048ed', "Dresser le tableau de variations d'une fonction lu sur sa courbe"),
    '852e04db': ('852e04db-97e4-43e9-885c-4f5018a444d9', 'Comparer des images avec un tableau de variations'),
    '93bc8b5e': ('93bc8b5e-b2a5-4793-b64e-271601504498', 'Croissante ou décroissante sur un intervalle'),
    '9414e0a3': ('9414e0a3-073c-4cd2-89c4-0d769fe60825', "Lire les coefficients d'une fonction affine sur son expression"),
    '9e35f8ba': ('9e35f8ba-9427-40ad-a62a-13422f50442b', 'Lire un tableau de variations'),
    'a55ad3b4': ('a55ad3b4-6013-455d-83a5-7ee32516c374', 'Résoudre graphiquement une inéquation f(x) < k (affine)'),
    'aeaff491': ('aeaff491-9215-47c0-aba1-c021a335d6d0', 'Résoudre f(x) < k (fonction affine)'),
    'b213f446': ('b213f446-242b-4177-851a-2c50978a9f5f', 'Représenter graphiquement une fonction affine'),
    'b9771108': ('b9771108-fe6a-4f37-8b49-671b5627f5d3', 'Lire un coefficient directeur fractionnaire'),
    'c64028b0': ('c64028b0-2001-4320-a02b-5d0692089d1a', "Lire l'ordonnée à l'origine"),
    'd01cf16b': ('d01cf16b-5e0b-49e6-b950-0f1cf18462ef', 'Approcher un maximum par balayage, en Python'),
    'd49de3f3': ('d49de3f3-05c3-4986-8825-9e13b4544161', 'Résoudre f(x) = k (fonction affine)'),
    'e372112e': ('e372112e-c0f1-4b8d-9fad-cf84372bd1dc', 'Maximum et minimum sur un intervalle'),
    'f34d0f5f': ('f34d0f5f-08fc-40ee-b102-ab835f93681b', "Longueur approchée d'une portion de courbe, en Python"),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'variations': '34c0ff1a-0aad-407f-b7cc-5054fd3f5339',
    'extremums': '7b98a5c5-2d80-4889-bcc5-ca81bac3575e',
    'Généralités sur les fonctions': 'acb6a17e-fce8-4647-86bc-972dfdad0c8f',
    "coefficient directeur et ordonnée à l'origine": 'e3f91bf9-e5d6-4edd-821c-ab6f973b7476',
    'variations et signe': '8e239f0a-1c56-4f29-a3cd-870cb2787f0c',
    'équations': '4add3625-1672-4354-8e0c-8037eab0a4aa',
    'Fonctions affines': '01303d39-dbe9-4183-b3bf-ed703598aec1',
}

# Modèles neufs : préfixe du fichier → (id, titre)
NEUF = {}
for f in sorted(glob.glob(os.path.join(NEUFS, '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    NEUF[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])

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


assert len(S) == 19, len(S)
assert len(NEUF) == 16, len(NEUF)
series = []
for s in S:
    typ, forme = TYPES[s['t']]
    neufs = [item(*NEUF[n], q) for n, q, _ in s['ecrire']]
    anciens = [existant(m) for m in s['m']]
    items = neufs + anciens if s['t'] in ('Cours', 'Méthodes', 'Bilan') else anciens + neufs
    if s['t'] == 'Bilan':
        titre = f"{COURT} · {s['p']} · Bilan"
    else:
        titre = f"{COURT} · {s['g']} · {s['t']}"
    serie = {'title': titre, 'series_type': typ, 'notion': s['r'],
             'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
             'form': forme, 'items': items}
    series.append(serie)
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Repérer un maximum : variations et extrémums',
                         'id': 'c7424f00-a538-4254-a08b-74c2fdd5f73d'},
    'grade': '2',
    'niveauxAcceptes': ['3'],
    'niveauxPreparation': ['3'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
tot = 0
for s in series:
    n = sum(it['quantity'] for it in s['items'])
    tot += n
    print(f"  {n:>3}  {s['title']}")
print('total', tot)
