"""Fichier des 15 séries (+ 1 de Préparation) de « Calculer une longueur dans un triangle rectangle : le théorème de
Pythagore » (4e), d'après la composition validée (2026-12-20) et le lot des 13 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-pythagore-fichier.py <worktree> [<dossier du lot>]
  - composition : series-4e-pythagore-composition.py (id courts, quantités, neufs par clé C1…A1) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-20), ci-dessous ;
  - modèles neufs : scripts/questions/4e-series-pythagore/ (id écrit par create-questions), ou le dossier
    donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-pythagore.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-pythagore-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4e-series-pythagore'
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-20) : le rangement de chaque groupe, et des bilans.
NOEUDS = {'définition': 'bb08fec7-b330-4ce2-9292-92fc48df2f43',
          'calcul de longueurs': '8e87ba03-9ea5-4fba-b274-bb4a23d2db8d',
          'réciproque': '4d461e9a-831c-4079-b4cd-33d705bded3f',
          'instructions conditionnelles': '195147df-81b9-4bc6-8470-6ebc4ad72174',
          'Théorème de Pythagore': '67a8665d-7ee5-43df-8ed0-9230d57035df'}
# Modèles existants retenus (prod, publiés, 2026-12-20) : id8 → (id, titre)
EX = {
    '03f891f6': ('03f891f6-7af1-45b4-bb61-d83b48f65600', 'Réciproque et contraposée'),
    '1cc0d48a': ('1cc0d48a-c1f1-4f73-963c-bce809516519', "Cours : l'aire du carré et du rectangle"),
    '207d451a': ('207d451a-7aba-4824-8bf0-8c70a33a8ad0', 'Encadrer une racine carrée'),
    '22d947f4': ('22d947f4-1093-44d1-8d58-96a976520fb7', 'Calculer une longueur avec Pythagore'),
    '37a02ba4': ('37a02ba4-f68b-4177-86aa-1c69d435a882', 'Cours : encadrer, arrondir et intercaler un nombre décimal'),
    '4df558f0': ('4df558f0-37b9-4093-a3e4-fdc45a05e847', 'Carré et racine carrée'),
    '58f04074': ('58f04074-dcf6-448f-b862-dc1486988794', 'Calculer une longueur dans un solide avec Pythagore'),
    '5e85f283': ('5e85f283-4f72-4ad0-8758-f980e1c75289', 'Réciproque et contraposée de Pythagore'),
    '81ab97a2': ('81ab97a2-6bfc-496b-a089-15164dc22da1', 'Programme avec « si … sinon »'),
    '8b6f9e98': ('8b6f9e98-fb32-4dcb-857b-241890890f95', 'Instruction conditionnelle'),
    '99f5a54a': ('99f5a54a-6ff7-4d8a-abc3-5a942147e0f0', 'Trouver une racine carrée'),
    '9f33998e': ('9f33998e-af2a-4109-b664-10e5c9469d44', "Trouver le côté d'un carré connaissant son aire."),
    'be35cd63': ('be35cd63-cbd3-4a8e-9171-77c5b2b8f3c6', 'Connaître les carrés'),
    'ce6c3465': ('ce6c3465-9f48-4a95-a0eb-457e54e9095b', "Carré d'une racine"),
    'e75cb1a3': ('e75cb1a3-56f6-4498-b6bf-06e852b3252d', 'Arrondir un nombre décimal'),
    'ee4e4979': ('ee4e4979-12cf-46c6-b631-ac148b1df005', "Existence d'une racine carrée"),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 13, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        if q > len(variations):
            print(f'  ⚠ {titre} : {q} questions sur {len(variations)} variation(s) retenue(s)')
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q or 1, v[0] if v else None)


def cle_de(texte):
    # « C1. Carte … » (série du groupe) ou « C2 » (bilan)
    return texte.split('.')[0].strip()


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · Bilan' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    for texte, q in s['ecrire']:
        ident, nom, carte = neufs[cle_de(texte)]
        assert not (carte and type_ == 'review'), (texte, titre)
        assert carte == (q == 0), (texte, q)
        items.append(item(ident, nom, 1 if carte else q))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun titre en double
places = {cle_de(texte) for s in S for texte, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres))

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Calculer une longueur dans un triangle rectangle : le théorème de Pythagore',
                            'id': 'a0cd90ae-b8a5-4e48-a7d7-28f68abcf815'},
       'grade': '4', 'niveauxPreparation': ['5', '6'],
       'series': series}
out = W + '/scripts/series/chapitres/4-pythagore.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
