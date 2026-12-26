"""Fichier des 34 séries de « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale » (Tle comp.),
d'après la composition validée (2026-12-13) et la phase 0 du lot des 12 modèles neufs.

Usage : python3 docs/wip/questions/series-tcomp-binomiale-fichier.py <worktree>
  - composition : series-tcomp-binomiale-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/tcomp-series-binomiale/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_COMP-binomiale.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-binomiale-composition')
S, CARTES = COMPO.S, COMPO.CARTES

W = sys.argv[1]
COURT = 'Term Comp'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'produit cartésien': '93d0747b-f8df-4478-b98f-d8c51a1b4cfa',  # Ensembles > Cardinal et produit cartésien
    'schéma de Bernoulli': '77b8ebc6-eb7a-4311-ab17-a07dff35fcb4',
    'loi uniforme discrète': '055fbf18-0547-4c59-8b44-c38611750f64',  # Probabilités > Autres lois
    'Probabilités': '99d61abc-f362-43c1-b745-d3e3da9003dd',
    'Combinaisons': 'b0d50484-f7a8-4afd-83e0-c4349028cf7a',  # Dénombrement
    'Loi binomiale': '7f0932c3-16c8-4311-9864-f98d073bef9c',
    'espérance et variance': 'aa1217ed-f9a7-4794-8329-f32797215ba8',  # sous Loi binomiale
    'intervalle de fluctuation': 'ebfc9230-6a59-4a79-8693-a7ce2dde2a96',
    'Probabilités conditionnelles': '87b911ae-e40a-4459-b9cc-a6fd1115c8b2',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-13) : id8 -> (id, titre, nombre de variations)
EX = {
    '02f4f4db': ('02f4f4db-3bb3-4ef2-8cee-8d8396f73db2', "Démontrer l'espérance d'une loi de Bernoulli", 5),
    '04e65a91': ('04e65a91-c47e-4aa9-a92f-aa652e03adbb', 'Coefficients binomiaux au triangle de Pascal (n ⩽ 10)', 3),
    '07ebdcbe': ('07ebdcbe-dc7c-45cf-ad81-df70231719a2', 'Coefficients binomiaux : chemins à k succès', 1),
    '0bcf9fae': ('0bcf9fae-bd15-43c8-94c8-92c1cb1ffa93', 'Retrouver P(A) par la formule des probabilités totales', 5),
    '1043c29e': ('1043c29e-4d7c-4128-a5d8-f35ec390900e', 'Loi de Bernoulli : variance', 1),
    '1220760b': ('1220760b-e49c-41d5-a0d6-87ab59addbe0', 'Loi binomiale : du vocabulaire à P(X ⩽ k)', 5),
    '1317fe6f': ('1317fe6f-4f23-4658-96f8-599f05d3c222', "Méthode : d'un énoncé à l'arbre, quel premier niveau ?", 3),
    '1544f4b2': ('1544f4b2-2756-4a41-ad29-66c602cc5db4', "Cours : formule de l'espérance", 2),
    '1cfc575d': ('1cfc575d-e122-406d-9b4e-60556d3260a5', "Probabilité d'un chemin dans un arbre pondéré", 4),
    '201e64fd': ('201e64fd-6964-44a3-b250-51d2ae164e90', 'Problème à données mélangées : retrouver P_A(B), puis P(B), puis inverser', 3),
    '209861fb': ('209861fb-4b54-4b30-8a54-c264d024d258', 'Méthode : calculer une probabilité « inverse » (étapes)', 2),
    '21822e75': ('21822e75-6946-4fd5-a2df-4b2227f511d6', "Cours : éléments et cardinal d'un produit cartésien", 2),
    '23b6bb77': ('23b6bb77-a9b6-4276-afe3-199aee6b2548', 'Méthode : quelle probabilité est demandée ?', 4),
    '253004ec': ('253004ec-e083-4bfb-b5bd-f10a170db144', "Cours : probabilité d'un chemin dans un arbre pondéré", 3),
    '289a085b': ('289a085b-f715-4efe-8765-13ee57d30ce8', 'Probabilité conditionnelle et intersection : P(A ∩ B) = P(A) × P_A(B)', 6),
    '2c116f4d': ('2c116f4d-d7ef-4d8c-8114-9f113a983c4c', "Contrôle qualité : d'où vient la pièce défectueuse ?", 3),
    '30b597c3': ('30b597c3-a350-4027-8c6f-b6678ab0868f', 'Loi binomiale ou non : identifier la loi', 2),
    '38001c3f': ('38001c3f-f4e9-46ec-beb7-0d2a373f54d4', 'Loi binomiale : variance et écart type', 2),
    '3cb90b97': ('3cb90b97-2ec4-4050-973e-4b194aa65fb3', 'Loi uniforme sur {1, …, n} : probabilités', 2),
    '4016b05c': ('4016b05c-f6cf-4fe1-a1e8-19067a57a931', 'Tableau croisé : probabilités conditionnelles sachant A', 3),
    '406224a9': ('406224a9-22e5-4f95-b70d-65be50c5885f', 'Méthode : un pourcentage, quelle probabilité ?', 5),
    '42bb2d66': ('42bb2d66-4559-4a1b-8124-de6977fbb0b1', 'Arbre de trois épreuves de Bernoulli', 2),
    '42ff780b': ('42ff780b-5f9d-449f-883e-0a61a1f5e658', 'Construire le triangle de Pascal en Python', 3),
    '4943ca05': ('4943ca05-f96a-43cf-ab60-a89f56e88ea7', 'Loi binomiale : P(X = k) avec une table', 1),
    '4ccf75c2': ('4ccf75c2-eae2-4d85-8045-50bdf26add73', "Espérance d'une loi de Bernoulli", 4),
    '4d0ee639': ('4d0ee639-65e2-4253-b958-1807e1f05889', "L'arbre d'un schéma de Bernoulli", 5),
    '4dcbae71': ('4dcbae71-f935-4792-93fe-0357b18e3511', 'Coefficients binomiaux particuliers', 1),
    '4ff9d049': ('4ff9d049-afd9-4fd2-be40-f8e242923af4', 'Loi binomiale : identifier les paramètres n et p', 4),
    '5035383b': ('5035383b-bd7c-4bea-9600-eda334444f18', 'Programmer le problème de la surréservation en Python', 3),
    '526ea067': ('526ea067-42c0-4eae-82a6-678a503374ca', 'Cours : définition de la probabilité conditionnelle', 3),
    '52798214': ('52798214-2f70-4d2d-8fbf-fd3462cd591b', 'Méthode : calculer une espérance (étapes)', 2),
    '57847ca4': ('57847ca4-227f-4296-ac4f-8acf8af7b1d4', 'Méthode : quels chemins additionner ?', 3),
    '582bece8': ('582bece8-95e8-49d4-858c-dff1ce21d7b6', "Démontrer l'écart type d'une loi de Bernoulli", 5),
    '5ba712bc': ('5ba712bc-fda7-4d3c-80ee-b2aa8de6cc4f', 'Formule des probabilités totales', 4),
    '69a05f98': ('69a05f98-9dd9-4ce5-b23e-5376e85fbbaf', "Probabilité « inverse » à partir d'un arbre", 4),
    '6c80b4ec': ('6c80b4ec-541d-47dc-a652-13b51f9b8b9b', 'Loi binomiale : seuil et intervalle avec une table', 2),
    '6dd2f133': ('6dd2f133-e203-4cf6-a422-6a0e716203f3', "Construire un arbre pondéré à partir d'un énoncé", 2),
    '6fbc355c': ('6fbc355c-aca7-4e2e-8a55-78b3a5722e17', "Espérance à partir d'un énoncé", 3),
    '71a12f45': ('71a12f45-f20a-483d-ae57-539128f5e4d9', 'Couples, triplets, n-uplets', 6),
    '73bbca44': ('73bbca44-243c-42d8-bc56-a8b1a530ff21', 'Cours : « et », « parmi », « sachant »', 4),
    '74f338e2': ('74f338e2-5680-4b9c-a46e-8b0ec19ea08a', "Cours : vrai ou faux sur l'espérance", 4),
    '77498f1b': ('77498f1b-3625-4701-aa9c-f6132eb3b4ba', 'Loi de Bernoulli : identifier la loi', 1),
    '77d6fedc': ('77d6fedc-1643-4451-a685-2451dc1616cb', 'Parmi les… : modéliser un tableau croisé ou un sondage', 3),
    '7a58b19e': ('7a58b19e-e3bf-4803-884c-0e0918b8cb6a', 'Loi binomiale : P(a ⩽ X ⩽ b) avec une table', 1),
    '7e357962': ('7e357962-aa93-43cd-a3d5-3c0020f0020b', "Probabilité d'une issue (x₁, …, xₙ)", 2),
    '832ca79c': ('832ca79c-006d-41bf-b2e0-e435abf1b0f6', "Cours : ce que porte une branche d'un arbre pondéré", 3),
    '8354a0e7': ('8354a0e7-f707-48e0-ac3d-f43cc5b2e2fa', 'Espérance à partir de la loi', 3),
    '8513366b': ('8513366b-a697-4d90-a072-e5f5ce496e9e', 'Méthode : que calculer avec P(A) et P_A(B) ?', 3),
    '85f4e5b0': ('85f4e5b0-8be9-4e1a-a10e-4f8dd49e27c0', 'Cours : vrai ou faux sur la probabilité conditionnelle', 4),
    '88d644e6': ('88d644e6-24b5-4971-bcc3-f4ce17251412', 'Problème de la surréservation en Python', 3),
    '94b22887': ('94b22887-26db-491d-aa5e-ca3f828eafb7', 'Faux positifs : P_M(T) ou P_T(M)', 2),
    '96be181c': ('96be181c-6cd4-43e9-9291-1cd526955408', 'Python : ligne du triangle de Pascal', 1),
    '970dab52': ('970dab52-4ded-45f7-988f-0ddf6e68c554', 'Symétrie des coefficients binomiaux', 1),
    '9b11c40f': ('9b11c40f-2f6f-4247-afc9-313d489d720a', 'Cours : reconnaître la relation de Pascal', 2),
    '9d7c4d98': ('9d7c4d98-c7fe-4c2e-8993-d162294e1dde', "Compléter une branche d'un arbre pondéré", 3),
    '9fa1b0e9': ('9fa1b0e9-82b4-487d-a97b-cc7c16d29a76', 'La loi binomiale B(n ; p) : ce que compte X', 4),
    'a29488bc': ('a29488bc-0a0b-4ac8-a799-3d87f9b43d55', 'Planche de Galton en Python', 3),
    'a3aa8f4a': ('a3aa8f4a-f957-4f15-b78a-355f4976832d', 'Loi binomiale : P(X = k), P(X ⩾ 1) à la calculatrice', 4),
    'a3f92832': ('a3f92832-2daf-4f00-94b5-68b57275e93a', 'Interpréter une espérance', 3),
    'a95a9c0d': ('a95a9c0d-0d5d-4a5a-ab50-294e12bb7f47', 'Loi binomiale : P(X = k), P(X = 0), P(X ⩾ 1) à la main (n ⩽ 5)', 4),
    'a9c71276': ('a9c71276-30e3-406f-8082-248cce389824', 'Test de dépistage', 2),
    'ad1e88e2': ('ad1e88e2-3ccb-4f7b-9845-46a7009e0f14', 'Cours : formule du produit', 4),
    'b535b8fd': ('b535b8fd-1ae5-414d-b20d-964936a307f2', 'Succession de plusieurs épreuves indépendantes', 3),
    'b71b4874': ('b71b4874-4a12-4655-b306-e56b502414e1', 'Loi uniforme sur {1, …, n} : espérance', 2),
    'b90cefd3': ('b90cefd3-8921-4f56-b763-a6235f367c29', 'Cours : inverser le conditionnement', 3),
    'bacd052e': ('bacd052e-9780-4f1d-9f6a-2e97733168a9', "Diagramme en bâtons d'une loi binomiale", 3),
    'bd9b293f': ('bd9b293f-ddc3-465c-8d9d-3451a897b656', "Univers d'une succession d'épreuves", 3),
    'c9413261': ('c9413261-fa4f-4ab0-89b6-71443901ea3c', "Cours : qu'est-ce qu'un schéma de Bernoulli ?", 4),
    'ca014a7e': ('ca014a7e-30c1-4d41-a2bd-416fb698186c', 'Méthode : quand utiliser les probabilités totales ?', 3),
    'cbe5b289': ('cbe5b289-b2f9-495c-9439-fbd5f5642bef', 'Cours : symétrie des coefficients binomiaux', 2),
    'd5780995': ('d5780995-4cd1-49f9-af54-45edca0a27b8', 'Deux épreuves indépendantes : « au moins une fois »', 2),
    'd8c9cb60': ('d8c9cb60-e9c5-4f38-a8d9-b5c2b83de908', "Probabilités d'une répétition (n ⩽ 4)", 3),
    'db8b5dc8': ('db8b5dc8-2d2d-41ed-9af5-a4f5551c6aaa', 'Un couple appartient-il à A × B ?', 2),
    'dbee4649': ('dbee4649-3ab6-49f0-8a5e-5814ce15ba43', 'Loi binomiale : espérance', 2),
    'e56be9b5': ('e56be9b5-5189-48a6-aca9-4f7781ddcc51', 'Expression de la loi binomiale', 2),
    'e82450c7': ('e82450c7-fbb5-47e4-8a97-7762b8e1c3e6', "Calculer en utilisant l'indépendance", 3),
    'ef34cc66': ('ef34cc66-8aac-4e06-8cb0-d6c4acf93997', 'Cours : loi de Bernoulli', 4),
    'ef3c495c': ('ef3c495c-632b-40ec-840d-fbbf7bfc879a', 'Relation et triangle de Pascal', 2),
    'f0c8c1fc': ('f0c8c1fc-d499-4358-aee2-3becbc099f37', 'Loi binomiale : P(X > k) avec une table', 1),
    'f11b9fd9': ('f11b9fd9-defb-41a2-99ec-c9efe185716f', 'Cours : la règle du nœud dans un arbre pondéré', 3),
    'f2ed0ea0': ('f2ed0ea0-e285-49fc-93df-9e388cc36eb0', 'Répéter une épreuve de Bernoulli', 2),
    'f311cebd': ('f311cebd-3a97-450b-979c-4553ae88ea90', "Démontrer l'espérance de la loi uniforme sur {1, …, n}", 5),
    'f3e68e4b': ('f3e68e4b-9855-4e91-bc0d-7363b7650b86', 'Tableau croisé : probabilité de A sachant B', 1),
    'fb3803b5': ('fb3803b5-04f2-4486-9018-d8ff3d80a9dc', "Démontrer l'espérance de la loi binomiale (n ⩽ 3)", 5),
    'fea56448': ('fea56448-9589-40c5-8953-1e70b5ac229d', "Utiliser l'espérance d'une loi dans un problème", 5),
}
# Modèles neufs de chaque série, repérée par (groupe, type), et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    ('Loi de Bernoulli', 'Cours'): [('A1', 1)],
    ('Loi de Bernoulli', 'Applications'): [('A2', 2)],
    ('Loi uniforme', 'Cours'): [('B1', 1), ('B2', 3)],
    ('Coefficients binomiaux', 'Cours'): [('C1', 1)],
    ('Loi binomiale', 'Cours'): [('D1', 1)],
    ('Loi binomiale', 'Méthodes'): [('D2', 2), ('D3', 3)],
    ('Espérance et écart type', 'Problèmes'): [('E1', 3)],
    ('Intervalle de fluctuation', 'Méthodes'): [('F1', 2)],
    ('Intervalle de fluctuation', 'Problèmes'): [('F2', 3)],
    ('Inverser le conditionnement', 'Cours'): [('G1', 1)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte) — phase 0
NEUFS_PAR_BILAN = {COMPO.P1: ['A2', 'B2'], COMPO.P2: ['D2', 'D3', 'E1', 'F1', 'F2'], COMPO.P3: []}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tcomp-series-binomiale/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    nv = len(d['variations'])
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')), nv)
assert len(neufs) == 12, len(neufs)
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
assert len(series) == 34, len(series)

doc = {'modeleDeChapitre': {'titre': 'Prévoir le nombre de succès sur plusieurs essais : la loi binomiale',
                            'id': '3d30a181-6516-4df1-b270-f18f78f6e98a'},
       'grade': 'T_COMP', 'niveauxAcceptes': ['2', '1_SPE', 'T_SPE'], 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-binomiale.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
