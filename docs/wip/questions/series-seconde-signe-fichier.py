"""Écrit scripts/series/chapitres/2-tableaux-de-signes.json à partir de la composition validée
(docs/wip/questions/series-seconde-signe-composition.py, validée par David le 2026-12-15) et des
13 modèles neufs (scripts/questions/2-series-signe/, publiés le 2026-12-16).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-16.
Bilan 1 rangé sous « tableau de signes » (décision de David, 2026-12-15).

Usage : python3 docs/wip/questions/series-seconde-signe-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-signe-composition.py'
NEUFS = 'scripts/questions/2-series-signe'
SORTIE = 'scripts/series/chapitres/2-tableaux-de-signes.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod (tous publiés)
EXISTANTS = {
    '0f673c27': ('0f673c27-9814-445f-9643-97c5fab9ce5b', "Tableau de signes d'une expression du premier degré"),
    '118c4696': ('118c4696-2486-4ab8-9012-e27ab1986e50', 'Résoudre B(x) > 0 avec un tableau de signes (quotient)'),
    '284bc012': ('284bc012-619b-4692-b0b0-6a26097ca326', 'Résoudre B(x) = 0 avec un tableau de signes (quotient)'),
    '4bee24f9': ('4bee24f9-60bc-47f3-aab9-e8904c8772bf', "Déterminer le signe d'un produit"),
    '4d13f5d6': ('4d13f5d6-8350-4c34-96de-a5e31fb9759b', "Déterminer le signe d'un quotient"),
    '6bb5ff09': ('6bb5ff09-34ba-401b-a7d5-8edb76d9dee0', "Signe d'un produit, sans tableau"),
    '71174c9c': ('71174c9c-2ab7-4829-9f0f-d8e81e2eb7a8', 'Résoudre A(x) > 0 avec un tableau de signes'),
    '74a31e06': ('74a31e06-3cb6-4360-823b-299e7cb55e03', "Déterminer le signe d'un produit"),
    '80826238': ('80826238-a393-4840-b6be-b115dbfae8d7', "Signe d'un quotient, sans tableau"),
    '9c7ab1c7': ('9c7ab1c7-d3f3-4c78-96f4-c14e5a657574', "Tableau de signes d'un quotient"),
    '9ed8c72e': ('9ed8c72e-60b7-4960-bbbc-fa766f11fd66', 'Résoudre une équation quotient'),
    'a29a6928': ('a29a6928-3a0a-4bcc-b6cf-c27b49bf6750', "Cours : variations et signe d'une fonction affine"),
    'ace89247': ('ace89247-0194-4049-b365-76c3a644069b', "Déterminer le signe d'un facteur"),
    'bba95c2d': ('bba95c2d-033b-4648-944d-102a3c2c386d', "Reconnaître le tableau de signe d'une fonction affine"),
    'd80a7d42': ('d80a7d42-d377-415e-b5b1-5fc0a0b01b5a', 'Résoudre A(x) = 0 avec un tableau de signes'),
    'eacf071e': ('eacf071e-24d8-4e47-b122-fe7add7a09d0', "Cours : variations et signe d'une fonction affine, vrai ou faux"),
    'f0163416': ('f0163416-0610-49cc-bf2d-83db744dbf43', "Tableau de signes d'un produit"),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'variations et signe': '8e239f0a-1c56-4f29-a3cd-870cb2787f0c',
    'tableau de signes': '38aa84a9-03fc-4cbe-8ea6-d9035e251b4d',
    'équation quotient': '401e157f-9477-41ab-b86d-4e8b3b45eb40',
    'Algèbre': '600d983b-da8d-4d22-8c9a-e5e8eda869fa',
}

# Modèles neufs : préfixe du fichier → (id, titre)
NEUF = {}
for f in sorted(glob.glob(os.path.join(NEUFS, '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    NEUF[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])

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
assert len(NEUF) == 13, len(NEUF)
series = []
for s in S:
    typ, forme = TYPES[s['t']]
    # Modèles neufs en tête (« ecrire » de la composition), puis l'existant
    items = [item(*NEUF[p], q) for p, q, _ in s['ecrire']]
    items += [existant(m) for m in s['m']]
    if s['t'] == 'Bilan':
        titre = f"{COURT} · {s['p']} · Bilan"
    else:
        titre = f"{COURT} · {s['g']} · {s['t']}"
    series.append({'title': titre, 'series_type': typ, 'notion': s['r'],
                   'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
                   'form': forme, 'items': items})
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Résoudre en étudiant le signe : les tableaux de signes',
                         'id': 'c68283e0-744f-4f6a-8db3-6f38ce7b080f'},
    'grade': '2',
    'niveauxPreparation': ['4'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
for s in series:
    print(f"  {sum(it['quantity'] for it in s['items']):>3}  {s['title']}")
print('  total', sum(it['quantity'] for s in series for it in s['items']))
