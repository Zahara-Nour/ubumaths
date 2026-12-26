"""Écrit scripts/series/chapitres/2-statistiques.json à partir de la composition validée
(docs/wip/questions/series-seconde-statistiques-composition.py) et des 17 modèles neufs
(scripts/questions/2-series-statistiques/, publiés le 2026-12-15).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-15.
Les modèles neufs d'une série (champ « ecrire » de la composition) vont en tête pour les Cours, les
Méthodes et les Bilans, à la fin pour les Applications et les Problèmes.

Usage : python3 docs/wip/questions/series-seconde-statistiques-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-statistiques-composition.py'
NEUFS = 'scripts/questions/2-series-statistiques'
SORTIE = 'scripts/series/chapitres/2-statistiques.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod (tous publiés)
EXISTANTS = {
    '03d8f171': ('03d8f171-09b1-43e3-987d-1c19f963372b', 'Moyenne à partir des moyennes des classes'),
    '1bd7378d': ('1bd7378d-e2e3-4c28-af26-16fa904e58dd', 'Lire une boîte à moustaches'),
    '2eef19dd': ('2eef19dd-4d22-4153-840e-eb4e9949cf59', "Cours : la médiane d'une série (carte)"),
    '3c411c3b': ('3c411c3b-354b-4e66-91ce-64c6308860e0', "Médiane après l'ajout ou le retrait d'une valeur"),
    '476e70f2': ('476e70f2-c358-428e-9fcb-6a123588cb91', 'Cours : vrai ou faux sur les quartiles'),
    '4ce02817': ('4ce02817-c5b4-4500-9d0c-0bbf7be0a662', 'Lire une fonction Python qui renvoie une moyenne'),
    '6acde723': ('6acde723-b599-40ec-99b5-eb22f3c578a4', 'Effectifs cumulés croissants'),
    '6b2b7055': ('6b2b7055-f935-4481-98b2-f0704be3a0f3', 'Comparer deux séries : médiane et écart interquartile'),
    '7a56029d': ('7a56029d-3c3b-4dcd-a7fc-c94912d9d80f', 'Lire un polygone des fréquences cumulées'),
    '7bb351d0': ('7bb351d0-be4f-4b90-a70c-471560537518', 'Problèmes avec les indicateurs'),
    '7ca1d2da': ('7ca1d2da-5519-4968-b903-5003ed4b1502', 'Lire un histogramme'),
    '82ba1365': ('82ba1365-0c8f-4d04-bce2-4c314748e291', 'Interpréter un quartile'),
    '893eb3cd': ('893eb3cd-4c8e-4957-b739-844bcb4caaa7', 'Comparer deux séries : moyenne et écart type'),
    '8d94fd69': ('8d94fd69-4375-4773-8eef-63f59f05a0ce', "Estimer la médiane d'une série regroupée en classes"),
    '90e2e7d8': ('90e2e7d8-4c6a-4ce9-b870-79e300381d14', "Moyenne d'une série regroupée en classes"),
    '96992ea8': ('96992ea8-a78f-433d-90e4-5824ed7afb45', "Médiane d'une série à effectifs"),
    'a4de4154': ('a4de4154-a681-48b9-802a-f5f1b9df6fb9', "Moyenne après l'ajout ou le retrait d'une valeur"),
    'acaa7317': ('acaa7317-3003-4b1a-bde4-ac95bcd3016c', "Quartiles d'une série à effectifs"),
    'afacba84': ('afacba84-9203-4a6c-99a2-aae77914dd8e', "Cours : les quartiles d'une série (carte)"),
    'b73677c8': ('b73677c8-0bb9-4e8d-af79-3a45d30a6a11', 'Comparer deux séries sur leurs boîtes à moustaches'),
    'b7c71958': ('b7c71958-5d88-4828-87d7-5a4964fcb1d1', "Classe médiane d'une série regroupée en classes"),
    'ba0925ce': ('ba0925ce-e338-4a87-91f5-270c55329e0b', 'Linéarité de la moyenne'),
    'c2497d96': ('c2497d96-498e-463a-82a0-611705a6e249', 'Moyenne pondérée'),
    'db441365': ('db441365-b5e1-462a-b351-08688b7f34bd', 'Cours : la boîte à moustaches (carte)'),
    'e647533a': ('e647533a-93c7-4bc8-94e4-b6278dd3cd7a', "Méthode : trouver la médiane d'un tableau d'effectifs, les étapes"),
    'e8990535': ('e8990535-33cf-43c2-ae54-c72a94136afb', 'Interpréter la médiane'),
    'ef92701a': ('ef92701a-a752-42b5-9873-7aa9f2035166', "Écart type d'une série"),
    'f51430d2': ('f51430d2-e6b6-4d38-9d8f-af8638c86243', 'Méthode : le rang de la médiane'),
    'f77e86cf': ('f77e86cf-e00f-41e7-a214-2b5ccefecf01', 'Lire une fonction Python qui renvoie un écart type'),
    'f9145921': ('f9145921-605d-4da9-af55-b2e22e753a90', 'Cours : vrai ou faux sur la médiane'),
    'fd34227a': ('fd34227a-d4af-4dcb-8c35-a76efff3b3a9', "Méthode : le rang d'un quartile"),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'Statistiques': 'e00fbb8a-3363-4fdf-9881-420651325080',
    'Indicateurs': '54b0242b-0477-4443-a9d4-f7b09a9ddbae',
    'Représenter des données': 'd5f49f81-c74a-4e91-a2ec-405f6962c296',
    'moyenne': '7855ef87-35da-4b40-b1dc-6df8bdf88589',
    'médiane': '97ed51ec-1f15-4458-b21a-03862c032ec5',
    'écart-type': '984cf553-c2e1-4a7e-b948-c5525c26c69d',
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


assert len(S) == 21, len(S)
assert len(NEUF) == 17, len(NEUF)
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
    'modeleDeChapitre': {'titre': 'Comparer deux séries : moyenne, médiane, dispersion',
                         'id': 'ed666574-7068-4e80-bc6e-d5007aea392a'},
    'grade': '2',
    'niveauxAcceptes': ['3', '4'],
    'niveauxPreparation': ['4', '3'],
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
