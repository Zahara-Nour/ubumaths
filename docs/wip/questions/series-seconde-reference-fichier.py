"""Écrit scripts/series/chapitres/2-fonctions-de-reference.json à partir de la composition validée
(docs/wip/questions/series-seconde-reference-composition.py) et des 17 modèles neufs
(scripts/questions/2-series-reference/, publiés le 2026-12-15).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-15.
Les modèles neufs d'une série (champ « ecrire » de la composition) vont en tête pour les Cours, les
Méthodes et les Bilans, à la fin pour les Applications et les Problèmes.

Usage : python3 docs/wip/questions/series-seconde-reference-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-reference-composition.py'
NEUFS = 'scripts/questions/2-series-reference'
SORTIE = 'scripts/series/chapitres/2-fonctions-de-reference.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod (tous publiés)
EXISTANTS = {
    '05e8453d': ('05e8453d-71c7-443b-8045-72291ed5e860', 'Résoudre √x = k'),
    '08c059b8': ('08c059b8-2efc-483e-9a7d-cdb9d146c9f9', 'Résoudre graphiquement une inéquation x² < k'),
    '0cecc7f2': ('0cecc7f2-9741-4d83-ad08-99b5d0c3007c', 'Signe des fonctions de référence'),
    '1048e462': ('1048e462-5585-4cf1-8915-2c6d7bf95244', 'La fonction inverse'),
    '1ac09759': ('1ac09759-00b1-498f-ae7c-2a773ca175c4', 'Résoudre graphiquement une équation √x = k'),
    '214f91c0': ('214f91c0-997a-4086-9fd9-747f0311ca30', 'Résoudre 1/x < k'),
    '23908ef7': ('23908ef7-a9ac-4218-a8a7-5faf479a8158', 'Signe de la fonction valeur absolue'),
    '275cb665': ('275cb665-f0ab-4649-8188-df9ae44bb322', 'Comparer des images sur la courbe'),
    '2a249385': ('2a249385-5832-40da-b1f4-afe13707d2c3', 'Résoudre f(x) = k en se ramenant à une fonction de référence'),
    '2d4c0b35': ('2d4c0b35-1eb0-454e-bf7d-e246a65b5055', 'Résoudre graphiquement une inéquation 1/x < k'),
    '37f39db3': ('37f39db3-985b-4ee9-84e1-ad28afeb59df', 'Antécédents par la fonction carré'),
    '4014a007': ('4014a007-61cf-41a4-aa5d-963ebf8636c8', 'Relier les courbes de la fonction racine carrée et de la fonction carré'),
    '4df558f0': ('4df558f0-37b9-4093-a3e4-fdc45a05e847', 'Carré et racine carrée'),
    '4f887f53': ('4f887f53-263e-4ef3-b497-b3b50d83ec59', 'Comparer des images par le sens de variation'),
    '52e58bd6': ('52e58bd6-9482-4501-84a1-19e6a710c5db', 'Résoudre graphiquement une inéquation x³ < k'),
    '5eec6d7d': ('5eec6d7d-a69b-4ef9-bebd-524e28044929', 'Relier une courbe à sa fonction de référence'),
    '60207cfd': ('60207cfd-4e73-455e-9be8-a01f8d4bf37e', 'Résoudre graphiquement une équation 1/x = k'),
    '602bd8d7': ('602bd8d7-589e-4bf5-9b8c-40f113b5e219', 'La fonction carré'),
    '62eae788': ('62eae788-7844-4b17-a9fa-9b938d566dc7', "L'inverse d'un nombre"),
    '70828a15': ('70828a15-57bc-414c-8855-0299e3c704bc', "Encadrer le carré d'un nombre"),
    '71c7933f': ('71c7933f-edca-45b8-9847-b180a8c05196', 'Signe de la fonction carré'),
    '7407f328': ('7407f328-e770-49da-8bc8-38cdf6081b6d', 'La courbe de la fonction carré'),
    '752c6c5e': ('752c6c5e-8bb3-4e35-9d94-1447a07a2cf4', 'Variations de la fonction valeur absolue'),
    '80a87e34': ('80a87e34-251c-481a-a086-7b7add231cc9', 'Résoudre |x| < k'),
    '811f6004': ('811f6004-df26-437a-976d-3ac11eec62be', 'Résoudre x³ < k'),
    '8bc8159f': ('8bc8159f-1095-4b71-ba96-329ffe90471b', 'Résoudre x² < k'),
    '8cb2cdfd': ('8cb2cdfd-d905-4e37-bff4-cceeb774fdc9', 'Résoudre x² = a graphiquement'),
    '98892db9': ('98892db9-7034-4883-89a5-1e64c8b1fc9a', 'Résoudre graphiquement une équation x³ = k'),
    '9c4f6b4f': ('9c4f6b4f-5ad7-4f63-9c6c-de8cb229d8ce', 'Résoudre graphiquement une équation x² = k'),
    'a1cd5403': ('a1cd5403-c607-42d2-a49d-a73d076e1f16', 'Variations de la fonction carré'),
    'a371b402': ('a371b402-df21-4f20-ac46-250ef1a36b7c', 'Résoudre graphiquement une inéquation √x < k'),
    'a3f25691': ('a3f25691-9a4c-4b45-87e1-51c898687f92', 'Démontrer le sens de variation de la fonction carré'),
    'b0a94f05': ('b0a94f05-cd9d-437d-8481-79f619d3d2ac', 'Démontrer le sens de variation de la fonction inverse'),
    'b44e582b': ('b44e582b-a999-43c0-873a-16309427bf59', 'La fonction valeur absolue'),
    'b807cc6c': ('b807cc6c-a78e-4f28-94b1-afa99517d179', 'Résoudre graphiquement une équation |x| = k'),
    'c7840c10': ('c7840c10-3e06-4aa7-ab97-257f80cd16d2', 'Ranger des carrés et des cubes'),
    'cbf00ce7': ('cbf00ce7-71c1-4bec-9dc8-7ae53972cbeb', 'Résoudre graphiquement une inéquation |x| < k'),
    'cd8f96ba': ('cd8f96ba-2aab-4e4f-b0ff-de7dd4713b54', 'Résoudre √x < k'),
    'd28706b9': ('d28706b9-23f4-41f5-a35e-2e62a8b81b15', "Démontrer la position relative des courbes d'équation y = x et y = x² pour x ≥ 0"),
    'd86c9577': ('d86c9577-898c-4c0b-8fc0-bf789c20bc89', 'Résoudre f(x) < k en se ramenant à une fonction de référence'),
    'e7b37987': ('e7b37987-fcb4-42e1-b133-b3b83ba55865', 'Résoudre x³ = k'),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'Fonction carré': 'fef2a93e-22b4-48b3-9dd4-2bd1b043e9dc',
    'x² = k, x² < k': 'b43e40ab-8f4c-448e-a92a-89144d6d8577',
    'Fonction inverse': 'c787b75d-e412-4b0b-a7dd-4987f18c2499',
    '1/x = k, 1/x < k': '608b4ed1-64b8-4376-aa57-f0dba8010d07',
    'Fonction valeur absolue': '0049d7a3-e462-42b5-b270-b8a15fcda402',
    'équations et inéquations': 'e3d5ad7a-425e-4ca8-9d19-a6709b70bd14',
    'Fonction racine carrée': 'd248afdc-5843-4f0c-aad4-d6f775511ea8',
    'Fonction cube': 'a469c6fa-06e2-4581-a972-7ccfa7143c6e',
    'Fonctions': 'b138aafc-ad8a-4c13-8865-46fa2684e888',
    'Généralités sur les fonctions': 'acb6a17e-fce8-4647-86bc-972dfdad0c8f',
    'équations et inéquations f(x) = k': 'f3e4bee0-dc79-4d45-9ad2-540640df7c3b',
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


assert len(S) == 28, len(S)
assert len(NEUF) == 17, len(NEUF)
series = []
for s in S:
    typ, forme = TYPES[s['t']]
    neufs = [item(*NEUF[n], q) for n, q, _ in s['ecrire']]
    anciens = [existant(m) for m in s['m']]
    items = neufs + anciens if s['t'] in ('Cours', 'Méthodes', 'Bilan') else anciens + neufs
    if s['t'] == 'Bilan':
        titre = f"{COURT} · {s['p']} · Bilan"
    elif s['g'] == 'Pour aller plus loin':
        titre = f"{COURT} · {s['p']} · {s['g']} · {s['t']}"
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
    'modeleDeChapitre': {'titre': 'Se faire un répertoire de courbes : les fonctions de référence',
                         'id': 'aef53772-76b8-44d2-a2a4-0bd695ced66c'},
    'grade': '2',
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
