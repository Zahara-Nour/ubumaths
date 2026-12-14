"""Fichier des 24 séries de « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale » (Tle spé), d'après
la composition validée (2026-12-14) et le lot des 9 modèles neufs.

Usage : python3 docs/wip/questions/series-tspe-binomiale-fichier.py <worktree>
  - composition : series-tspe-binomiale-composition.py (id courts, quantités, variations, bilans) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (MCP, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-binomiale/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-binomiale.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-binomiale-composition')
S = COMPO.S

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14), sous Probabilités
NOEUDS = {
    'épreuves indépendantes successives': '7f3ef718-852b-456a-bd02-ae574e6a69dc',
    'Probabilités conditionnelles': '87b911ae-e40a-4459-b9cc-a6fd1115c8b2',
    'schéma de Bernoulli': '77b8ebc6-eb7a-4311-ab17-a07dff35fcb4',
    'expression de la loi': '45aaf8a1-2b9d-4d36-9024-632b682b2cdd',
    'Loi binomiale': '7f0932c3-16c8-4311-9864-f98d073bef9c',
    'Autres lois': '5c6cb025-fb7c-458b-ab90-06ae6f329e11',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-14) : id8 -> (id, titre, nombre de variations)
EX = {
    '07ebdcbe': ('07ebdcbe-dc7c-45cf-ad81-df70231719a2', 'Coefficients binomiaux : chemins à k succès', 1),
    '1220760b': ('1220760b-e49c-41d5-a0d6-87ab59addbe0', 'Loi binomiale : du vocabulaire à P(X ⩽ k)', 5),
    '12b902e5': ('12b902e5-f04e-458f-a2ff-c1ba327e3fab', 'Méthode : avec trois probabilités, que peut-on retrouver ?', 3),
    '1317fe6f': ('1317fe6f-4f23-4658-96f8-599f05d3c222', "Méthode : d'un énoncé à l'arbre, quel premier niveau ?", 3),
    '13e2d419': ('13e2d419-770b-4e97-a2f8-972d467cf2fc', 'Loi géométrique : P(X = k), P(X ⩽ k), P(X > k)', 3),
    '21822e75': ('21822e75-6946-4fd5-a2df-4b2227f511d6', "Cours : éléments et cardinal d'un produit cartésien", 2),
    '253004ec': ('253004ec-e083-4bfb-b5bd-f10a170db144', "Cours : probabilité d'un chemin dans un arbre pondéré", 3),
    '2c116f4d': ('2c116f4d-d7ef-4d8c-8114-9f113a983c4c', "Contrôle qualité : d'où vient la pièce défectueuse ?", 3),
    '303aeac2': ('303aeac2-268d-4654-9b9a-702068a38562', 'Modéliser par des épreuves indépendantes', 2),
    '30b597c3': ('30b597c3-a350-4027-8c6f-b6678ab0868f', 'Loi binomiale ou non : identifier la loi', 2),
    '36248788': ('36248788-9da3-4e7a-a769-5fd56dadeb7d', 'Programmer la planche de Galton en Python', 3),
    '3bd19f82': ('3bd19f82-85f7-4828-8cac-2a2281642f86', 'De la phrase à la notation', 5),
    '42bb2d66': ('42bb2d66-4559-4a1b-8124-de6977fbb0b1', 'Arbre de trois épreuves de Bernoulli', 2),
    '4943ca05': ('4943ca05-f96a-43cf-ab60-a89f56e88ea7', 'Loi binomiale : P(X = k) avec une table', 1),
    '4d0ee639': ('4d0ee639-65e2-4253-b958-1807e1f05889', "L'arbre d'un schéma de Bernoulli", 5),
    '4ee9a359': ('4ee9a359-c6b1-43af-9082-24cc6cdc8c53', 'Seuil par la loi binomiale', 5),
    '4ff9d049': ('4ff9d049-afd9-4fd2-be40-f8e242923af4', 'Loi binomiale : identifier les paramètres n et p', 4),
    '5035383b': ('5035383b-bd7c-4bea-9600-eda334444f18', 'Programmer le problème de la surréservation en Python', 3),
    '50fec39e': ('50fec39e-6250-4f7c-a9a6-e5fc691bd687', "Méthode : justifier qu'une variable suit une loi binomiale (étapes)", 2),
    '570f91d5': ('570f91d5-75e6-4af8-b22b-67fae6c4bde1', "Probabilité d'un événement du type X ≥ a, X < a ou a ≤ X ≤ b", 4),
    '57847ca4': ('57847ca4-227f-4296-ac4f-8acf8af7b1d4', 'Méthode : quels chemins additionner ?', 3),
    '5925e666': ('5925e666-75c5-45a7-91d8-dd92f9853ead', 'Deux ou trois tirages sans remise', 3),
    '5ba712bc': ('5ba712bc-fda7-4d3c-80ee-b2aa8de6cc4f', 'Formule des probabilités totales', 4),
    '5dc47734': ('5dc47734-b14b-4ee8-806d-c5d30d9d3cdc', "Cours : partition de l'univers", 3),
    '69a05f98': ('69a05f98-9dd9-4ce5-b23e-5376e85fbbaf', "Probabilité « inverse » à partir d'un arbre", 4),
    '6c80b4ec': ('6c80b4ec-541d-47dc-a652-13b51f9b8b9b', 'Loi binomiale : seuil et intervalle avec une table', 2),
    '6dd2f133': ('6dd2f133-e203-4cf6-a422-6a0e716203f3', "Construire un arbre pondéré à partir d'un énoncé", 2),
    '76b4061b': ('76b4061b-1b1a-4513-9aeb-c991ca3d5334', 'Loi géométrique : nombre moyen de tentatives', 1),
    '76c4ffa9': ('76c4ffa9-ccf4-4fde-b695-90be73babce9', "Cours : qu'est-ce qu'une variable aléatoire ?", 4),
    '77498f1b': ('77498f1b-3625-4701-aa9c-f6132eb3b4ba', 'Loi de Bernoulli : identifier la loi', 1),
    '7a58b19e': ('7a58b19e-e3bf-4803-884c-0e0918b8cb6a', 'Loi binomiale : P(a ⩽ X ⩽ b) avec une table', 1),
    '7d3632bb': ('7d3632bb-f590-446f-8a4e-26e1e5fdcdbf', 'Loi géométrique : absence de mémoire', 1),
    '7e357962': ('7e357962-aa93-43cd-a3d5-3c0020f0020b', "Probabilité d'une issue (x₁, …, xₙ)", 2),
    '832ca79c': ('832ca79c-006d-41bf-b2e0-e435abf1b0f6', "Cours : ce que porte une branche d'un arbre pondéré", 3),
    '8513366b': ('8513366b-a697-4d90-a072-e5f5ce496e9e', 'Méthode : que calculer avec P(A) et P_A(B) ?', 3),
    '883c9922': ('883c9922-023c-47ee-acef-e112a13ae955', "Compléter l'arbre de trois épreuves", 2),
    '88d644e6': ('88d644e6-24b5-4971-bcc3-f4ce17251412', 'Problème de la surréservation en Python', 3),
    '8d03f8c1': ('8d03f8c1-0a03-400e-9e1b-fa8ba0879579', 'Loi de Poisson, limite de lois binomiales', 4),
    '9c04693a': ('9c04693a-33f3-4c4c-bf1a-ff801b8b15c4', 'De la notation à la phrase', 4),
    '9c6e9e04': ('9c6e9e04-dcf7-45d8-bd8b-c592917b76aa', 'Méthode : un intervalle pour X avec la table des probabilités cumulées (étapes)', 2),
    '9d7c4d98': ('9d7c4d98-c7fe-4c2e-8993-d162294e1dde', "Compléter une branche d'un arbre pondéré", 3),
    '9fa1b0e9': ('9fa1b0e9-82b4-487d-a97b-cc7c16d29a76', 'La loi binomiale B(n ; p) : ce que compte X', 4),
    'a29488bc': ('a29488bc-0a0b-4ac8-a799-3d87f9b43d55', 'Planche de Galton en Python', 3),
    'a362079f': ('a362079f-ec81-44c8-84f9-a994048b2f0e', 'Événements {X = a} et {X ⩽ a}', 3),
    'a3aa8f4a': ('a3aa8f4a-f957-4f15-b78a-355f4976832d', 'Loi binomiale : P(X = k), P(X ⩾ 1) à la calculatrice', 4),
    'a4b9281f': ('a4b9281f-3e12-4ae3-a4b7-3ac02043f491', "Démontrer l'expression de la probabilité de k succès dans un schéma de Bernoulli", 4),
    'a95a9c0d': ('a95a9c0d-0d5d-4a5a-ab50-294e12bb7f47', 'Loi binomiale : P(X = k), P(X = 0), P(X ⩾ 1) à la main (n ⩽ 5)', 4),
    'a9c71276': ('a9c71276-30e3-406f-8082-248cce389824', 'Test de dépistage', 2),
    'ac0b2c8f': ('ac0b2c8f-79a1-48a3-9915-997edbdfdc5f', "Problème : surréservation, stock, test d'une pièce avec une table", 3),
    'acc54a70': ('acc54a70-55b3-412b-95d1-76a815419a6c', 'Cours : calculer P(X ⩽ a) et P(X > a)', 3),
    'b107cbf1': ('b107cbf1-7978-4289-b662-aca886ac7752', 'Simuler un échantillon en Python', 3),
    'b535b8fd': ('b535b8fd-1ae5-414d-b20d-964936a307f2', 'Succession de plusieurs épreuves indépendantes', 3),
    'bacd052e': ('bacd052e-9780-4f1d-9f6a-2e97733168a9', "Diagramme en bâtons d'une loi binomiale", 3),
    'bd9b293f': ('bd9b293f-ddc3-465c-8d9d-3451a897b656', "Univers d'une succession d'épreuves", 3),
    'c1e35c06': ('c1e35c06-bcf1-4764-9f3e-bb201d3fcdd7', "Programmer la simulation d'un échantillon en Python", 3),
    'c9413261': ('c9413261-fa4f-4ab0-89b6-71443901ea3c', "Cours : qu'est-ce qu'un schéma de Bernoulli ?", 4),
    'ca014a7e': ('ca014a7e-30c1-4d41-a2bd-416fb698186c', 'Méthode : quand utiliser les probabilités totales ?', 3),
    'd5780995': ('d5780995-4cd1-49f9-af54-45edca0a27b8', 'Deux épreuves indépendantes : «\xa0au moins une fois\xa0»', 2),
    'd683e906': ('d683e906-b1ca-44f0-bed5-8df2a9740b11', "Probabilités de la loi de X à partir d'un arbre pondéré", 4),
    'd8c9cb60': ('d8c9cb60-e9c5-4f38-a8d9-b5c2b83de908', "Probabilités d'une répétition (n ⩽ 4)", 3),
    'e56be9b5': ('e56be9b5-5189-48a6-aca9-4f7781ddcc51', 'Expression de la loi binomiale', 2),
    'e82450c7': ('e82450c7-fbb5-47e4-8a97-7762b8e1c3e6', "Calculer en utilisant l'indépendance", 3),
    'ea48f760': ('ea48f760-341d-431b-89aa-49c1798de4d8', 'Calculer avec des probabilités conditionnelles', 3),
    'ea8d7ae6': ('ea8d7ae6-6740-4abf-b488-cc55f8296add', 'Loi géométrique : identifier la loi', 1),
    'eb12ac14': ('eb12ac14-2618-43aa-995f-491d56a57406', "Arbre d'une succession : chemins, indépendance", 2),
    'ecf4d46b': ('ecf4d46b-02d5-4fd1-86db-eac7b017a257', 'Probabilités totales', 3),
    'ef34cc66': ('ef34cc66-8aac-4e06-8cb0-d6c4acf93997', 'Cours : loi de Bernoulli', 4),
    'f0c8c1fc': ('f0c8c1fc-d499-4358-aee2-3becbc099f37', 'Loi binomiale : P(X > k) avec une table', 1),
    'f11b9fd9': ('f11b9fd9-defb-41a2-99ec-c9efe185716f', 'Cours : la règle du nœud dans un arbre pondéré', 3),
    'f2ed0ea0': ('f2ed0ea0-e285-49fc-93df-9e388cc36eb0', 'Répéter une épreuve de Bernoulli', 2),
    'f7aa89d4': ('f7aa89d4-5796-4782-a1df-853104293678', 'Méthode : quel calcul pour cette probabilité binomiale ?', 5),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-binomiale/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = 'N' + str(int(os.path.basename(f).split('-')[0][1:]))
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')), len(d['variations']))
assert sorted(neufs, key=lambda k: int(k[1:])) == [f'N{k}' for k in range(1, 10)], neufs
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
assert len(series) == 24, len(series)

doc = {'modeleDeChapitre': {'titre': 'Prévoir le nombre de succès sur plusieurs essais : la loi binomiale',
                            'id': '9af1f828-c0f4-4127-b89d-5efc607403e6'},
       'grade': 'T_SPE', 'niveauxAcceptes': ['2', '1_SPE', 'T_COMP'],
       'niveauxPreparation': ['1_SPE'], 'series': series}
out = W + '/scripts/series/chapitres/T_SPE-binomiale.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
