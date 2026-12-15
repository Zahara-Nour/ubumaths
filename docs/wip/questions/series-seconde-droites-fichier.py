"""Écrit scripts/series/chapitres/2-droites.json à partir de la composition validée
(docs/wip/questions/series-seconde-droites-composition.py, validée par David le 2026-12-15) et des
14 modèles neufs (scripts/questions/2-series-droites/, publiés le 2026-12-15).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-15.

Usage : python3 docs/wip/questions/series-seconde-droites-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-droites-composition.py'
NEUFS = 'scripts/questions/2-series-droites'
SORTIE = 'scripts/series/chapitres/2-droites.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod (tous publiés)
EXISTANTS = {
    '1354f768': ('1354f768-80d4-4436-a418-83bf1f65a345', 'Tracer une droite par un point et sa pente'),
    '2540ca82': ('2540ca82-26ca-443e-a5f7-5f87a49629e3', "Lire un vecteur directeur d'une droite sur un graphique"),
    '2cfae58d': ('2cfae58d-7fdb-45f7-8ea1-777a4a307b5a', 'Tracer une droite donnée par une équation cartésienne'),
    '336451af': ('336451af-1329-4e38-adf3-01a857455c1d', 'Déterminer si deux fonctions affines ont des droites représentatives parallèles'),
    '36c21f21': ('36c21f21-fee5-4d2e-a191-364b42039cd1', "Vecteur directeur d'une droite donnée par une équation"),
    '49df6491': ('49df6491-f424-4560-8fba-a9c302449e3d', "Lire la pente d'une droite sur son équation"),
    '51a8db37': ('51a8db37-292e-4e12-8688-a71cddecc576', "Lire l'expression d'une fonction affine sur sa droite"),
    '5f352295': ('5f352295-0c9e-4a18-9c98-8b423d04886b', 'Cours : vrai ou faux, lire a et b sur une droite'),
    '64f54fc1': ('64f54fc1-1222-4795-bcb9-305262667688', "Points équidistants de l'axe des abscisses et d'un point"),
    '6514d084': ('6514d084-b34e-4277-9e13-c1e3e65e0b78', 'Trois points alignés ?'),
    '6564c2bf': ('6564c2bf-4dbc-4558-8a1f-f2aa149991b4', "Tester l'alignement de trois points en Python"),
    '6e074f0e': ('6e074f0e-0c3a-41b8-b70a-82cb402494b3', "Équation d'une droite passant par deux points"),
    '718b7183': ('718b7183-415b-4a86-bbf1-70a3c1eb0c6c', "Point d'intersection de deux droites"),
    '7a3b209d': ('7a3b209d-05b1-400d-98ba-e57d85639d05', 'Trois points alignés : par une équation de droite'),
    '7c0f1c1a': ('7c0f1c1a-e415-499c-97ac-cb6060f99105', "Équation cartésienne d'une droite"),
    '7d605742': ('7d605742-cf00-4282-b56c-c99aee16ad14', "Reconnaître des vecteurs directeurs d'une droite"),
    '7d6cf480': ('7d6cf480-b062-4e45-a593-2e85fbeb28b3', "Pente d'une droite passant par deux points"),
    '7f308eb4': ('7f308eb4-40f9-408e-9c71-012464d0f79d', "Équation réduite d'une droite"),
    '8009fb19': ('8009fb19-34db-4736-a1bc-ddf88892a863', 'Partie du plan décrite par des inégalités'),
    '8d4bd94d': ('8d4bd94d-73f7-4589-8b3f-67c84edcf778', 'Tracer une droite donnée par son équation réduite'),
    '9a05a09f': ('9a05a09f-636c-4079-9a8c-210a960644d3', "Équation réduite d'une droite par deux points, en Python"),
    'b04072b2': ('b04072b2-1462-4e5e-a686-636edddfd144', "Point d'intersection de deux droites lu sur un graphique"),
    'bd86ee42': ('bd86ee42-a529-43fb-ae24-a3d15265f719', "Méthode : lire a et b sur la droite d'une fonction affine"),
    'c23f5a94': ('c23f5a94-269d-4f2d-915a-ca234cec67a6', 'Deux droites données par leurs équations : parallèles ou sécantes ?'),
    'c6a96fbf': ('c6a96fbf-04be-44c2-a9f0-a8a91689b236', "Démontrer qu'une droite a une équation de la forme ax + by + c = 0"),
    'd4886570': ('d4886570-635f-40b1-a0ed-5e781a9c9a30', "Cours : lire a et b sur la droite d'une fonction affine"),
    'd8a958ba': ('d8a958ba-c6f2-4e6b-b4c9-ee7b370cc03e', "Équation d'une droite par un point et un vecteur directeur"),
    'e6552232': ('e6552232-b549-4966-8863-1cba6f945fcc', "Équation d'une droite par un point et sa pente"),
    'f381c646': ('f381c646-80fa-4cd2-86c0-0c3d9ad934be', "Lire la pente d'une droite sur un graphique"),
    'f53ad892': ('f53ad892-dba0-49b4-badb-0a3b6add8973', 'Deux droites parallèles ?'),
    'f5585668': ('f5585668-2ec1-45d1-a279-d82f45903926', "Lire l'équation réduite d'une droite sur un graphique"),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'vecteur directeur': '93d7c87b-041e-4cbc-a124-b643b29ad72c',
    'équations de droites': 'd04f8c65-cc93-432a-bf13-1efd30a63386',
    'Géométrie repérée': '41a2f42a-5052-4826-bc3b-b67fab9c83a3',
    'colinéarité': '5fed3dde-0161-484e-9f71-97a74d00bf8d',
    'intersection de deux droites': '61a67215-f01f-4373-abbe-874c73f915ab',
    'Géométrie': '808d6f9c-1b5d-4796-86dd-0bdb185b34f1',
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
assert len(NEUF) == 14, len(NEUF)
series = []
for s in S:
    typ, forme = TYPES[s['t']]
    # Modèles neufs en tête (« ecrire » de la composition), puis l'existant
    items = [item(*NEUF[p], q) for p, q, _ in s['ecrire']]
    items += [existant(m) for m in s['m']]
    if s['t'] == 'Bilan':
        titre = f"{COURT} · {s['p']} · Bilan"
    elif s['g'] == 'Pour aller plus loin':
        titre = f"{COURT} · {s['p']} · Pour aller plus loin · {s['t']}"
    else:
        titre = f"{COURT} · {s['g']} · {s['t']}"
    series.append({'title': titre, 'series_type': typ, 'notion': s['r'],
                   'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
                   'form': forme, 'items': items})
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Décrire une droite par un calcul : les équations de droites',
                         'id': '468e3166-e709-4c7e-b4bb-65d96d25670f'},
    'grade': '2',
    'niveauxPreparation': ['3'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
for s in series:
    print(f"  {sum(it['quantity'] for it in s['items']):>3}  {s['title']}")
print('  total', sum(it['quantity'] for s in series for it in s['items']))
