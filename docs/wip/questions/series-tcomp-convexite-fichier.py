"""Fichier des 10 séries de « Décrire la courbure d'une courbe : la convexité » (Tle comp.),
d'après la composition validée par David (2026-12-14). Aucun modèle neuf.

Usage : python3 docs/wip/questions/series-tcomp-convexite-fichier.py <worktree>
  - composition : series-tcomp-convexite-composition.py (id courts, quantités, variations retenues) ;
  - modèles : ids, titres, nombre de variations et cartes lus en prod (export, lecture seule, 2026-12-14), ci-dessous.
Écrit scripts/series/chapitres/T_COMP-convexite.json.
"""
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-convexite-composition')

W = sys.argv[1]
COURT = 'Term Comp'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {
    'Convexité': '64989d55-dbb7-49e7-ba4a-38211c6395f0',
    'caractérisations': 'bb6041aa-f295-4b56-85d3-7a34b76cb3bd',
    'dérivée seconde': '1b4cc141-9672-44b4-bc4d-6292e0036738',
    "point d'inflexion": 'd73c91a2-355d-465e-9be4-00c84bfb0b6f',
}
# Modèles retenus (prod, tous publiés, 2026-12-14) : id8 -> (id, titre, nombre de variations, carte)
EX = {
    '02253f0a': ('02253f0a-6357-4c06-be35-4982684860e2', 'Reconnaître une courbe à partir de celle de f″', 2, False),
    '05387201': ('05387201-2403-409a-8ebe-5898b6e77e3c', 'Équation de la tangente à un polynôme', 2, False),
    '05e4d81e': ('05e4d81e-fa66-4a92-8715-4cfe39b30abf', "Cours : point d'inflexion", 2, True),
    '07c21a6f': ('07c21a6f-3b25-4b8c-9bfd-17f229878ae5', 'Cours : fonction convexe, fonction concave', 2, True),
    '08a60264': ('08a60264-bc14-40df-a10f-406c8c578a14', "Convexité en situation : le point d'inflexion d'une propagation", 2, False),
    '08f9ad7b': ('08f9ad7b-7885-474f-b0a1-630a8847140e', "Abscisse d'un point d'inflexion", 4, False),
    '11c4907f': ('11c4907f-f86b-4fad-b5eb-0354568f9814', 'Méthode : les étapes pour étudier la convexité', 2, False),
    '12ed13ec': ('12ed13ec-d4d8-43e2-9da0-48eff48effc9', 'Convexité : position par rapport aux sécantes', 3, False),
    '21840f6c': ('21840f6c-e705-4ce7-b400-af9ca3ca195b', "Reconnaître l'allure d'une courbe à partir de tableaux", 2, False),
    '225c8682': ('225c8682-ad81-44c1-b821-e94af0530958', 'Convexité : lecture sur la courbe de f″', 2, False),
    '37ce7759': ('37ce7759-c2fa-4353-a726-f0c942284053', 'Convexité : lecture sur la courbe de f', 3, False),
    '3d6820c8': ('3d6820c8-8ede-4652-ba0d-0c3f2cca515e', 'Méthode : que lire pour trouver f′(a) sur un graphique ?', 3, False),
    '5ffe398a': ('5ffe398a-1f35-4681-8b47-e123e3ee03f7', "Point d'inflexion lu sur la courbe de f″", 2, False),
    '782bf7f8': ('782bf7f8-b6af-43f2-a1d7-78089cdb9485', 'Lire les variations de f sur la courbe de f′', 4, False),
    '7b5a733c': ('7b5a733c-eeca-400b-bfef-350e2a1810fa', 'Convexité en situation : coût de production et coût marginal', 2, False),
    '8556b0dd': ('8556b0dd-d977-46f3-9ca3-69db15b43c46', 'Cours : signe de f′ et sens de variation de f', 3, False),
    '8784b67b': ('8784b67b-10c0-42e7-95b3-bcebdcab8208', 'Cours : équation de la tangente en a', 1, True),
    '9102bbb0': ('9102bbb0-1e20-45d0-9af6-575a6a6f1f86', "Point d'inflexion lu sur la courbe de f′", 2, False),
    '91841156': ('91841156-6c8a-47db-9bd1-d0d317f3a5fd', 'Signe de f′(a) ou de f″(a) lu sur la courbe de f', 2, False),
    '98f9d4b2': ('98f9d4b2-ebdd-4ed9-81a4-deb2e5b58c07', "Point d'inflexion : lecture graphique", 2, False),
    'a3fa892a': ('a3fa892a-6b80-4d70-857d-dbb98ffbc117', 'Calculer une dérivée seconde', 4, False),
    'a80a780f': ('a80a780f-bed5-404c-b5fe-db4211437ac8', "Caractérisations de la convexité et du point d'inflexion", 5, False),
    'b7d181d7': ('b7d181d7-3526-4819-90ae-8359240c520e', 'Cours : la dérivée seconde', 2, True),
    'bf866011': ('bf866011-2684-4a39-8c12-d9d127afbee4', 'Méthode : que regarder pour étudier la convexité ?', 4, False),
    'c4775a3a': ('c4775a3a-114f-41bb-a469-d29c5484dde7', 'Intervalle de convexité ou de concavité par le signe de f″', 5, False),
    'cfd13223': ('cfd13223-e81b-427b-8a99-f7c126b9ad19', 'Convexité et croissance de la dérivée', 4, False),
    'd90214d4': ('d90214d4-6691-4e88-ab86-191ab6f59842', 'Cours : nombre dérivé et pente de la tangente', 3, False),
    'ddf2124e': ('ddf2124e-66fe-46ed-a25b-a38557bd28a3', "Cours : dérivée seconde de x³, de e^(kx), d'un trinôme", 3, False),
    'e3e19d28': ('e3e19d28-b41b-48f3-9aaa-bc8bfeeacea7', 'Convexité : lecture sur la courbe de f′', 2, False),
    'e581889f': ('e581889f-68be-4149-8234-1e0820a1054d', "Cours : taux de variation et pente d'une sécante", 2, False),
    'ec3e3311': ('ec3e3311-403f-4e88-aa8c-f0fbb174eae0', "Cours : vrai ou faux sur les points d'inflexion", 4, False),
    'eeb72d3a': ('eeb72d3a-8a31-494a-afcf-6a6a580dfe69', 'Convexité : position par rapport aux tangentes', 5, False),
    'fdbc6cb0': ('fdbc6cb0-7612-4c8a-8028-5028b16548df', 'Courbe de Lorenz et indice de Gini', 4, False),
}


def item(m, bilan=False):
    id8, q = m[0], m[1]
    variations = m[2] if len(m) > 2 else None
    ident, titre, nv, carte = EX[id8]
    assert not (bilan and carte), titre
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations) and all(0 <= v < nv for v in variations), (titre, q, variations)
        it['variations'] = variations
    else:
        assert q <= nv, (titre, q, nv)
    return it


series = []
evaluables = set()
groupes = {}  # groupe -> modèles évaluables
for s in COMPO.S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    if t != 'Bilan':
        ev = {m[0] for m in s['m'] if not EX[m[0]][3]}
        evaluables |= ev
        groupes.setdefault(g, set()).update(ev)
    else:
        # bilan validé : des modèles évaluables de la partie, au moins un par groupe
        # (02253f0a et 91841156, lectures graphiques, n'y sont pas, comme en Tle spé)
        b = {m[0] for m in s['m']}
        assert b <= evaluables, b - evaluables
        assert all(b & ev for ev in groupes.values()), groupes
        assert all(m[1] == 1 for m in s['m'])
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme,
                   'items': [item(m, t == 'Bilan') for m in s['m']]})
for prep in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [item(m) for m in prep['m']]})

titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 10, len(series)

doc = {'modeleDeChapitre': {'titre': "Décrire la courbure d'une courbe : la convexité",
                            'id': '303246f0-9959-499e-8d56-c49d3db6dab4'},
       'grade': 'T_COMP', 'niveauxAcceptes': COMPO.NIVEAUX_ACCEPTES, 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-convexite.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
