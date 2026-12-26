"""Fichier des séries de « Dompter le hasard à grande échelle : la loi des grands nombres » (Tle spé), d'après la
composition validée (2026-12-15) et le lot des 14 modèles neufs.

Usage : python3 docs/wip/questions/series-tspe-grands-nombres-fichier.py <worktree> [<dossier des neufs>] [<sortie>]
  - composition : series-tspe-grands-nombres-composition.py (id courts, quantités, variations, bilans) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (MCP, lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-grands-nombres/ (id écrit par create-questions) ; pour l'essai
    local, une copie aux ids locaux ;
  - sortie : scripts/series/chapitres/T_SPE-grands-nombres.json, ou le chemin donné (essai local).
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-grands-nombres-composition')
S = COMPO.S

W = sys.argv[1]
DOSSIER_NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/tspe-series-grands-nombres'
OUT = sys.argv[3] if len(sys.argv) > 3 else W + '/scripts/series/chapitres/T_SPE-grands-nombres.json'
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {
    "espérance et variance d'une somme": '8e93b86a-5aff-4b3b-bebc-e3a2beb97e5f',
    'espérance et variance': 'aa1217ed-f9a7-4794-8329-f32797215ba8',
    'échantillons': 'b1201df6-de70-431c-9caa-2c2f7d7b3a18',
    'Bienaymé-Tchebychev': '3dfa48d4-de94-494c-8611-17fa789dc731',
    'inégalité de concentration': 'b1884eb8-deea-4bc9-9e46-c262eb647734',
    'loi des grands nombres': '33ccee06-0f34-47f6-91a7-a1c47a88eb3b',
    'épreuves indépendantes successives': '7f3ef718-852b-456a-bd02-ae574e6a69dc',
    'Sommes et concentration': '4b942a44-3384-4c6b-aad5-b4824b0b8df1',
    'Probabilités': '99d61abc-f362-43c1-b745-d3e3da9003dd',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-15) : id8 -> (id, titre, nombre de variations)
EX = {
    '040b57c3': ('040b57c3-e994-4e93-8cc4-daaef9f5467d', "Démontrer l'espérance de la loi binomiale", 4),
    '0943e867': ('0943e867-e639-45f5-939d-df7492d0ecaf', 'Inégalité de Bienaymé-Tchebychev', 6),
    '1043c29e': ('1043c29e-4d7c-4128-a5d8-f35ec390900e', 'Loi de Bernoulli : variance', 1),
    '198aa4d1': ('198aa4d1-51d6-4ffe-ba63-fd77ec1feb15', 'Programmer la comparaison avec Bienaymé-Tchebychev en Python', 3),
    '2575597d': ('2575597d-0a7b-4c3a-bd50-21f8b27aa66b', "Programmer les moyennes d'échantillons et leur écart type en Python", 3),
    '26e12581': ('26e12581-5fab-4ae0-8422-8cdb07cfe360', "Variance d'une somme de variables indépendantes", 3),
    '2af6296f': ('2af6296f-7863-40db-89de-eda542be5e45', 'Variance à partir de la loi', 3),
    '32bf80ae': ('32bf80ae-9321-48cd-aa5a-12eeb6fbb9aa', 'Variance de aX + b : V(aX) = a²V(X)', 4),
    '38001c3f': ('38001c3f-f4e9-46ec-beb7-0d2a373f54d4', 'Loi binomiale : variance et écart type', 2),
    '38c8774e': ('38c8774e-6352-4cc3-974a-ed2f6e19636c', "Estimer une proportion par l'inégalité de Bienaymé-Tchebychev", 4),
    '3e797f0a': ('3e797f0a-bcb2-49a7-850c-e673cbf32811', 'Démontrer la variance de la loi binomiale', 4),
    '49c9884c': ('49c9884c-45bc-436b-8573-4f2895079ff6', "Programmer la probabilité d'un écart à np en Python", 3),
    '4ccf75c2': ('4ccf75c2-eae2-4d85-8045-50bdf26add73', "Espérance d'une loi de Bernoulli", 4),
    '71cb8ab7': ('71cb8ab7-664a-45f6-83b0-6b0739ebb5a1', 'Somme de variables aléatoires indépendantes : variance', 4),
    '7974722d': ('7974722d-6328-4388-a4fd-418cc0e25600', 'Espérance de aX + bY : linéarité', 2),
    '7a8a67fa': ('7a8a67fa-6950-4aa3-8497-b4da042d0c5f', "Linéarité de l'espérance", 3),
    '7f9366af': ('7f9366af-1eee-44c2-9afc-681370c0a9c7', 'Marche aléatoire et loi binomiale', 4),
    '81353e4d': ('81353e4d-b232-417e-a8f6-c10244f8b4a3', "E(XY) = E(X)E(Y) et variance d'une somme", 5),
    '8319bfce': ('8319bfce-9e94-425e-8de4-781cc42c68f1', 'Programmer une marche aléatoire en Python', 3),
    '8354a0e7': ('8354a0e7-f707-48e0-ac3d-f43cc5b2e2fa', 'Espérance à partir de la loi', 3),
    '91db0034': ('91db0034-86d4-49bf-b190-0884db19e9b7', "Inégalité de concentration : taille d'échantillon", 2),
    '957c2012': ('957c2012-54af-4a3f-90e0-47487acb3d73', 'Simuler une marche aléatoire en Python', 3),
    '95f73515': ('95f73515-63c1-45e2-9b99-242335d8ad03', 'Inégalité de concentration : majorant', 3),
    'a24cffa6': ('a24cffa6-79e7-4193-b738-c7a749377ba5', "Écart type des moyennes d'échantillons en Python", 3),
    'a5fd6528': ('a5fd6528-d325-4d65-8416-44861d3b6142', "Écart type d'une loi de Bernoulli", 3),
    'aced2e6c': ('aced2e6c-0f00-49ac-bcde-821d2bc91e9b', 'Échantillon de taille n : variance et écart type de Sₙ et Mₙ', 3),
    'b2261386': ('b2261386-82dc-4751-bfbc-f3b50bf1eb40', "Cours : linéarité de l'espérance", 3),
    'bad86bec': ('bad86bec-f4e9-4b2d-b238-7a7339e3f77f', 'Écart-type : valeur exacte', 3),
    'c413489d': ('c413489d-a61f-44b4-b58b-fd23b31fb460', 'Loi de la somme de deux variables', 3),
    'd01b1293': ('d01b1293-f104-48da-a84b-70bd31ec1d41', 'Comparer avec Bienaymé-Tchebychev en Python', 3),
    'daa7f4e5': ('daa7f4e5-593c-4948-bf0b-feb3f96e797e', "Probabilité de l'écart à pn en Python", 3),
    'dbee4649': ('dbee4649-3ab6-49f0-8a5e-5814ce15ba43', 'Loi binomiale : espérance', 2),
    'dc08795e': ('dc08795e-5d25-4458-b204-c254071dfc8c', 'Loi des grands nombres : interpréter', 3),
    'de8fa591': ('de8fa591-56a6-4766-8799-0cb72b9f0073', 'Échantillon de taille n : espérance de Sₙ', 1),
    'e8e14e8f': ('e8e14e8f-9e4d-4195-ae90-b4203412059a', 'Écrire une variable comme somme', 4),
    'f55ce309': ('f55ce309-ec88-4b89-86d6-3297a75aa269', 'Concentration : sondage, sex ratio, demi-vie', 4),
    'fba01378': ('fba01378-d2d7-4d44-9236-300a5871ef1c', 'Variance et écart type', 2),
}

neufs = {}
for f in sorted(glob.glob(DOSSIER_NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d.get('id'), d['title'], bool(d.get('options', {}).get('courseCard')), len(d['variations']))
assert sorted(neufs, key=lambda k: int(k[1:])) == [f'N{k}' for k in range(1, 15)], neufs
assert all(n[0] for n in neufs.values()), 'modèle neuf sans id : create-questions pas encore passé'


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


def neuf(e):
    """« N1 » (une question, ou la carte) ou (« N8 », 4)."""
    cle, q = (e, 1) if isinstance(e, str) else e
    ident, titre, carte, nv = neufs[cle]
    assert not (carte and q > 1), cle
    return cle, item(ident, titre, q, nv)


series, places = [], set()
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    items = [existant(m) for m in s['m']]
    for e in s['ecrire']:
        cle, it = neuf(e)
        if t == 'Bilan':
            assert not neufs[cle][2], cle
        items.append(it)
        places.add(cle)
    if t == 'Bilan':
        titre = f'{COURT} · {p} · Bilan'
    elif g == 'Pour aller plus loin':
        titre = f'{COURT} · {p} · {g} · {t}'
    else:
        titre = f'{COURT} · {g} · {t}'
    serie = {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r]}
    if g is not None:
        serie['group_name'] = g
    serie.update({'part_name': p, 'form': forme, 'items': items})
    series.append(serie)

for prep in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 28, len(series)

doc = {'modeleDeChapitre': {'titre': 'Dompter le hasard à grande échelle : la loi des grands nombres',
                            'id': 'ca3db65f-d553-4971-af74-0c343696abc3'},
       'grade': 'T_SPE', 'niveauxAcceptes': COMPO.NIVEAUX_ACCEPTES,
       'niveauxPreparation': ['1_SPE'], 'series': series}
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', OUT)
