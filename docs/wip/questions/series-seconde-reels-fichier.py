"""Écrit scripts/series/chapitres/2-nombres-reels.json à partir de la composition validée
(docs/wip/questions/series-seconde-reels-composition.py, validée par David le 2026-12-12) et des 19
modèles neufs (scripts/questions/2-series-reels/, publiés le 2026-12-13).

Ids des modèles existants et des nœuds : relevés en prod (lecture seule) le 2026-12-13.

Usage : python3 docs/wip/questions/series-seconde-reels-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-reels-composition.py'
NEUFS = 'scripts/questions/2-series-reels'
SORTIE = 'scripts/series/chapitres/2-nombres-reels.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod
EXISTANTS = {
    '207d451a': ('207d451a-7aba-4824-8bf0-8c70a33a8ad0', 'Encadrer une racine carrée'),
    'e7db99fc': ('e7db99fc-d513-4979-8084-e1caa0279735', "L'ensemble vide"),
    '99af2696': ('99af2696-1482-43e8-bd02-714b279180ed', "Élément d'un ensemble, appartenance"),
    '0598a535': ('0598a535-b015-4367-a775-fccf2e9b3151', 'Intersection de deux ensembles finis'),
    '8c31675a': ('8c31675a-44af-48df-bb3e-cde85a8d3f35', "Réunion, intersection et complémentaire d'intervalles"),
    'c6634cf8': ('c6634cf8-b7d9-42f6-b12d-a504fd32bc34', "Compter les entiers d'un intervalle"),
    'a1a20304': ('a1a20304-015a-4c63-807e-aa69a58cbb7d', "Valeur décimale d'une fraction simple"),
    '939153b6': ('939153b6-9aa8-4a59-809e-071a7d3b8b77', 'Résoudre une équation avec une valeur absolue'),
    '76fad8ba': ('76fad8ba-c075-4dac-8c8c-4185a61af099', 'Estimer un ordre de grandeur'),
    'c1efaedb': ('c1efaedb-a44e-48b7-b9a4-0705fa76adce', "S'assurer de la vraisemblance d'un résultat"),
    '70c52ae9': ('70c52ae9-4bdf-45be-b1e5-6fbde1ede513', 'Nombre rationnel'),
    '30585711': ('30585711-5e3e-40b1-a910-7f5d60b48980', 'Nombres irrationnels de la géométrie'),
    '98eee50d': ('98eee50d-af83-4663-91db-e71129ff1469', 'Un réel appartient-il à un intervalle ?'),
    'e0b6d00a': ('e0b6d00a-cc63-43bb-b2a0-c13d0e0fa00e', 'Comparer deux nombres relatifs.'),
    '6c3ee9e6': ('6c3ee9e6-3c71-4ff9-943b-22691a9a92c7', '« Et » et intervalles'),
    '2069ac7e': ('2069ac7e-ce15-41f3-9b8d-b0ff52fdcb68', 'Représenter un intervalle sur la droite graduée'),
    '7d411132': ('7d411132-aecc-4788-bb06-9c9d27012e1f', "Encadrement d'amplitude donnée"),
    '24aff7b0': ('24aff7b0-dded-4530-b743-1072643bd7be', 'Résoudre une inéquation ax ⩾ b'),
    '55341e85': ('55341e85-6782-4ccd-84a4-8b2d3ef10a80', '« Ou » et intervalles'),
    '06601c87': ('06601c87-7abb-4a3d-a0fc-750d61760faa', "Représenter les solutions d'une inéquation ax ⩾ b"),
    '7abb09ef': ('7abb09ef-bf3b-4e09-b013-777e3d4ad92e', 'Comparer deux fractions'),
    '1e9a534f': ('1e9a534f-b04c-4a1d-88fb-5aba696422e0', '« Ou » : vrai ou faux ?'),
    '64a067cf': ('64a067cf-beb1-4479-9b08-85645937b8e6', "Placer un point d'abscisse relative"),
    '219c9470': ('219c9470-ffe0-48a6-bebf-39fb814ad613', '« Et » : vrai ou faux ?'),
    'ee4e4979': ('ee4e4979-12cf-46c6-b631-ac148b1df005', "Existence d'une racine carrée"),
    '4df558f0': ('4df558f0-37b9-4093-a3e4-fdc45a05e847', 'Carré et racine carrée'),
    'd540f96e': ('d540f96e-6656-434f-bdbd-72347a2232a9', "Calculer la valeur d'une valeur absolue"),
    '9724dc3d': ('9724dc3d-8df6-4c45-b936-439b18ed4c39', 'Réunion de deux ensembles finis'),
    'c22d387e': ('c22d387e-5d6e-4da9-83eb-efc56748e1ea', 'Le bon symbole : ∈, ⊂, ∩, ∪'),
    '66cd841d': ('66cd841d-ddcb-474a-a0fd-c3ab85f25774', 'Encadrer √2 par balayage en Python'),
    'd8f7648f': ('d8f7648f-1187-4867-a048-1cb86b87767d', "Démontrer que 1/3 n'est pas un nombre décimal"),
    'd7392618': ('d7392618-e2e9-4c4e-a4ff-188f4e9f6be1', 'Nombre décimal ou non'),
    '2f1302fe': ('2f1302fe-9caf-42b8-823d-a33dcd9c7681', "Lire l'abscisse d'un point sur une droite graduée"),
    'b720edd7': ('b720edd7-fe00-4ff7-a26a-f23b4dbd72ec', 'Inégalités et intervalles'),
    '5062197a': ('5062197a-5ffa-47bf-805d-8ec39d4445b8', 'Vrai ou faux : inclusion'),
    'f4a12cab': ('f4a12cab-b62e-473e-92f0-b5cdc7e82d19', '|x − a| ⩽ r : un intervalle centré'),
    'b6ece43a': ('b6ece43a-7394-4074-83f9-ab61a7fc155e', "Écrire un décimal comme quotient d'entiers"),
    '22b0a9d6': ('22b0a9d6-2d43-4db8-a3be-599b9f9e3a37', 'Arrondir avec le bon nombre de chiffres significatifs'),
    'd9a627e4': ('d9a627e4-4dbe-44aa-b668-ad70194d6d8e', "Raisonner par l'absurde"),
    '8683328e': ('8683328e-34af-47f6-8a1e-9d53b8f4f9eb', 'Ranger des nombres relatifs'),
    '8de4b8c9': ('8de4b8c9-a2b1-4d71-9325-f03fad245b0e', 'Démontrer que √2 est irrationnel'),
    '726d42bd': ('726d42bd-ec32-4718-ab05-5c26da9c1f72', "Développement décimal illimité d'un nombre réel"),
    '85e575ea': ('85e575ea-bdb6-4358-a920-e7f70bc53334', "Développement décimal périodique d'un rationnel"),
    'da94a049': ('da94a049-ae7d-4c2e-9239-f5b89a077dc8', 'Le plus petit ensemble qui contient le résultat'),
    'e41081cc': ('e41081cc-c3ef-4881-a781-558d86142e2b', '∈, ∉, ⊂ ou ⊄ ?'),
    '37b3a637': ('37b3a637-bd6e-46ae-bf85-a19175d41c9a', 'Résoudre |x − a| > r'),
    'a0018475': ('a0018475-8694-4bfb-8823-b722394687d0', 'Distance entre deux nombres'),
    '10a51999': ('10a51999-6d45-41fb-80db-03b70dfeecb8', 'Arrondir un nombre décimal'),
    'ca1a1201': ('ca1a1201-e819-4ad2-8237-dd61c3d1dbc2', 'Ordre de grandeur : est-ce vraisemblable ?'),
    '896125d8': ('896125d8-9c88-44e3-a1eb-9cf070077634', 'Calculer avec plusieurs valeurs absolues'),
    '9f01ca57': ('9f01ca57-6330-40b6-a423-997ff357a6f3', 'Encadrer entre deux puissances de 10'),
    '3b0a04c0': ('3b0a04c0-1af8-4040-9537-0aef99b31dd0', 'Placer un réel sur une droite graduée'),
    '5b20321f': ('5b20321f-e86a-4a13-b478-1cf4f441e920', 'À quels ensembles de nombres appartient ce nombre ?'),
    'bfcbf381': ('bfcbf381-d454-41f3-9097-939f72c0df16', 'Le plus petit ensemble de nombres'),
    'c99ae1e8': ('c99ae1e8-25bd-4cf4-b2ed-dbcf2b3c672d', 'Encadrement décimal à 10⁻ⁿ près'),
    'd03e49c0': ('d03e49c0-ba65-4e1b-80ef-c595bba65d10', "Calculer la valeur d'une valeur absolue"),
    'a692569a': ('a692569a-ec38-413b-a774-4991d8c88b94', "Lire l'abscisse d'un point"),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'Ensembles (branche)': ('Ensembles', '9bf01295-e760-4f2d-9054-55abe581a376'),
    'Ensembles de nombres': ('Ensembles de nombres', '0c77615b-8e29-4928-892b-670c55da2d7a'),
    'nombres irrationnels': ('nombres irrationnels', '8a06f704-d530-481f-b480-fa4ae6bf2edf'),
    'ℕ, ℤ, 𝔻, ℚ, ℝ': ('ℕ, ℤ, 𝔻, ℚ, ℝ', '95c61310-b86d-49f4-a02e-0aab67893a76'),
    'intervalles': ('intervalles', '26ec6c98-5274-44e1-8b6c-14349d0217f9'),
    'et, ou, non': ('et, ou, non', '60c84755-f27d-4111-9819-26a5dec79db8'),
    'Fonction valeur absolue': ('Fonction valeur absolue', '0049d7a3-e462-42b5-b270-b8a15fcda402'),
    'encadrement': ('encadrement', 'da9d04e7-1292-40c6-baf5-c1c3ca81becc'),
    'arrondis et ordres de grandeur': ('arrondis et ordres de grandeur',
                                       '883b5c2e-93c3-42f8-9f07-78b89d4798fe'),
    'Décimaux : numération': ('Décimaux : numération', 'c1718129-d89c-4291-8015-905e41307b0d'),
}

# Modèles neufs : préfixe du fichier → (id, titre)
NEUF = {}
for f in sorted(glob.glob(os.path.join(NEUFS, '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    NEUF[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])

# Modèles neufs de chaque série (phase 0 validée), placés en tête : (préfixe, quantité)
NEUFS_PAR_SERIE = {
    0: [('A1', 1), ('A2', 1)],
    2: [('B3', 1), ('B4', 1), ('B5', 2)],
    5: [('A2', 1), ('B4', 1), ('B5', 1)],
    8: [('C6', 1), ('C7', 2)],
    11: [('D8', 1), ('D9', 1)],
    12: [('E10', 2), ('E11', 2)],
    14: [('C7', 1), ('D9', 1), ('E10', 1), ('E11', 1)],
    15: [('F12', 1), ('F13', 2)],
    18: [('G14', 1), ('G15', 2)],
    19: [('H16', 2), ('H17', 2)],
    21: [('I18', 1), ('I19', 1)],
    22: [('F13', 1), ('G15', 1), ('H16', 1), ('H17', 1), ('I18', 1), ('I19', 1)],
}

TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}


def item(idt, titre, q):
    return {'modele': titre, 'templateId': idt, 'quantity': q, 'delay': 0}


def nom_groupe(s):
    return s['g'] or NOEUDS[s['r']][0][:1].upper() + NOEUDS[s['r']][0][1:]


series = []
for i, s in enumerate(S):
    typ, forme = TYPES[s['t']]
    items = [item(*NEUF[p], q) for p, q in NEUFS_PAR_SERIE.get(i, [])]
    items += [item(*EXISTANTS[k], q) for k, q in s['m']]
    notion, node_id = NOEUDS[s['r']]
    titre = (f"{COURT} · {s['p']} · Bilan" if s['t'] == 'Bilan'
             else f"{COURT} · {nom_groupe(s)} · {s['t']}")
    series.append({'title': titre, 'series_type': typ, 'notion': notion, 'notion_node_id': node_id,
                   'group_name': s['g'] or (None if s['t'] == 'Bilan' else nom_groupe(s)), 'part_name': s['p'], 'form': forme, 'items': items})
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [item(*EXISTANTS[k], q) for k, q in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Situer et encadrer un nombre : les nombres réels',
                         'id': 'ce0c5746-a661-42fa-9cd2-9e5f38aaec5e'},
    'grade': '2',
    'niveauxAcceptes': [],
    'niveauxPreparation': ['5', '4', '3'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
for s in series:
    print(f"  {sum(it['quantity'] for it in s['items']):>3}  {s['title']}")
