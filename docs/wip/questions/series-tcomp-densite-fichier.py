"""Fichier des 19 séries (et de la Préparation) de « Modéliser une durée aléatoire : les lois à densité » (Tle comp.),
d'après la composition validée (2026-12-15) et le lot des 13 modèles neufs (W1 à W13).

Usage : python3 docs/wip/questions/series-tcomp-densite-fichier.py <worktree>
  - composition : series-tcomp-densite-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/tcomp-series-densite/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_COMP-densite.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-densite-composition')

W = sys.argv[1]
COURT = 'Term Comp'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15) : Probabilités > Autres lois > …
NOEUDS = {
    'Autres lois': '5c6cb025-fb7c-458b-ab90-06ae6f329e11',
    'densité et aire': 'dffd548b-4a55-4631-b468-8d2c3f5286b6',
    'fonction de répartition': 'c9e0c49a-85f8-4534-b0dc-d7d81f44f6fe',
    'espérance et variance': 'd3759728-d642-4de7-b01a-7c794281feed',
    'loi uniforme continue': '81dc08e8-71fe-4efa-a421-dc1d75fbd611',
    'loi exponentielle': 'a91e2bf0-3a85-497e-9b85-08ca2f92f3a8',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-15) : id8 -> (id, titre, nombre de variations)
EX = {
    '00363538': ('00363538-61ad-4399-a10e-f7cc9156dc6d', "L'espérance d'une loi à densité s'écrit ∫ x f(x) dx", 4),
    '2af6296f': ('2af6296f-7863-40db-89de-eda542be5e45', 'Variance à partir de la loi', 3),
    '2bf630e5': ('2bf630e5-d983-4123-a5b8-17a9a0eddbe6', "Simuler un échantillon d'une loi de Bernoulli", 3),
    '3cfcc718': ('3cfcc718-445a-42f5-8d5e-fe4d8339f4bf', 'Loi à densité : constante de normalisation', 2),
    '402235c3': ('402235c3-5517-4375-ba79-3e6a792629ab', 'La fonction de répartition F(x) = P(X ⩽ x)', 5),
    '441d7ed2': ('441d7ed2-54b2-4100-a26c-25ff1913fc33', "Loi uniforme sur [a ; b] : temps d'attente moyen", 1),
    '63ee5d66': ('63ee5d66-5623-4020-9be4-babbe6df97e6', 'Loi exponentielle : durée moyenne', 1),
    '6b26aba3': ('6b26aba3-ed27-43e3-97b9-3c6716b09975', 'Loi à densité : probabilité = aire sous la courbe', 1),
    '6beba468': ('6beba468-287f-45ac-a8ec-8ee810e77bec', "Cours : la somme des probabilités d'une loi vaut 1", 3),
    '7e7533e9': ('7e7533e9-9c12-4626-8310-c6061ab6d907', 'La variance de la loi uniforme', 4),
    '85cdeead': ('85cdeead-5dfc-45e1-bf5a-18abd018d126', "La variance d'une loi à densité s'écrit ∫ (x − E)² f(x) dx", 4),
    '88202a40': ('88202a40-9bce-48f8-8c2c-6e1266e92a26', 'Loi exponentielle : absence de mémoire', 1),
    '89e16891': ('89e16891-1301-4b1c-af75-a8f03ba0dcdb', 'Loi uniforme sur [a ; b] : probabilités', 3),
    '970c2469': ('970c2469-e0d4-4da5-84f4-a4f9fc547cdf', 'La fonction de répartition de la loi exponentielle', 5),
    'acc54a70': ('acc54a70-55b3-412b-95d1-76a815419a6c', 'Cours : calculer P(X ⩽ a) et P(X > a)', 3),
    'b107cbf1': ('b107cbf1-7978-4289-b662-aca886ac7752', 'Simuler un échantillon en Python', 3),
    'bad86bec': ('bad86bec-f4e9-4b2d-b238-7a7339e3f77f', 'Écart-type : valeur exacte', 3),
    'c1e35c06': ('c1e35c06-bcf1-4764-9f3e-bb201d3fcdd7', "Programmer la simulation d'un échantillon en Python", 3),
    'c6b5894c': ('c6b5894c-c753-4dc4-b92b-18702b1f1f81', 'Loi exponentielle : probabilités', 3),
    'd0082259': ('d0082259-d845-4264-a7e6-8e974d540fdf', "Cours : qu'est-ce qu'une loi à densité ?", 4),
    'd5cf3378': ('d5cf3378-6d2b-471c-b01b-0f64bd93a006', "Cours : vrai ou faux sur la variance et l'écart type", 5),
    'd9ac0141': ('d9ac0141-321b-47a0-abf4-8be4f710b0e1', 'Loi uniforme sur [0 ; b] : fonction de répartition', 1),
    'dcb2ce9c': ('dcb2ce9c-0fcf-4b5c-9794-6ec4e11a182b', 'La densité de la loi uniforme', 4),
    'df88eea9': ('df88eea9-eb08-427a-9d19-6037a481ad40', "Espérance d'une loi à densité par une intégrale", 3),
    'ee932813': ('ee932813-f9e4-470e-b950-43807b92cfdc', 'La densité de la loi exponentielle', 5),
    'fba01378': ('fba01378-d2d7-4d44-9236-300a5871ef1c', 'Variance et écart type', 2),
}
# Total par série annoncé à la composition (dans l'ordre de S), puis la Préparation : 119 + 10 = 129
TOTAUX = [5, 4, 7, 3, 3, 9, 3, 9, 6, 10, 5, 6, 6, 8, 8, 9, 7, 3, 8, 10]

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tcomp-series-densite/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = 'W' + str(int(os.path.basename(f).split('-')[0][1:]))
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')), len(d['variations']))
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
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})
for prep in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 20, len(series)
totaux = [sum(i['quantity'] for i in s['items']) for s in series]
assert totaux == TOTAUX, totaux

doc = {'modeleDeChapitre': {'titre': 'Modéliser une durée aléatoire : les lois à densité',
                            'id': 'f8f6c2af-766d-4805-ac63-9feb46d737a5'},
       'grade': 'T_COMP', 'niveauxAcceptes': COMPO.NIVEAUX_ACCEPTES, 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-densite.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(totaux), 'questions ->', out)
