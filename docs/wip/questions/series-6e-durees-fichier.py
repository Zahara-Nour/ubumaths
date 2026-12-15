"""Fichier des 16 séries (+ 1 de Préparation) de « Organiser son temps : horaires et durées » (6e),
d'après la composition validée (2026-12-15) et la phase 0 du lot des 21 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-durees-fichier.py <worktree>
  - composition : series-6e-durees-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-durees/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-horaires-et-durees.json.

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
COMPO = import_module('series-6e-durees-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {'conversions': '04611ba1-d281-4554-90ab-5b8b158d24cd',
          'calcul de durées': '04cc82a4-eca1-4ac2-bad6-e0555a806566'}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '018c28a6': ('018c28a6-a7a5-4a18-81ab-127ec6ee8083', "Convertir des durées"),
    '0bb7a4ca': ('0bb7a4ca-9c8c-4d37-a7d9-889aa7ed152a', "Soustraire des durées (2)"),
    '0d7faf05': ('0d7faf05-ac00-4492-a723-7217bb24e765', "Convertir des durées"),
    '16d78592': ('16d78592-ccf2-491a-ac33-c83b7a007dce', "Quelle heure est-il ? (avec les secondes)"),
    '2fda6db8': ('2fda6db8-bec6-4f10-bbef-942d2da65bb5', "Problèmes de durées (h, min, s, jours)"),
    '311bf024': ('311bf024-36c9-4256-9c5a-9444d20086e5', "Convertir des durées"),
    '35ba6a94': ('35ba6a94-7bcd-405d-89c2-cd68fd9beaf2', "Place les aiguilles (avec les secondes)"),
    '35ce2472': ('35ce2472-0efc-4119-9b61-0c25985411d8', "Convertir des durées"),
    '38ba3458': ('38ba3458-1561-4667-94e8-66302759fe2c', "Convertir des durées"),
    '4c1139bc': ('4c1139bc-b581-4cc2-ab72-d007b6f08ff8', "Convertir des durées"),
    '4e63215d': ('4e63215d-f5a9-4f11-a22b-678b00050042', "Ajouter des durées avec les secondes"),
    '65c32979': ('65c32979-d51b-4c65-9759-f1e8fa9c676e', "Convertir des durées"),
    '66348f97': ('66348f97-93b5-4b4e-8671-363d846641ad', "Ajouter des durées (3)"),
    '663fafd3': ('663fafd3-2a1f-4021-957a-2d94e318481e', "Soustraire des durées"),
    '68134013': ('68134013-62c4-4e4a-bea5-2e87fc4ba199', "Problèmes de durées"),
    '7a1bce0f': ('7a1bce0f-7db4-4e93-a1ea-2bed457995d3', "Ajouter des durées (2)"),
    '9e655e1a': ('9e655e1a-c193-48d5-9190-64ae918e1a03', "Quelle heure est-il ? (cadran nu)"),
    'b409c04c': ('b409c04c-81ff-477e-a7fd-f1dc1548e39b', "Convertir des durées"),
    'c98a5fc6': ('c98a5fc6-7336-481e-9b56-c60016fd17d0', "Calculer un horaire de début ou de fin"),
    'd48bdef9': ('d48bdef9-2854-42be-ac5e-68e864c352b3', "Convertir des durées avec les secondes"),
    'de806bd6': ('de806bd6-d768-497c-81ad-c620a8d60aca', "Ajouter des durées"),
    'ebdc9d34': ('ebdc9d34-2444-4fe2-847e-7552611e4cfe', "Convertir des durées"),
    'ed61b1c5': ('ed61b1c5-4a2a-4c59-bab6-52ee2545fd53', "Convertir des durées"),
    'ee82f057': ('ee82f057-9b6a-46e6-9892-ca2f9578dd9d', "Résoudre un problème d'horaires et de durées"),
    'ee8d7130': ('ee8d7130-adf7-4fc1-abe4-1e80fac4ee3a', "Écrire une durée en heures décimales"),
    'f3f00294': ('f3f00294-bee8-4d32-9a8b-f0218828dc76', "Combien de temps a-t-il duré ? (heures et minutes)"),
    'fa2e1ec0': ('fa2e1ec0-73ad-4fda-bc99-a761ce0db0f3', "Unités de durée et fractions d'heure"),
    'fc244fa1': ('fc244fa1-6ad2-4169-b50c-b872670be4f7', "Convertir des durées : jours, semaines, mois"),
    'ffca5b4a': ('ffca5b4a-cb8d-43c2-979e-fb7956046032', "Années, siècles et millénaires"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-durees/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 21, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Organiser son temps : horaires et durées',
                            'id': '4d84b36f-8e75-42d5-91ed-219b241e626b'},
       'grade': '6', 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-horaires-et-durees.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
