"""Fichier des 19 séries de « Modéliser un phénomène périodique : sinus et cosinus » (Tle spé, ch. 11), d'après la
composition validée (2026-12-14) et le lot des 14 modèles neufs (branche feat/series-tspe-trigo).

Usage : python3 docs/wip/questions/series-tspe-trigo-fichier.py <worktree>
  - composition : series-tspe-trigo-composition.py (id courts, quantités, variations, bilans) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (export, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-trigo/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-trigo.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-trigo-composition')
S = COMPO.S

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {
    'Fonctions trigonométriques': '26ca7245-f68b-423b-a1e3-ba8f10edb5f4',
    'parité et périodicité': '731d1b43-43de-4d7b-985e-36aa00a2be4d',
    'dérivées et variations': 'e11a0649-391b-4a93-8f27-f352f071f6cd',
    'équations': '17ebe7a5-b2e6-4a69-939c-fde0f48bd788',
    'inéquations': '66bba873-56d3-4301-a38d-dcdcf1f2a03f',
}
# Modèles existants retenus (prod, tous publiés, export du 2026-12-14) : id8 -> (id, titre, nombre de variations)
EX = {
    '0a2d3681': ('0a2d3681-eb19-43db-89e9-762c406d9db4', "Dériver une fonction construite avec cos et sin", 4),
    '18855802': ('18855802-b8e9-4fff-bfa8-256cc4d50c31', "Lire la parité sur la courbe d'une fonction trigonométrique", 4),
    '2985f0c7': ('2985f0c7-3b70-44af-b349-cd781fb108d0', "Cours : signes du cosinus et du sinus", 4),
    '32696595': ('32696595-493b-4d81-bee2-d611e1abf84f', "Reconnaître une équation sur le cercle trigonométrique", 1),
    '42f091c1': ('42f091c1-35f2-47e4-8fb3-e38c1bbf0dfd', "Résoudre cos(2x) = a ou sin(2x) = a sur un intervalle", 3),
    '4314e62e': ('4314e62e-6357-4374-856d-69dd36883851', "Résoudre cos x = a ou sin x = a dans ℝ", 2),
    '463f483e': ('463f483e-51e1-49f9-a347-2e33bdef954a', "Résoudre cos x ≥ a ou cos x < a sur un tour", 4),
    '4c4d43dc': ('4c4d43dc-966d-4661-be5c-85272a3d73cf', "Parité d'une fonction trigonométrique : calculer f(−x)", 5),
    '5072030d': ('5072030d-8036-4621-a92b-75df54d371f9', "Lire la période sur la courbe d'une fonction trigonométrique", 4),
    '5a89b292': ('5a89b292-e311-40fb-9115-e6572d031e40', "Cosinus et sinus des angles remarquables", 5),
    '679a2e3e': ('679a2e3e-d034-4c9f-8c8f-5e0b6f545d1a', "Cosinus et sinus d'angles associés", 5),
    '68db64b0': ('68db64b0-95a8-4173-9bae-1125a1e36ea3', "Lire une image sur une courbe", 2),
    '6a461989': ('6a461989-66f1-457d-9673-969e869b7dd5', "Ramener un réel dans [0 ; 2π[", 3),
    '7026a36a': ('7026a36a-dc96-4d46-8c39-950220a60f82', "Étudier les variations d'une fonction avec cos ou sin", 3),
    '77b5e06d': ('77b5e06d-1040-49ca-b8a4-f524ab0448ac', "Variations de cos et sin entre −π et π", 4),
    '7b4b149a': ('7b4b149a-5a82-4aca-8b7f-7ef48d0ffd48', "Reconnaître la courbe d'une fonction trigonométrique", 6),
    '7d552757': ('7d552757-61db-493a-a846-7d2cdc0ec631', "Reconnaître une inéquation sur le cercle trigonométrique", 2),
    '7df468d6': ('7df468d6-647c-4b59-9a6c-026a2279fd86', "Période de x ↦ cos(ax + b) et x ↦ sin(ax + b)", 4),
    '7eec7032': ('7eec7032-a49c-4662-a2af-73c9ef8f2f98', "Parité des fonctions cosinus et sinus", 8),
    '8841143f': ('8841143f-83e3-4f86-ad2a-cda4b6be3102', "Cours : cosinus et sinus d'un réel", 3),
    '8afc09bc': ('8afc09bc-8271-4e40-96a5-78351c893ae9', "Période de la fonction sinus", 1),
    '96b90f36': ('96b90f36-da1d-4d77-be73-ede6ee6420ed', "Lier la courbe de sinus ou cosinus et le cercle", 3),
    '99c772c0': ('99c772c0-3a0c-4f63-b01e-a7da4de812c4', "Équations trigonométriques sans solution", 2),
    '99c7a066': ('99c7a066-5877-41c6-80d8-5f5cf8162d98', "Cours : image d'un réel sur le cercle", 3),
    '9c7fb7cf': ('9c7fb7cf-42b3-462e-9a8b-4c4cd8f37278', "Résoudre cos x ⩽ a ou sin x ⩾ a entre −π et π (bornes comprises)", 4),
    '9e1f0575': ('9e1f0575-389f-4a2a-a8cb-cc0f90f84f2e', "Cosinus et sinus des multiples de π/2", 4),
    'aad6c700': ('aad6c700-242c-40a4-bd13-f24b016a8a59', "Lire le réel associé à un point du cercle", 7),
    'afd9b3ff': ('afd9b3ff-c4ee-4061-ab99-7589aa1dc045', "Résoudre sin x = a sur un tour (valeurs remarquables)", 5),
    'cac2d6ed': ('cac2d6ed-c215-4e58-aaeb-1b314476f41d', "Optimum d'une fonction avec cos ou sin", 3),
    'f52b93c4': ('f52b93c4-ba45-4bb1-8d4f-e9f34f413f65', "Dérivée d'une composée : √u, uⁿ, cos u, sin u", 6),
    'f7194c9d': ('f7194c9d-5056-4444-8a66-78205d1dde32', "Ramener un réel dans ]−π ; π]", 7),
    'f96d3e43': ('f96d3e43-ada2-48e5-a6a8-dc2482a4b650', "Lire un maximum ou un minimum sur une courbe", 2),
    'fccd570b': ('fccd570b-6e51-4fef-88f9-fa7e61a5c673', "Résoudre sin x > a sur un tour", 3),
    'fe0dd759': ('fe0dd759-e471-42a3-a25b-69201ce36882', "Fonction tangente : propriétés, dérivée, tangente", 5),
    'fece187e': ('fece187e-691f-488b-84c6-d37c84173066', "Résoudre cos x = a sur un tour (valeurs remarquables)", 4),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-trigo/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = 'N' + str(int(os.path.basename(f).split('-')[0][1:]))
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')), len(d['variations']))
assert sorted(neufs, key=lambda k: int(k[1:])) == [f'N{k}' for k in range(1, 15)], neufs
assert all(n[0] for n in neufs.values())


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


def neuf(texte):
    """Ligne « ecrire » de la composition : « N2 … ×2 — TSPE-555 » → item (carte ou sans ×n : 1 question)."""
    cle = texte.split(' ')[0]
    ident, titre, carte, nv = neufs[cle]
    corps = texte.rsplit('—', 1)[0]
    q = 1 if carte or '×' not in corps else int(corps.split('×')[-1].split(' ')[0])
    return cle, item(ident, titre, q, nv)


series, places = [], set()
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    if t == 'Préparation':
        series.append({'title': f'{COURT} · Préparation · {g}', 'section': 'Préparation',
                       'items': [existant(m) for m in s['m']]})
        continue
    type_, forme = TYPES[t]
    items = [existant(m) for m in s['m']]
    if t == 'Bilan':
        for cle in s['neufs']:
            ident, titre, carte, nv = neufs[cle]
            assert not carte, cle
            items.append(item(ident, titre, 1, nv))
        titre = f'{COURT} · {p} · Bilan'
    else:
        for e in s['ecrire']:
            cle, it = neuf(e)
            items.append(it)
            places.add(cle)
        titre = f'{COURT} · {p} · {g} · {t}' if g == 'Pour aller plus loin' else f'{COURT} · {g} · {t}'
    serie = {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r]}
    if g is not None:
        serie['group_name'] = g
    serie.update({'part_name': p, 'form': forme, 'items': items})
    series.append(serie)

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 19, len(series)

doc = {'modeleDeChapitre': {'titre': 'Modéliser un phénomène périodique : sinus et cosinus',
                            'id': 'f5d83082-df19-423c-a660-ccfc4e3c8c0a'},
       'grade': 'T_SPE', 'niveauxPreparation': ['1_SPE'], 'series': series}
out = W + '/scripts/series/chapitres/T_SPE-trigo.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
