"""Fichier des 25 séries de « Mesurer l'espace : le produit scalaire » (Tle spé), d'après la composition validée
(2026-12-14) et le lot des 23 modèles neufs (#4047).

Usage : python3 docs/wip/questions/series-tspe-produit-scalaire-fichier.py <worktree>
  - composition : series-tspe-produit-scalaire-composition.py (id courts, quantités, variations, bilans) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (MCP, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-produit-scalaire/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-produit-scalaire.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-produit-scalaire-composition')
S = COMPO.S

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13), sous Géométrie
NOEUDS = {
    "Orthogonalité et distances dans l'espace": '77bce7c1-9774-44f8-a188-e497a50632d7',
    "produit scalaire dans l'espace": '5d0029cf-79b8-4628-978c-789df16aa964',
    'orthogonalité de droites et plans': '693da656-88cf-4b32-8215-6dfa91c4ce3f',
    'vecteur normal et équation cartésienne': 'f3a922c4-4d93-418e-8569-d1783202b058',
    'projeté orthogonal': 'dacfeff0-0e33-466d-bce9-1abf37240b1b',
    'angles': 'f9f20b89-f681-4985-b1f0-882f75ea8132',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-14) : id8 -> (id, titre, nombre de variations)
EX = {
    '119b9148': ('119b9148-e95b-4865-b0d4-52f0cf264de2', "Espace : norme d'un vecteur", 1),
    '1277a5b6': ('1277a5b6-b979-4e3b-b5b6-e10aedfbedfb', 'Espace : calculer un produit scalaire', 2),
    '274804ba': ('274804ba-fc76-47aa-93c9-d271a0cf64f6', 'Démontrer que le projeté orthogonal sur un plan est le point le plus proche', 4),
    '294206b9': ('294206b9-0b78-412f-9528-505d53b372eb', 'Espace : orthogonalité, trouver le paramètre', 2),
    '2af3814b': ('2af3814b-0991-48b3-86bb-5046c91f6e56', 'Espace : développer ‖u + v‖²', 3),
    '2edf8213': ('2edf8213-0225-4ec8-b21f-1872e84661aa', 'Espace : calculer une longueur avec le produit scalaire', 2),
    '31d52b00': ('31d52b00-dfb6-482d-b65f-89534b333522', 'Espace : sphère circonscrite à un tétraèdre', 4),
    '49b2182f': ('49b2182f-67e3-4243-b628-483dc9cea18a', 'Espace : symétrie du produit scalaire', 2),
    '49fc94d2': ('49fc94d2-517a-42de-b793-dcb397d459af', 'Espace : la base est-elle orthonormée ?', 1),
    '4f056eb3': ('4f056eb3-1626-44ad-828c-d0e39d1956da', "Espace : distance d'un point à une droite", 2),
    '52a3ad9b': ('52a3ad9b-a6af-4e19-a4fe-dcb4806df355', "Caractérisation de l'orthogonalité", 2),
    '62e446cb': ('62e446cb-624a-46ef-a627-c62636b7628a', 'Espace : distance entre deux points', 1),
    '74363137': ('74363137-8fef-4a59-bb0a-ce1c0908198f', "Norme d'une somme ou d'une différence", 3),
    '7bf472bc': ('7bf472bc-fcc9-436c-bc49-931990208941', 'Produit scalaire et projection orthogonale', 2),
    '7c8bd127': ('7c8bd127-d67e-47ba-a4ad-1277833ab12f', 'Espace : produit scalaire par polarisation', 1),
    '8767110f': ('8767110f-dedc-4315-bed7-7023c2d219ec', 'Espace : lieux géométriques', 3),
    'aaa16821': ('aaa16821-b175-45c9-9085-84b879d77ae6', 'Espace : aire et volume en repère', 3),
    'b6392aeb': ('b6392aeb-fcd3-44ee-bfb3-f832fb0e04b3', 'Fonction scalaire de Leibniz', 4),
    'ba8ae428': ('ba8ae428-e22b-4b01-b3d7-9d42af96a6c3', "Produit scalaire avec les normes et l'angle", 4),
    'ca36b9c4': ('ca36b9c4-27b9-4376-ac37-7351a100abf5', 'Espace : calculer un angle avec le produit scalaire', 2),
    'd520539a': ('d520539a-4d14-492d-8d85-a303a6c30798', 'Bilinéarité du produit scalaire', 3),
    'd6eebe08': ('d6eebe08-5197-4c59-a86f-5600b2f0cabc', 'Espace : plan tangent à une sphère en un point', 3),
    'dcabc409': ('dcabc409-b67b-4d21-8fe7-7c104d64c8a3', 'Espace : deux droites orthogonales ?', 2),
    'e0f35980': ('e0f35980-6694-43c3-94d5-b467ab3975d8', 'Cours : caractériser le projeté orthogonal', 3),
    'ecb6c280': ('ecb6c280-00f6-4425-a154-f43552a22a36', 'Cours : vecteur normal ou vecteur directeur ?', 3),
    'f2cc01fc': ('f2cc01fc-a317-4052-92d9-2c9f67255a14', 'Orthogonaux ou non ?', 5),
    'f42d3f90': ('f42d3f90-8f8e-4c5b-abe3-fcc1ae15fec0', 'Espace : bilinéarité du produit scalaire', 3),
    'f727b567': ('f727b567-b58f-410b-ace1-e98de111196c', "Vecteurs orthogonaux dans l'espace", 2),
    'f7c15433': ('f7c15433-a944-4440-bb42-4a2f899e5f06', 'Al-Kashi : calculer un angle', 4),
    'f81bbacb': ('f81bbacb-2664-4abb-9721-60c59bda589e', 'Plans perpendiculaires et vecteurs normaux', 2),
    'fe407c88': ('fe407c88-478d-419e-aa02-8b3c8e1a917a', 'Produit scalaire avec les coordonnées', 7),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-produit-scalaire/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = 'N' + str(int(os.path.basename(f).split('-')[0][1:]))
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')), len(d['variations']))
assert sorted(neufs, key=lambda k: int(k[1:])) == [f'N{k}' for k in range(1, 24)], neufs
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
assert len(series) == 25, len(series)

doc = {'modeleDeChapitre': {'titre': "Mesurer l'espace : le produit scalaire",
                            'id': '88ac2990-d8e7-4651-b875-940a5a558737'},
       'grade': 'T_SPE', 'niveauxPreparation': ['1_SPE'], 'series': series}
out = W + '/scripts/series/chapitres/T_SPE-produit-scalaire.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
