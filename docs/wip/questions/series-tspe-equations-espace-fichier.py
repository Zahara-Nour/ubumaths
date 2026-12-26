"""Fichier des 22 séries de « De la figure aux calculs : représenter les objets de l'espace par des équations »
(Tle spé, ch. 10), d'après la composition validée (2026-12-14) et le lot des 13 modèles neufs (#4074).

Usage : python3 docs/wip/questions/series-tspe-equations-espace-fichier.py <worktree>
  - composition : series-tspe-equations-espace-composition.py (id courts, quantités, variations, bilans) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (export, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-equations-espace/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-equations-espace.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-equations-espace-composition')
S = COMPO.S

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {
    'Géométrie': '808d6f9c-1b5d-4796-86dd-0bdb185b34f1',
    'Espace': '8f7d9107-69f8-42ab-bfaa-db1f65e8b5dd',
    'représentation paramétrique': '635fd87a-a4b1-401e-9eca-07c5d01575e6',
    'positions relatives et intersections': '2fa8e507-20f2-4cb1-b95e-ec43eaab12a3',
    "Orthogonalité et distances dans l'espace": '77bce7c1-9774-44f8-a188-e497a50632d7',
    'vecteur normal et équation cartésienne': 'f3a922c4-4d93-418e-8569-d1783202b058',
    'orthogonalité de droites et plans': '693da656-88cf-4b32-8215-6dfa91c4ce3f',
    'projeté orthogonal': 'dacfeff0-0e33-466d-bce9-1abf37240b1b',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-14) : id8 -> (id, titre, nombre de variations)
EX = {
    '0027cea7': ('0027cea7-3d39-4958-b524-f09c575b8771', "Espace : coordonnées d'un vecteur dans une base", 2),
    '0808e518': ('0808e518-9aa6-4241-85b0-5132033fe3c8', "Espace : intersection d'une droite et d'un plan", 3),
    '0dacdcc5': ('0dacdcc5-da3b-49ae-bba5-f795d5e1301b', "Démontrer l'équation cartésienne d'un plan dont on connaît un vecteur normal et un point", 4),
    '15f1bdd0': ('15f1bdd0-e293-435b-b83e-072be415a5e1', "Espace : intersection d'une sphère et d'une droite", 3),
    '17ebe187': ('17ebe187-f91c-4335-855b-dc0ebcb7cc9a', 'Résoudre un système de deux équations', 3),
    '23644a9c': ('23644a9c-6900-4c27-9f9c-5e91379309e1', 'Espace : droite orthogonale à un plan ?', 1),
    '2b240d8c': ('2b240d8c-bdc2-4a55-a8db-a028f02ec889', 'Espace : trouver un vecteur directeur ou un vecteur normal', 4),
    '31b49cdf': ('31b49cdf-3d54-44e2-a01d-c4597f335758', "Espace : distance d'un point à un plan", 2),
    '33be404b': ('33be404b-d498-4243-8653-dbb819ea7542', 'Espace : lire une représentation paramétrique de droite', 5),
    '34b03dee': ('34b03dee-865d-405c-a284-abfac4248997', "Espace : intersection d'une sphère et d'un plan", 2),
    '35697e01': ('35697e01-53f5-4a45-9eb5-c7e9882065b2', "Espace : point d'un plan, coordonnée manquante", 2),
    '35c6fad0': ('35c6fad0-c023-4a0e-a927-86d20e736e79', 'Espace : position relative de deux droites en repère', 3),
    '36c21f21': ('36c21f21-fee5-4d2e-a191-364b42039cd1', "Vecteur directeur d'une droite donnée par une équation", 3),
    '3bace561': ('3bace561-460f-466d-b834-a605a59500a7', "Espace : positions relatives d'une droite et d'un plan, de deux plans", 2),
    '4f056eb3': ('4f056eb3-1626-44ad-828c-d0e39d1956da', "Espace : distance d'un point à une droite", 2),
    '536db399': ('536db399-2e04-45fc-9f0b-a37a7678d8e8', 'Espace : plans perpendiculaires ?', 1),
    '53fbdece': ('53fbdece-5b28-419f-99d8-40d2765b42e0', 'Carte : vecteur normal à une droite', 1),
    '646b4cd3': ('646b4cd3-71da-4092-9542-5fee745b3043', "Espace : équation d'une sphère, centre et rayon", 4),
    '68b13d33': ('68b13d33-57b5-4f5f-a3d0-ffbc80d78587', 'Espace : trois vecteurs forment-ils une base ?', 1),
    '6c2e48c3': ('6c2e48c3-7745-4080-8f31-97e4da535ca0', 'Espace : écrire une représentation paramétrique de droite', 3),
    '71d10661': ('71d10661-2f62-47df-9e00-37e2a6789080', 'Lire un vecteur normal sur une équation de droite', 7),
    '833cf1f1': ('833cf1f1-8a3f-4319-806c-1893e30ef2dd', "Espace : interpréter les solutions d'un système", 3),
    '86efd357': ('86efd357-5bf1-440d-b42f-447a31e513c5', 'Espace : reconnaître un plan par son équation', 3),
    '8767110f': ('8767110f-dedc-4315-bed7-7023c2d219ec', 'Espace : lieux géométriques', 3),
    '91c7b083': ('91c7b083-8714-4559-9a6e-8e9fe86b59bd', 'Espace : vecteur normal lu sur une équation de plan', 3),
    '95f04c3e': ('95f04c3e-03e1-4db4-a16e-36b713a2273f', 'Espace : projeté orthogonal sur un plan', 2),
    'aaa16821': ('aaa16821-b175-45c9-9085-84b879d77ae6', 'Espace : aire et volume en repère', 3),
    'b9696ffd': ('b9696ffd-c71c-4560-9872-0d4ee95dd6ad', "Espace : déterminer l'intersection de deux plans", 3),
    'bf13ac32': ('bf13ac32-b462-4f19-bb11-4f281e1c21e0', "Espace : point d'une sphère d'équation donnée", 1),
    'c22cea08': ('c22cea08-0d69-41fc-b205-786dd6f2c062', "Espace : direction d'une droite orthogonale à un plan", 1),
    'd192da3e': ('d192da3e-534d-4c3e-b30e-68c9f166b8a9', "Espace : équation cartésienne d'un plan (calculer d)", 8),
    'd6eebe08': ('d6eebe08-5197-4c59-a86f-5600b2f0cabc', 'Espace : plan tangent à une sphère en un point', 3),
    'd8a958ba': ('d8a958ba-c6f2-4e6b-b4c9-ee7b370cc03e', "Équation d'une droite par un point et un vecteur directeur", 2),
    'dcabc409': ('dcabc409-b67b-4d21-8fe7-7c104d64c8a3', 'Espace : deux droites orthogonales ?', 2),
    'e710f32f': ('e710f32f-993f-4c49-9b18-f06ace3f1af7', 'Équation de droite : un point et un vecteur normal', 3),
    'eae25eba': ('eae25eba-49aa-4be5-a3ae-eef9ec4e0a31', "Espace : projeté orthogonal d'un point sur une droite", 3),
    'ecb6c280': ('ecb6c280-00f6-4425-a154-f43552a22a36', 'Cours : vecteur normal ou vecteur directeur ?', 3),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-equations-espace/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = 'N' + str(int(os.path.basename(f).split('-')[0][1:]))
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')), len(d['variations']))
assert sorted(neufs, key=lambda k: int(k[1:])) == [f'N{k}' for k in range(1, 14)], neufs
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
assert len(series) == 22, len(series)

doc = {'modeleDeChapitre': {'titre': "De la figure aux calculs : représenter les objets de l'espace par des équations",
                            'id': 'fa1c9ed9-0d46-4eea-858d-5b478e9a4296'},
       'grade': 'T_SPE', 'niveauxPreparation': ['1_SPE', '2'], 'series': series}
out = W + '/scripts/series/chapitres/T_SPE-equations-espace.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
