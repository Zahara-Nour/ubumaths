"""Fichier des 36 séries de « Mesurer une aire, mesurer une variation : le calcul intégral » (Tle spé), d'après la
composition validée (2026-12-15) et la phase 0 du lot des 4 modèles neufs (N1 à N4). Copié du générateur des
équations différentielles (series-tspe-equa-diff-fichier.py).

Usage : python3 docs/wip/questions/series-tspe-integrales-fichier.py <worktree> [<dossier des modèles neufs>]
  - composition : series-tspe-integrales-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (export, lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-integrales/ (id écrit par create-questions), ou un autre dossier
    (copie aux ids locaux, pour l'essai en base locale).
Écrit scripts/series/chapitres/T_SPE-integrales.json (ou, avec un dossier de modèles neufs donné, ce fichier dans
le scratchpad : sortie = 3e argument).
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-integrales-composition')

W = sys.argv[1]
DOSSIER_NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/tspe-series-integrales'
OUT = sys.argv[3] if len(sys.argv) > 3 else W + '/scripts/series/chapitres/T_SPE-integrales.json'
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15) : Intégration > …
NOEUDS = {
    'Intégration': 'e27a4755-c362-4e46-b5e1-3ee2581dabe3',
    'Intégrale et aire': '7edbe90f-eb83-4186-9014-8a8f2fbddd84',
    'aire algébrique': '67c9888e-f15c-4bb8-81c6-28d6ff624089',
    'aire entre deux courbes': '7e5dc2c7-9060-4a2d-8d9a-38fed678ae54',
    "Calcul d'intégrales": '83a394d1-ba60-4dcc-82b5-642908b88925',
    'intégration par parties': 'a6d00328-4702-40ed-afbc-839673b0ee60',
    'linéarité': '51b02c02-fae2-45e5-aec0-4699f0c37d7e',
    'méthode des rectangles': '1df44081-d11c-4dbb-9a4a-03c4c3f8cf8c',
    'par une primitive': '607fd944-ac11-49d9-9625-0ad246b63a54',
    'positivité et inégalités': '0cc8d703-c7f8-42e9-970e-1d4af24901d1',
    'relation de Chasles': '46768b38-3bf4-4404-80a3-7e5a7e01eee0',
    "suites d'intégrales": 'c1701651-2bf4-42d7-9122-45597fe46fcc',
    'Fonction intégrale': '40a5df0a-110f-43f1-b046-3eb898c7c3d7',
    "dérivée d'une fonction intégrale": '05c3048e-6cbc-4110-845f-ade63096906e',
    'Valeur moyenne': '933094d2-56ef-4c43-9658-18b9e9294354',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-15) : id8 -> (id, titre, nombre de variations)
EX = {
    '0b85dc50': ('0b85dc50-b2e6-4343-a81b-98b27752743f', "Démontrer que la fonction intégrale d'une fonction positive croissante est une primitive", 4),
    '1093da29': ('1093da29-4e73-4403-be21-4b25e9eb4b37', 'Intégrale de cos et de sin', 3),
    '164edf6b': ('164edf6b-d68c-4a19-8f81-1a0d596496a4', 'Aire entre deux courbes', 3),
    '22f0fe4b': ('22f0fe4b-59dd-4750-ac1b-78417647246b', 'Approcher une aire par deux suites adjacentes', 4),
    '2378be0c': ('2378be0c-a9ff-4f53-9c35-bf13a873d7e7', 'Cours : intégrale et aire (choix)', 4),
    '272e09a9': ('272e09a9-37c5-4ea9-a926-9b38d704095b', 'Cours : la méthode des rectangles (carte)', 2),
    '298e2335': ('298e2335-130a-4121-ab16-51c800b2edb0', 'Interpréter une valeur moyenne en contexte : vitesse moyenne', 1),
    '2bab4895': ('2bab4895-561d-4f01-b90f-ae211708a3d7', 'Méthode : une aire, quelle intégrale écrire ?', 4),
    '2c643669': ('2c643669-9389-4ee0-b99a-16f91a7df3d0', "Calculer l'aire sous une courbe", 5),
    '2f0add65': ('2f0add65-4ac6-4f63-87a6-fc8ba0e6bce6', 'Dériver un produit avec une exponentielle', 3),
    '31defbfe': ('31defbfe-6b65-4b30-9c42-f60eab110f23', "Existence de primitives d'une fonction continue", 2),
    '34e6278f': ('34e6278f-4a07-4852-a639-18d6bc2fc89f', 'Cours : la relation de Chasles pour les intégrales (carte)', 2),
    '3b396d9c': ('3b396d9c-5e35-42dd-8c21-f63323418f37', 'Relation de Chasles pour les intégrales', 3),
    '3e7d47c6': ('3e7d47c6-cd88-4fde-b66c-9e676129de04', 'Cours : la valeur moyenne est entre le minimum et le maximum', 4),
    '4625cdec': ('4625cdec-00da-44bf-86ca-f73bc18ef073', 'Méthode des trapèzes en Python', 3),
    '49aaf323': ('49aaf323-eee2-4387-855f-87578150ca29', 'Programmer la méthode des milieux en Python', 3),
    '4cf87b77': ('4cf87b77-b2f9-4681-b98c-f7a7448a277a', 'Méthode de Monte-Carlo pour une intégrale en Python', 3),
    '4f95bcc7': ('4f95bcc7-0fad-43af-9808-815a4b33b7f7', "Programmer l'algorithme de Brouncker pour ln 2 en Python", 3),
    '54b8bd27': ('54b8bd27-7c13-433a-91c1-eb565cb06957', "Cours : l'intégrale, une aire (carte)", 2),
    '5e702745': ('5e702745-c4ba-4d75-9188-902ac7373531', 'Fonction x ↦ ∫ₐˣ f(t) dt : sens de variation et valeur en a', 2),
    '6035aa61': ('6035aa61-12d4-4a6e-82b1-9455d46fae82', "Suite d'intégrales", 5),
    '6153f201': ('6153f201-5f09-41ac-b125-338793099582', 'Cours : la fonction intégrale (carte)', 2),
    '6d82f15f': ('6d82f15f-ba0a-4dae-a00b-e7a453dd4e13', 'Programmer la méthode des trapèzes en Python', 3),
    '6e4e779c': ('6e4e779c-cbe0-4061-b6d1-ad7e2ae6ddc1', "Démontrer la formule d'intégration par parties", 4),
    '6ed907d7': ('6ed907d7-03b3-43b2-b737-37bf7c633f16', "Intégrale d'une fonction positive : aire d'une figure simple", 4),
    '72ac333e': ('72ac333e-4d40-44d3-bd27-25e8fd775729', "Calcul de l'aire d'un triangle quelconque.", 7),
    '74a9a876': ('74a9a876-0edb-41ae-99a0-d4bec159245a', 'Cours : la valeur moyenne, formule et sens (carte)', 2),
    '74da1cd6': ('74da1cd6-9220-4170-8419-5274fb8b4348', 'Positivité et intégration des inégalités', 4),
    '76843d15': ('76843d15-31fa-42a3-9da3-8ee1490d6018', "Valeur moyenne d'une fonction sur un intervalle", 4),
    '7a0b795c': ('7a0b795c-b802-44c2-b06c-e3631610908c', 'Encadrer une valeur moyenne', 1),
    '821df556': ('821df556-58d5-4fa1-99a0-40d44158188c', "Cours : dérivée d'un produit", 2),
    '822d0318': ('822d0318-0c4d-4e60-9c4d-1082302e09f3', 'Méthode des rectangles : calculer la somme pour n petit', 3),
    '894e6a02': ('894e6a02-62a0-46b1-b93e-0dfa4684b902', 'Programmer la méthode des rectangles en Python', 3),
    '8997f7c6': ('8997f7c6-4a99-44e0-bd03-e76c7e69c596', 'Dériver un produit', 5),
    '95ee8348': ('95ee8348-8d34-4cf4-a798-544ee0622aa7', 'Dérivée de x ↦ ∫ₐˣ f(t) dt', 2),
    'a32e6d38': ('a32e6d38-6472-41fe-8499-cb4a85a9b718', "Intégrale d'une fonction de signe quelconque : aire algébrique", 3),
    'a497be81': ('a497be81-5073-45d7-8342-44405c64eb21', 'Cours : la fonction intégrale (choix)', 3),
    'a4fab858': ('a4fab858-4011-4fda-9dec-5a3550ffa589', 'Encadrer Hₙ par des intégrales', 5),
    'a5965651': ('a5965651-580e-4e6a-b028-0ba03889c314', 'Cours : calculer une intégrale avec une primitive (carte)', 2),
    'affbbde3': ('affbbde3-d883-401a-a190-6145bfac350f', 'Estimer graphiquement une intégrale', 2),
    'b4554528': ('b4554528-8ca6-4966-8850-f541fe91d505', "Formule d'intégration par parties", 3),
    'b52c53d8': ('b52c53d8-df28-48a3-b494-56fb1cd72009', "Calculer une intégrale à l'aide d'une primitive", 7),
    'b9d542d5': ('b9d542d5-467c-429e-a4ef-dbc918067673', 'Estimer graphiquement une valeur moyenne', 1),
    'baf6dc34': ('baf6dc34-8ffb-4e8f-bac7-a59775d18e0d', 'Algorithme de Brouncker pour ln 2 en Python', 3),
    'c537dba8': ('c537dba8-9413-47c7-86f6-4f4fdd5af0a7', "Cours : la valeur moyenne d'une fonction", 4),
    'c9cd3e4e': ('c9cd3e4e-acdf-4696-bf88-6f958e786de5', 'Méthode des milieux en Python', 3),
    'caa5cd6f': ('caa5cd6f-958e-45fc-a009-c8bd123f845e', 'Méthode : une intégrale, valeur exacte ou estimation ?', 4),
    'cbf68747': ('cbf68747-4c79-4ba0-8ee9-8c0ac6b6acb5', '∫ = F(b) − F(a) avec une primitive donnée', 5),
    'dc220b3b': ('dc220b3b-f555-44ba-8425-fcf24f7db10f', "Aire d'une figure composée : ajouter", 3),
    'dc5ae580': ('dc5ae580-3cc3-4565-a52d-110e429c73ca', 'Programmer la méthode de Monte-Carlo pour une intégrale en Python', 3),
    'dd0ee69a': ('dd0ee69a-2203-47a3-b2b8-af70a77281d3', 'Encadrer une intégrale', 2),
    'e05ecec7': ('e05ecec7-216a-4ab6-89ea-5fd8f09ff731', 'Aire sous la parabole par Monte-Carlo', 3),
    'e206964d': ('e206964d-c612-43df-a086-33b6180bd14b', "Aire d'une figure composée : retrancher", 3),
    'e68152f7': ('e68152f7-f990-4788-ae8f-0e49ec6e2778', "Linéarité de l'intégrale", 3),
    'ef513335': ('ef513335-c26e-4dd4-a92e-cd713d3cf003', 'Problème : interpréter une intégrale en contexte (coût, énergie, Gini)', 5),
    'f26151ff': ('f26151ff-9b70-414b-9c92-b53a1839bd79', 'Interpréter une intégrale en contexte', 2),
    'f3ae46e9': ('f3ae46e9-f305-429e-b9e9-f33d0062b7f0', "Calcul de l'aire d'un triangle rectangle.", 7),
    'fafe2d94': ('fafe2d94-06f5-43b4-b720-611708835b2b', 'Majorer une intégrale par une autre fonction', 3),
    'fc2ea212': ('fc2ea212-c23b-407a-b4b7-6f3a48b40ef5', 'Intégration par parties', 7),
}
# Total par série annoncé à la composition (dans l'ordre de S), puis les Préparations
TOTAUX = [5, 7, 4, 4, 1, 3, 9, 6, 6, 6, 4, 7, 6, 4, 4, 3, 13, 6, 9, 5, 11, 4, 5, 5, 4, 4, 8, 3, 5, 8, 9, 6, 8, 8,
          10, 7]

neufs = {}
for f in sorted(glob.glob(DOSSIER_NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f).split('-')[0]] = (d.get('id'), d['title'],
                                                bool(d.get('options', {}).get('courseCard')), len(d['variations']))
assert sorted(neufs) == sorted(COMPO.ECRIRE), sorted(neufs)
assert all(n[0] for n in neufs.values()), 'modèle neuf sans id : create-questions --publier pas encore passé'


def item(ident, titre, q, nv, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        assert all(0 <= v < nv for v in variations), (titre, variations)
        it['variations'] = variations
    else:
        assert q <= nv, (titre, q, nv)
    return it


def existant(m):
    ident, titre, nv = EX[m[0]]
    return item(ident, titre, m[1], nv, m[2] if len(m) > 2 else None)


def neuf(c, bilan):
    cle, q = c if isinstance(c, tuple) else (c, 1)
    ident, titre, carte, nv = neufs[cle]
    assert not (bilan and carte), cle
    return item(ident, titre, 1 if bilan else q, nv)


series = []
places = set()
for s in COMPO.S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    bilan = t == 'Bilan'
    items = [existant(m) for m in s['m']] + [neuf(c, bilan) for c in s['ecrire']]
    if not bilan:
        places.update(c[0] if isinstance(c, tuple) else c for c in s['ecrire'])
    titre = f'{COURT} · {p} · {t}' if bilan else f'{COURT} · {g} · {t}'
    # « Pour aller plus loin · Problèmes » existe déjà dans d'autres chapitres du niveau : partie dans le titre
    if g == 'Pour aller plus loin':
        titre = f'{COURT} · {p} · {g} · {t}'
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})
for prep in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 36, len(series)
totaux = [sum(i['quantity'] for i in s['items']) for s in series]
assert totaux == TOTAUX, totaux
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(set(ids)) == len(ids), ('modèle deux fois dans une série', s['title'])

doc = {'modeleDeChapitre': {'titre': 'Mesurer une aire, mesurer une variation : le calcul intégral',
                            'id': '4ecf0a50-e202-435a-8f9a-262997142fb0'},
       'grade': 'T_SPE', 'niveauxAcceptes': COMPO.NIVEAUX_ACCEPTES, 'niveauxPreparation': ['5', '1_SPE'],
       'series': series}
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(totaux), 'questions ->', OUT)
