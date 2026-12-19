"""Fichier des 30 séries de « Résoudre quand l'inconnue est en exposant : le logarithme » (Tle comp.),
d'après la composition validée (2026-12-13) et la phase 0 du lot des 15 modèles neufs.

Usage : python3 docs/wip/questions/series-tcomp-logarithme-fichier.py <worktree>
  - composition : series-tcomp-logarithme-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/tcomp-series-logarithme/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_COMP-logarithme.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-logarithme-composition')
S, CARTES = COMPO.S, COMPO.CARTES

W = sys.argv[1]
COURT = 'Term Comp'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Fonctions': 'b138aafc-ad8a-4c13-8865-46fa2684e888',
    'Logarithmes': 'f4c26640-7694-416f-b89a-b066e7f4928d',
    "réciproque de l'exponentielle": '0adbade6-ccd6-459e-8902-7c20b5154e63',
    'courbe': '21d40810-8b89-48c9-bbe6-c2b376e1f90c',  # Fonctions > Logarithmes
    'limites usuelles': 'd4b6eedb-c034-44f3-b37e-02f203fbb228',  # Fonctions > Limites de fonctions
    'propriétés algébriques': 'dae7b3f1-f2c2-4c31-85e6-0949d23ecd43',
    'équations et inéquations': 'ee6b005b-726d-4836-9a78-dc271e7259cf',
    'seuil': 'a751dbea-ec1a-4e53-b0fc-14299cf28f91',  # Suites > Modèles d'évolution
    'dérivée': '2d14fb5c-ed63-4d93-a22b-b273e3cace24',
    'fonctions composées': '42dffc12-7fcf-47ff-9ddf-c027ecdcf6cb',  # Fonctions > Dérivation
}
# Modèles existants retenus (prod, tous publiés, 2026-12-13) : id8 -> (id, titre, nombre de variations)
EX = {
    '04f3fc54': ('04f3fc54-133f-436f-8bab-359545065a88', "Problème : utiliser l'allure des courbes de référence", 6),
    '14036c68': ('14036c68-6854-422b-b06d-3890b3745573', 'Résoudre une inéquation avec ln', 5),
    '1a57c0a4': ('1a57c0a4-8992-4c3f-8ca7-f1a7ce9320dc', 'ln et exp, fonctions réciproques : calculer sans calculatrice', 5),
    '2491dd75': ('2491dd75-f888-4b86-aff6-e969c375cb5c', 'Théorème des valeurs intermédiaires : nombre de solutions de f(x) = k', 5),
    '28ede1b8': ('28ede1b8-76ec-4343-aab3-cd4f5f8a37a2', 'Problème : demi-vie, doublement (exp et ln)', 3),
    '2d8d1efd': ('2d8d1efd-3882-4797-b7ed-adf3b3e40b31', 'Démontrer la dérivée de la fonction logarithme népérien', 4),
    '2fdb4844': ('2fdb4844-39c6-40a9-ad4f-04b6eff4a9d1', 'Démontrer ln(1/a) = −ln a', 4),
    '3eb2a96c': ('3eb2a96c-98d4-4b35-b06c-232339ccdbe5', 'Cours : la courbe de la fonction exponentielle', 3),
    '49e4a5eb': ('49e4a5eb-0d99-4958-b12c-7a983acacf56', 'Cours : signe et sens de variation de exp', 2),
    '4ee9a359': ('4ee9a359-c6b1-43af-9082-24cc6cdc8c53', 'Seuil par la loi binomiale', 5),
    '4f95bcc7': ('4f95bcc7-0fad-43af-9808-815a4b33b7f7', "Programmer l'algorithme de Brouncker pour ln 2 en Python", 3),
    '50feeefd': ('50feeefd-27d8-4b73-9e97-e3226091fb0a', 'Dérivée de eᵘ, ln u et u²', 9),
    '6137a555': ('6137a555-a62d-4382-b509-4a6f7cbd346b', "Quotient d'exponentielles", 3),
    '66f033c1': ('66f033c1-32f2-4517-a38c-819fb9b32abe', 'Résoudre une équation avec exp', 2),
    '6a5e58da': ('6a5e58da-8015-4d0d-9a1f-6c8e8d9cae4d', 'Résoudre une inéquation du type eᵘ < eᶜ', 6),
    '6fe11613': ('6fe11613-789b-43c1-a38b-0d72bcb0d44e', 'Résoudre une équation du type eᵘ = eᶜ', 2),
    '7179a3b5': ('7179a3b5-580a-4696-a22e-cd5f89c32c29', 'Résoudre une équation du type eᵘ = eᵛ', 2),
    '723779c8': ('723779c8-23a5-4768-9648-a19cab5558be', "Dérivée d'une fonction avec ln", 4),
    '74b103a8': ('74b103a8-2b7e-4647-b056-65a97e598659', 'Reconnaître la courbe de ln', 1),
    '7c8b341b': ('7c8b341b-34e4-4328-9e21-d4b508796021', 'Propriétés algébriques du logarithme', 5),
    '7f13ca89': ('7f13ca89-ad64-4665-9f6b-e11fad8f8b08', "Intervalle de croissance ou de décroissance d'une fonction avec ln", 5),
    '86c59a05': ('86c59a05-936c-41a5-a05e-d85ab56a2bfb', 'Variations de ln : comparer, signe', 4),
    '8d478fb8': ('8d478fb8-1d37-45a4-bf5f-35de3a33e492', 'Démontrer ln(ab) = ln a + ln b', 4),
    '99326dee': ('99326dee-fede-4759-ae26-788fac2d614f', "Limite d'une fonction avec ln, sans forme indéterminée", 6),
    '9ad36217': ('9ad36217-5f60-45c7-83ce-a1a870adc5da', 'Courbes de ln et exp : symétrie par rapport à y = x', 2),
    '9b1aab7c': ('9b1aab7c-2b47-49be-9605-bbd138e9a9e2', 'Démontrer la dérivée de x ↦ ln(u(x))', 4),
    '9de80159': ('9de80159-979b-4917-81e4-8e956147dafc', 'Dérivée de la fonction logarithme', 2),
    'a1d2cb60': ('a1d2cb60-8303-45b8-acee-8d5710413c50', "Programmer l'algorithme de Briggs pour le logarithme en Python", 3),
    'a6b6db45': ('a6b6db45-3c42-42a3-b697-5a31f3e7f0cc', 'Limite de b + a ln x en 0', 1),
    'ae42147e': ('ae42147e-460b-48ee-8330-f999ddc76275', 'Dériver x ↦ ln(u(x))', 5),
    'b52763c5': ('b52763c5-432d-4d8c-a680-5848e744103e', 'Cours : la fonction réciproque', 6),
    'baf6dc34': ('baf6dc34-8ffb-4e8f-bac7-a59775d18e0d', 'Algorithme de Brouncker pour ln 2 en Python', 3),
    'c24d21e1': ('c24d21e1-1441-4f0a-90fd-12a0288a234a', "Exponentielle d'une somme", 2),
    'd3301f2d': ('d3301f2d-6293-4766-a789-d432cb11b489', 'Résoudre une équation avec ln', 6),
    'd4c6df76': ('d4c6df76-e982-4ab1-8b24-41332f61caed', 'Vrai ou faux : comparer deux exponentielles', 3),
    'e36e6b45': ('e36e6b45-7f05-45f9-bd23-824d90b21db2', "Cours : quotient, puissance et inverse d'exponentielles", 3),
    'e49adb14': ('e49adb14-031a-4457-b5f4-94e87cfd4092', 'Cours : limites de la fonction logarithme népérien', 5),
    'e6b429b4': ('e6b429b4-e6b4-41a1-b25b-57b66c989ce4', "Produit d'exponentielles", 2),
    'f1963ef2': ('f1963ef2-4618-4ae7-9491-9955dacd0258', 'Seuil : plus petit entier n tel que qⁿ dépasse une valeur (logarithme)', 4),
    'f455700a': ('f455700a-468b-4ca0-bf2d-2b7bde135416', 'Algorithme de Briggs pour le logarithme en Python', 3),
    'ffd5c051': ('ffd5c051-3db1-416b-9279-ee740ffb8d34', 'Propriétés algébriques du logarithme', 7),
}
# Modèles neufs de chaque série, repérée par (groupe, type), et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    ('Définition de ln', 'Cours'): [('N1', 1), ('N2', 3)],
    ('Courbe de ln', 'Cours'): [('N3', 1)],
    ('Limites de ln', 'Cours'): [('N4', 1)],
    ('Propriétés de ln', 'Cours'): [('N5', 1)],
    ('Propriétés de ln', 'Méthodes'): [('N6', 3)],
    ('Équations et inéquations avec ln', 'Méthodes'): [('N7', 2), ('N8', 3)],
    ('Équations et inéquations avec ln', 'Problèmes'): [('N9', 3)],
    ('Seuils', 'Méthodes'): [('N10', 2)],
    ('Seuils', 'Problèmes'): [('N11', 3)],
    ('Dérivée de ln', 'Cours'): [('N12', 1)],
    ('Dérivée de ln u', 'Méthodes'): [('N13', 3)],
    ('Étudier une fonction avec ln', 'Méthodes'): [('N14', 2)],
    ('Étudier une fonction avec ln', 'Problèmes'): [('N15', 3)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte) — phase 0
NEUFS_PAR_BILAN = {COMPO.P1: ['N2'], COMPO.P2: ['N6', 'N7', 'N8', 'N9', 'N10', 'N11'], COMPO.P3: ['N13', 'N14', 'N15']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tcomp-series-logarithme/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    nv = len(d['variations'])
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')), nv)
assert len(neufs) == 15, len(neufs)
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


def existant(m, q=None):
    id8, quantite = m[0], m[1]
    variations = m[2] if len(m) > 2 else None
    ident, titre, nv = EX[id8]
    return item(ident, titre, quantite if q is None else q, nv, variations)


series = []
partie_ex = []  # (modèle, type) des séries de la partie en cours (pour son bilan)
places = set()
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    if t == 'Préparation':
        series.append({'title': f'{COURT} · Préparation · {g}', 'section': 'Préparation',
                       'items': [existant(m) for m in s['m']]})
        continue
    type_, forme = TYPES[t]
    if t == 'Bilan':
        # un exemplaire de chaque modèle évaluable de la partie : ni carte, ni algorithme, ni démonstration
        # un modèle présent aussi dans une série Algorithmes ou Démonstrations de la partie en est exclu
        # (bacd052e : variation 2 en Python ; le script refuse ce modèle dans un bilan)
        exclus = {m[0] for m, typ in partie_ex if typ in ('Algorithmes', 'Démonstrations')}
        items, vus = [], set()
        for m, typ in partie_ex:
            if m[0] not in CARTES and m[0] not in exclus and m[0] not in vus:
                vus.add(m[0])
                items.append(existant(m, 1))
        for cle in NEUFS_PAR_BILAN[p]:
            ident, nom, carte, nv = neufs[cle]
            assert not carte, cle
            items.append(item(ident, nom, 1, nv))
        partie_ex = []
    else:
        items = [existant(m) for m in s['m']]
        partie_ex += [(m, t) for m in s['m']]
        for cle, q in NEUFS_PAR_SERIE.get((g, t), []):
            ident, nom, carte, nv = neufs[cle]
            items.append(item(ident, nom, 1 if carte else q, nv) if carte else item(ident, nom, q, nv))
            places.add(cle)
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 30, len(series)

doc = {'modeleDeChapitre': {'titre': "Résoudre quand l'inconnue est en exposant : le logarithme",
                            'id': '4d366932-a465-4c44-b969-b1fa00e60012'},
       'grade': 'T_COMP', 'niveauxAcceptes': ['T_SPE'], 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-logarithme.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
