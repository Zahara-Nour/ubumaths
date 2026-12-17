"""Écrit scripts/series/chapitres/2-tableaux-croises.json à partir de la composition validée
(docs/wip/questions/series-seconde-tableaux-croises-composition.py, validée par David le 2026-12-16) et des
8 modèles neufs (scripts/questions/2-series-tableaux-croises/, relus par David le 2026-12-16).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-16.

Usage : python3 docs/wip/questions/series-seconde-tableaux-croises-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-tableaux-croises-composition.py'
NEUFS = 'scripts/questions/2-series-tableaux-croises'
SORTIE = 'scripts/series/chapitres/2-tableaux-croises.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod (tous publiés)
EXISTANTS = {
    '0757d69d': ('0757d69d-2f87-4f25-aa62-ad1785fc35d8', 'Cours : fréquence marginale ou conditionnelle ?'),
    '21ebfb57': ('21ebfb57-d44b-4be7-878e-d159fefda924', 'Calculer une fréquence'),
    '2405ca31': ('2405ca31-d856-454d-9e1e-682ec371e088', "Tableau croisé d'après des données brutes"),
    '278487f5': ('278487f5-2652-4876-befd-d6441c8eb6cf', 'Cours : exprimer une proportion en pourcentage'),
    '62105594': ('62105594-17b0-4a0e-91e1-f5be360db13f', 'Calculer une fréquence marginale'),
    '82101744': ('82101744-ff4a-432e-bd5d-fb55cb16287b', 'Filtrer des individus avec ET, OU, NON, en Python'),
    '82ffb442': ('82ffb442-389c-4789-9062-8000853aafef', 'Cours : tableau croisé, vrai ou faux'),
    '89e928a4': ('89e928a4-e0bf-4ba7-a3b8-46ff8abae375', 'Compléter un tableau croisé par les effectifs'),
    '9bedbaf4': ('9bedbaf4-d5d1-4464-947d-19b8946452ab', "Comparer deux groupes à l'aide de diagrammes"),
    'ade95ae4': ('ade95ae4-5374-4bb3-b31b-02b61e3c1ccc', 'Exprimer une proportion en pourcentage'),
    'b08b60c8': ('b08b60c8-a486-45c5-8899-515cfa613c6b', 'Problème : comparer deux groupes avec un tableau croisé'),
    'b6ab5599': ('b6ab5599-6995-4eea-9701-cde577c43541', 'Compléter un tableau croisé avec une fréquence conditionnelle'),
    'ba16b4f4': ('ba16b4f4-65d2-4850-8a9c-2b543f8cb379', 'Reconnaître une fréquence conditionnelle'),
    'bb9b2cc5': ('bb9b2cc5-306c-4196-bd77-c89b3b898bb6', 'Cours : comparer deux groupes, vrai ou faux'),
    'c382e240': ('c382e240-277c-44eb-a79d-e6a763daa8bf', 'Lis un tableau (grands nombres, décimaux, double entrée)'),
    'd64946e4': ('d64946e4-9383-484b-a9e8-41c9d8e208c3', 'Reconnaître une fréquence marginale'),
    'e5da67bb': ('e5da67bb-79db-47c0-986e-02f99c195ecb', 'Fréquence conditionnelle à partir de deux listes, en Python'),
    'eb0dcd85': ('eb0dcd85-af63-442c-9bf4-3848b15891ea', "Lire un tableau croisé d'effectifs"),
    'ed96107e': ('ed96107e-a0ba-49a2-afad-e5c75d5c4c3e', 'Calculer une fréquence conditionnelle'),
    'f60a9ce4': ('f60a9ce4-7051-4c43-b94b-17e51c40017f', 'Méthode : quelle fréquence pour comparer deux groupes ?'),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    "tableau croisé d'effectifs": '20901f3c-0801-4b82-9701-2bc81b72d608',
    'fréquences marginales et conditionnelles': '794d04f6-7bf8-4694-9f1e-95e462adfe1c',
    'Tableaux croisés': '6924738e-9806-4033-98a9-44a4b9ff2a78',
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


assert len(S) == 14, len(S)
assert len(NEUF) == 8, len(NEUF)
series = []
for s in S:
    typ, forme = TYPES[s['t']]
    # Modèles neufs en tête (« ecrire » de la composition), puis l'existant
    items = [item(*NEUF[p], q) for p, q, _ in s['ecrire']]
    items += [existant(m) for m in s['m']]
    if s['t'] == 'Bilan':
        titre = f"{COURT} · {s['p']} · Bilan"
    else:
        titre = f"{COURT} · {s['g']} · {s['t']}"
    series.append({'title': titre, 'series_type': typ, 'notion': s['r'],
                   'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
                   'form': forme, 'items': items})
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Croiser deux caractères : les tableaux croisés',
                         'id': '2bd7ed41-9e2d-4a0f-af85-c648ecf52208'},
    'grade': '2',
    'niveauxAcceptes': ['1_GEN', '1_TECHNO'],
    'niveauxPreparation': ['6', '5'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
for s in series:
    print(f"  {sum(it['quantity'] for it in s['items']):>3}  {s['title']}")
print('  total', sum(it['quantity'] for s in series for it in s['items']))
