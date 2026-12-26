"""Fichier des 16 séries (+ 1 de Préparation) de « Voir dans l'espace : cubes et volumes » (6e),
d'après la composition validée (2026-12-15) et la phase 0 du lot des 19 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-volumes-fichier.py <worktree>
  - composition : series-6e-volumes-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-16), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-volumes/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-cubes-et-volumes.json.

Bilan d'une partie : ses modèles existants (composition), puis chaque modèle neuf évaluable de la partie, une fois
(les cartes de cours n'y vont pas).
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-volumes-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-16)
NOEUDS = {'Solides': 'e567352e-4416-438b-a4a3-bc2d817f8231',
          'Volumes': '773d6f5c-62be-43a9-93bf-30d1b7cdf906',
          'conversions': '84d96a67-04c3-4bcf-b637-d0f0e090d9fa'}
# Modèles existants retenus (prod, publiés, 2026-12-16)
EX = {
    'ce3c4e11': ('ce3c4e11-d2ac-4b56-bf45-58211f085be9', "Compter les cubes d'un assemblage"),
    '763d1183': ('763d1183-65e9-497f-9cd6-84ccadf32802', "Dessiner une vue d'un assemblage de cubes"),
    '37c6852c': ('37c6852c-1408-45d1-95b5-5e2e31530de3', "Retrouver un assemblage de cubes d'après ses vues"),
    '5db370fc': ('5db370fc-6573-4398-aaee-7014947e25b9', "Connaître le centimètre cube"),
    '650dcfc6': ('650dcfc6-19f5-40a5-a9a1-13d3e657d60f', "Volume d'un assemblage de cubes"),
    '0464c3f6': ('0464c3f6-3b73-49fb-8af2-576574fcaa87', "Comparer les volumes de deux assemblages de cubes"),
    'b80d1619': ('b80d1619-1738-4a0e-ba1a-4d13fc9f2507', "Nommer un solide, prisme droit compris"),
    'af2d7e03': ('af2d7e03-048a-4540-aa28-3e0a1baf3812', "Le portrait d'un solide"),
    '281ad02d': ('281ad02d-63ea-440e-a27b-7dcc382536ea', "Les faces d'un cube et d'un pavé : mesures"),
    '08337d34': ('08337d34-d1fe-4c28-984e-ff71d9833b9e', "Combien de petits cubes ?"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-volumes/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 19, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q, v[0] if v else None)


def quantite(ligne):
    """Quantité d'un neuf : « ×N » de la composition, 1 sinon ; une carte n'en a pas."""
    q = re.search(r'×(\d)\s+—', ligne)
    return int(q.group(1)) if q else 1


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    if type_ == 'review':
        for x in S:
            if x['p'] != p or x['t'] == 'Algorithmes':
                continue
            for ligne in x['ecrire']:
                ident, nom, carte = neufs[ligne.split('.')[0]]
                if not carte:
                    items.append(item(ident, nom, 1))
    else:
        for ligne in s['ecrire']:
            cle = ligne.split('.')[0]
            ident, nom, carte = neufs[cle]
            assert carte == ('Carte' in ligne.split('. ', 1)[1][:6]), cle
            items.append(item(ident, nom, 1 if carte else quantite(ligne)))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {l.split('.')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': "Voir dans l'espace : cubes et volumes",
                            'id': 'b613d126-0b5b-45e2-9dd9-9eed42becbf1'},
       'grade': '6', 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-cubes-et-volumes.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
