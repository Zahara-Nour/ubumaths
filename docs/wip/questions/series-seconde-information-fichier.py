"""Écrit scripts/series/chapitres/2-information-chiffree.json à partir de la composition validée
(docs/wip/questions/series-seconde-information-composition.py, validée par David le 2026-12-13) et des
14 modèles neufs (scripts/questions/2-series-information/, publiés le 2026-12-13).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-13.

Usage : python3 docs/wip/questions/series-seconde-information-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-information-composition.py'
NEUFS = 'scripts/questions/2-series-information'
SORTIE = 'scripts/series/chapitres/2-information-chiffree.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod
EXISTANTS = {
    '11f91d46': ('11f91d46-82c7-4dca-8812-e85b7bd93ae2', "Pourcentage d'un pourcentage"),
    '1c443c35': ('1c443c35-ef93-4dc5-8635-b7ddcea32b77', 'Retrouver la valeur initiale avant une évolution'),
    '1d25a492': ('1d25a492-f7c9-4108-bbf7-5fbd512c0813', 'Interpréter un rapport'),
    '23751c95': ('23751c95-61ce-4e06-b77d-141b91f38307', 'Écrire une proportion sous une autre forme'),
    '2562438e': ('2562438e-4ad7-4c95-b9a4-0b3534ceaed0', "Trouver le pourcentage d'augmentation"),
    '2b2fe947': ('2b2fe947-9b44-432e-bfcb-38868a9da9c6', 'Deux évolutions : plus haut, égal ou plus bas ?'),
    '2dec310f': ('2dec310f-86f4-4fc3-9c74-656ed4ac1299', 'Coefficients multiplicateurs successifs'),
    '2ffa6d80': ('2ffa6d80-d62d-4de5-87f1-fcbb3fea7438', 'Boucle bornée (for)'),
    '313ae1a2': ('313ae1a2-1bfb-4da6-bcdd-8487bc4a84a2', 'Comparer deux quantités par leur rapport'),
    '3326ea25': ('3326ea25-4329-40a9-a3e9-536de7abbb47', 'Comparer deux fractions'),
    '333c2268': ('333c2268-ded8-4f0e-a049-a2bc3049dcd3', 'Écrire une boucle bornée en Python'),
    '36abc642': ('36abc642-aa7a-44a2-8597-4246fc62069c', 'Composer deux évolutions successives'),
    '39b4823d': ('39b4823d-0241-408b-b04e-1fb6620b1951', 'Calculer le tout connaissant une partie'),
    '45c55dcc': ('45c55dcc-182d-468a-8c08-d0aef417b62a', "Lire un taux d'évolution sur un graphique"),
    '52516a54': ('52516a54-40e9-48e9-ac86-8a91d388dd46', 'Interpréter une différence'),
    '5b3bef9f': ('5b3bef9f-f2b0-49e0-8b15-9ef7d19c9c4b', 'Effectifs, proportions et pourcentages'),
    '5c9f9111': ('5c9f9111-64c4-4742-91b1-90c0b6ccf31d', 'Comparer des pourcentages de quantités'),
    '5ffcde13': ('5ffcde13-e2e7-43a6-8cfb-0004e7f2295d', 'Comparer deux quantités par leur différence'),
    '60fbf773': ('60fbf773-c98e-4f82-bd47-62a8e175b0c5', "Calculer un taux d'évolution entre deux valeurs"),
    '723c3b0b': ('723c3b0b-1fce-4c9b-8f50-bed8d03a0849', 'Reconnaître les calculs qui donnent p % de N'),
    '7650255d': ('7650255d-9d11-4747-b1e3-d0c7c874c55d', 'Comparer des proportions écrites sous des formes différentes'),
    '76f5f143': ('76f5f143-14c0-4181-8e8c-525aa4f99292', 'Diminution et coefficient multiplicateur'),
    '7a763528': ('7a763528-d666-4d02-95ed-7fff218b9b7b', 'Coefficient multiplicateur réciproque'),
    '8b59ca4b': ('8b59ca4b-9a09-49df-a10c-4f3772176d46', "Coefficient multiplicateur d'une évolution répétée"),
    '8dbdf966': ('8dbdf966-4bb8-4e7b-aac8-1333172cfb8f', "Reconnaître les calculs d'une évolution en pourcentage"),
    '9660771f': ('9660771f-b3e2-47ad-8f11-9afc4a0f3927', 'Comparer deux nombres par leur différence'),
    'afbfa8c6': ('afbfa8c6-ad87-40ed-83e9-2e29cec24480', 'Pourcentages de pourcentages : effectifs'),
    'bbd511cb': ('bbd511cb-73fe-4b91-9b50-06d001f5b666', "Trouver le taux d'évolution réciproque"),
    'c4372fd8': ('c4372fd8-eb9d-4d62-a01a-7ab7618eed4b', 'Appliquer une évolution en pourcentage'),
    'ccb51039': ('ccb51039-cf8d-4edf-8d8e-9288e8fa11e2', 'Augmentation et coefficient multiplicateur'),
    'd8b9e814': ('d8b9e814-6dd9-4719-bc1f-a14d1bbfcdc2', 'Comparer deux nombres positifs par leur rapport'),
    'd98aa53a': ('d98aa53a-2a3f-4c2f-b702-9abbc5065e6a', 'Trouver le coefficient multiplicateur'),
    'de146ac1': ('de146ac1-f0fb-413c-996e-3132a1f02f7e', "Variation absolue d'une grandeur"),
    'e05bb79b': ('e05bb79b-f304-4bab-a856-ee73b5a20e6a', 'Trouver le pourcentage de diminution'),
    'e12e58cb': ('e12e58cb-1630-4bfe-bb43-5726c325a918', 'Trouver le coefficient multiplicateur'),
    'eb0a9cb2': ('eb0a9cb2-9fef-4a82-b6bc-e46650710da9', 'Reconnaître le calcul de deux évolutions successives'),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'Pourcentages': '3a5aebf2-a60c-4c61-8eff-5e692e19ccea',
    'calculs de pourcentages': 'a013145c-68ee-4c45-aba0-2fa403973841',
    'comparaison et encadrement': '2472a2e3-5807-4054-848d-8030f45ce821',
    'variations en pourcentage': '4eb20dcf-a706-4d5b-a639-45816d694ef2',
    'évolutions successives et réciproque': 'c47307d0-fbf8-4a46-8a13-0dea9356ed95',
    'Évolutions': '704c7760-9f25-4fa0-8e6b-9f2b1795c543',
    'boucle bornée': '62ad4a4b-d704-423e-99fc-54c6f2e701a8',
}

# Modèles neufs : préfixe du fichier → (id, titre)
NEUF = {}
for f in sorted(glob.glob(os.path.join(NEUFS, '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    NEUF[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])

# Modèles neufs de chaque série (phase 0 validée), placés en tête : (préfixe, quantité)
NEUFS_PAR_SERIE = {
    0: [('C1', 1), ('C2', 2)],
    1: [('M1', 3)],
    3: [('C3', 2)],
    5: [('C2', 1), ('M1', 1), ('C3', 1)],
    6: [('C4', 1), ('C5', 2)],
    7: [('M2', 3)],
    10: [('C6', 1), ('C7', 2), ('C8', 1)],
    11: [('M3', 3)],
    14: [('C9', 1), ('C10', 2)],
    15: [('M4', 2)],
    18: [('C5', 1), ('C7', 1), ('C8', 1), ('C10', 1), ('M2', 1), ('M3', 1), ('M4', 1)],
}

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


assert len(S) == 19, len(S)
series = []
for i, s in enumerate(S):
    typ, forme = TYPES[s['t']]
    items = [item(*NEUF[p], q) for p, q in NEUFS_PAR_SERIE.get(i, [])]
    items += [existant(m) for m in s['m']]
    titre = (f"{COURT} · {s['p']} · Bilan" if s['t'] == 'Bilan'
             else f"{COURT} · {s['g']} · {s['t']}")
    serie = {'title': titre, 'series_type': typ, 'notion': s['r'],
             'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
             'form': forme, 'items': items}
    series.append(serie)
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': "Mesurer une hausse ou une baisse : l'information chiffrée",
                         'id': '35bbd2f5-fc0d-48f7-a1df-c6549c407873'},
    'grade': '2',
    'niveauxAcceptes': ['4'],
    'niveauxPreparation': ['4', '3'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
for s in series:
    print(f"  {sum(it['quantity'] for it in s['items']):>3}  {s['title']}")
