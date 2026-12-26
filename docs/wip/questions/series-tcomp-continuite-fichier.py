"""Fichier des 38 séries de « Résoudre f(x) = k sans formule : continuité et variations » (Tle comp.), d'après
la composition validée (2026-12-13) et la phase 0 du lot des 13 modèles neufs.

Usage : python3 docs/wip/questions/series-tcomp-continuite-fichier.py <worktree>
  - composition : series-tcomp-continuite-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/tcomp-series-continuite/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_COMP-continuite.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-continuite-composition')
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
    'Limites de fonctions': 'e6e7e3e3-bf3c-482c-8e47-275a639b9bfe',
    'limites usuelles': 'd4b6eedb-c034-44f3-b37e-02f203fbb228',
    'continuité en un point': '27cfa383-c6aa-4119-924f-da51d50bb236',
    'valeurs intermédiaires': '5e07bbe6-5657-4873-a2a1-225d3124682b',
    "encadrement d'une solution": '93e24669-703f-4080-a994-7ff79cb0fe42',
    'fonction réciproque': '04e2ad60-cbc1-416e-a6f8-4e0257c67b4c',
    'fonctions composées': '42dffc12-7fcf-47ff-9ddf-c027ecdcf6cb',
    'variations et extremums': '2e77d4d9-646d-495e-b379-b662f7947a4f',
    'propriétés algébriques': '44206987-801c-459c-bae7-648c7b9a2d84',  # Fonction exponentielle
    'équations et inéquations': '9283c10f-aefc-4592-be61-71e1718ee07a',  # Fonction exponentielle
}
# Modèles existants retenus (prod, tous publiés, 2026-12-13)
EX = {
    '039c778c': ('039c778c-58b7-40a0-a88a-76d9ac37e206', 'Cours : limite de la fonction racine carrée'),
    '04ec9518': ('04ec9518-1d43-461c-beb0-aa38d62b6835', 'Limite en un point : dénominateur qui tend vers 0'),
    '04f3fc54': ('04f3fc54-133f-436f-8bab-359545065a88', "Problème : utiliser l'allure des courbes de référence"),
    '05b7d9fe': ('05b7d9fe-8917-4278-8c73-39fff898fc4a', "Méthode : simplifier un quotient d'exponentielles, étapes"),
    '07dc200e': ('07dc200e-4bd7-4c40-9863-92da175828c4', 'Cours : limites de la fonction inverse'),
    '0c7c7952': ('0c7c7952-4752-44cf-9a93-c95f93442ef6', 'Problème : quand la population atteint-elle un seuil ?'),
    '0e517a6b': ('0e517a6b-ccb4-4bc0-8008-3b6e8d2a3404', 'Courbe de la réciproque : symétrie par rapport à y = x'),
    '10393ff9': ('10393ff9-b797-4557-a841-6e0b4e18c52b', 'Continuité lue sur une courbe : saut ou point anguleux'),
    '17f64f63': ('17f64f63-9af0-48ea-96b1-a74e0bef16f4', 'Du signe de f′ au sens de variation de f'),
    '18d38677': ('18d38677-078e-4c6e-91d9-913b2b6b5b99', 'Problème : pour quelles productions le bénéfice est-il nul ?'),
    '1b97da49': ('1b97da49-7eda-4b32-aa3b-21b0c07bfd90', "Conjecturer la limite en +∞ d'une fonction sur sa courbe"),
    '1cebdc08': ('1cebdc08-eab1-43c4-945a-f1f521bdecf1', 'Méthode : théorème des valeurs intermédiaires sur un intervalle ouvert ou infini'),
    '2491dd75': ('2491dd75-f888-4b86-aff6-e969c375cb5c', 'Théorème des valeurs intermédiaires : nombre de solutions de f(x) = k'),
    '24b93988': ('24b93988-18d8-430d-a756-f6f3ac126649', 'Cours : limites de la fonction cube'),
    '2874ad8b': ('2874ad8b-a562-4847-b684-2fd226e3ae0c', 'Une étape de dichotomie à la main'),
    '2b382069': ('2b382069-eaad-4627-8405-bddd24b81c38', 'Intervalles où f est croissante, f′ trinôme du second degré'),
    '318ea542': ('318ea542-65cb-4040-9b46-1d5803d9dee5', 'Étude de fonction : par quoi commencer'),
    '3207b0f8': ('3207b0f8-92cb-4315-aa8b-cd4307802677', "Méthode : montrer qu'une équation a au moins une solution"),
    '3bc9090d': ('3bc9090d-f21e-48c9-91fa-17c526dc80f9', 'Méthode : rédiger le corollaire du TVI (étapes)'),
    '3eb307ff': ('3eb307ff-8dfa-42fb-91de-9d5934a89287', 'Cours : fonctions usuelles continues sur ℝ'),
    '4e5a9b4b': ('4e5a9b4b-f333-4b21-9c37-3c74b9811054', "Arrondi au centième d'une solution"),
    '560effd0': ('560effd0-8fce-46a7-b59e-bc4988f4f1fc', 'Transformer une écriture exponentielle'),
    '575ce0cf': ('575ce0cf-b537-4352-9178-84344ab8b191', 'Programmer la méthode de balayage en Python'),
    '5ab2aee2': ('5ab2aee2-7891-46d8-ba09-eccc9cbefb7a', "Conjecturer la limite en −∞ d'une fonction sur sa courbe"),
    '5e1c0c60': ('5e1c0c60-42eb-4e7d-baea-87bc5f832e1b', 'Carte : signe et variations de exp'),
    '60bd15bb': ('60bd15bb-67a7-4a54-b25e-94744d921b26', "Vrai ou faux : propriétés algébriques de l'exponentielle"),
    '6137a555': ('6137a555-a62d-4382-b509-4a6f7cbd346b', "Quotient d'exponentielles"),
    '641e5a83': ('641e5a83-8e88-41ba-80d1-b8c170686839', 'Méthode de dichotomie en Python'),
    '6a5e58da': ('6a5e58da-8015-4d0d-9a1f-6c8e8d9cae4d', 'Résoudre une inéquation du type eᵘ < eᶜ'),
    '6d611634': ('6d611634-f7a1-4100-b931-9035ea5c0d29', "Limites usuelles d'une fonction"),
    '6fc3554f': ('6fc3554f-241d-44ee-9454-b4c4b8694566', "Méthode : signe de f'(x) = (ax + b)e^(kx)"),
    '7179a3b5': ('7179a3b5-580a-4696-a22e-cd5f89c32c29', 'Résoudre une équation du type eᵘ = eᵛ'),
    '74d77343': ('74d77343-34b9-4259-94c2-c9e2c473b052', 'Calculer une dérivée'),
    '7697d86b': ('7697d86b-0d08-403d-bce2-b4bebff6beea', 'Méthode : variations de (ax + b)e^x, étapes'),
    '76e1ecb5': ('76e1ecb5-90c4-4e40-ae70-82145a2b66e2', 'Cours : limites de la fonction exponentielle'),
    '7defafb9': ('7defafb9-21d3-40c3-855d-b8d3c0410c28', 'Résoudre f(x) ⩽ k avec le tableau de variation'),
    '7ea93a82': ('7ea93a82-d1d2-4dd3-8089-5f58cc1fe08f', 'Dérivable implique continue'),
    '806c10f4': ('806c10f4-d04c-44c2-9af1-84a65b636aca', "Limite d'une fonction par opérations, sans forme indéterminée"),
    '83b1f614': ('83b1f614-95db-4d74-9fbf-d4d502ee8c01', "Maximum local d'une fonction polynôme de degré 3"),
    '8556b0dd': ('8556b0dd-d977-46f3-9ca3-69db15b43c46', 'Cours : signe de f′ et sens de variation de f'),
    '857e8a44': ('857e8a44-8cb0-43b7-a301-ef53de360bdf', "Dichotomie : combien d'étapes pour une précision donnée ?"),
    '85a3aec6': ('85a3aec6-cc35-4293-8b46-cae1fdc03c4b', 'Méthode de Newton en Python : racine cubique'),
    '86a9382a': ('86a9382a-cbe1-4243-9a6c-c077579f7d38', "Problème : à quels instants l'objet est-il à une altitude donnée ?"),
    '895aad2a': ('895aad2a-a0f1-469a-a299-83b066be11b4', "Carte : propriétés algébriques de l'exponentielle"),
    '8997f7c6': ('8997f7c6-4a99-44e0-bd03-e76c7e69c596', 'Dériver un produit'),
    '8b599a53': ('8b599a53-7e46-44a1-8e48-860c4d501b14', 'Dériver g(ax + b)'),
    '8edbace3': ('8edbace3-1b39-4464-a079-42cab3fb710e', 'Théorème des valeurs intermédiaires : x³ + 3x − c sur un intervalle'),
    '8f1bf0e5': ('8f1bf0e5-8fd0-435f-ace1-2d96f1fa9efb', 'Méthode : compter les solutions de f(x) = k avec un tableau de variations'),
    '928de202': ('928de202-55f4-40f3-82f2-8305aacd932f', 'Cours : le théorème des valeurs intermédiaires sans continuité'),
    '9eec2c3e': ('9eec2c3e-e5e1-477b-888b-25dc604c9eed', 'Dériver x ↦ u(x)²'),
    'a2b4c1dc': ('a2b4c1dc-7d1d-4771-89c0-53f11113f9be', 'Méthode : quelle propriété pour écrire sous la forme e^…'),
    'a3184052': ('a3184052-469a-4aff-91ae-36d52139ece2', 'Cours : énoncer le théorème des valeurs intermédiaires'),
    'a4272b10': ('a4272b10-cb61-42d1-8127-6c0224fc1d9b', 'Simplifier une expression exponentielle'),
    'a476f893': ('a476f893-47ad-40f1-ba6a-4ff3e8106a67', 'Problème : la température a-t-elle valu 20 °C ?'),
    'a48f550e': ('a48f550e-a30a-40ea-9318-e2bb6966dc1c', 'Programmer la méthode de dichotomie en Python'),
    'a4d8dc52': ('a4d8dc52-30c4-4414-b9d7-b1a0d13f6ae9', "Asymptote parallèle à un axe : équation à partir d'une limite"),
    'a540eb67': ('a540eb67-7d12-41b0-bf6d-988548b96683', 'Développer avec des exponentielles'),
    'b4096cd8': ('b4096cd8-1aef-4b70-a185-b4b689258e08', 'Étude de fonction : où chercher les limites'),
    'b52763c5': ('b52763c5-432d-4d8c-a680-5848e744103e', 'Cours : la fonction réciproque'),
    'b838be78': ('b838be78-2d94-48dc-bee1-c6a25faafc2e', 'Théorème des valeurs intermédiaires sur ℝ : eˣ + x et eˣ − x'),
    'bb7dc033': ('bb7dc033-259d-4568-8dbe-bb762ea83f99', 'Théorème des valeurs intermédiaires sur une équation donnée'),
    'bd45ed7f': ('bd45ed7f-0e09-4777-9f66-1b932cd087d0', "Puissance et inverse d'une exponentielle"),
    'c10096eb': ('c10096eb-7403-4986-863e-e497ea477f44', 'Théorème des valeurs intermédiaires'),
    'c7aa6bcf': ('c7aa6bcf-82ce-4dc4-90f9-d51105d7f42c', 'Limites en contexte : le comportement à long terme'),
    'ca158850': ('ca158850-a018-415a-be2f-46d1bed5c3fc', 'Cours : limites de la fonction carré'),
    'cb67bd64': ('cb67bd64-a104-4dc8-bf19-e8ef51d2891f', 'Démontrer la dérivée de x ↦ e^(u(x))'),
    'd3ae0f61': ('d3ae0f61-3377-4d00-896e-291aaaf6ba5d', "Encadrer la solution de f(x) = k à l'aide d'un tableau de valeurs"),
    'd4c6df76': ('d4c6df76-e982-4ab1-8b24-41332f61caed', 'Vrai ou faux : comparer deux exponentielles'),
    'd5252b76': ('d5252b76-af91-4581-85c1-86725c5527d3', 'Encadrer une solution par balayage au pas 0,01'),
    'd73d7929': ('d73d7929-fd39-4234-963c-80038c22f5a3', 'Résoudre une inéquation du type eᵘ ≤ eᵛ'),
    'd9b413d1': ('d9b413d1-3bef-466a-9a7c-0d134cc1911a', "Méthode : les étapes de l'étude des variations"),
    'e36e6b45': ('e36e6b45-7f05-45f9-bd23-824d90b21db2', "Cours : quotient, puissance et inverse d'exponentielles"),
    'ec0ce402': ('ec0ce402-b60a-4d38-b798-aa8ed4c7222e', 'Cours : définition de la continuité en un point'),
    'f3957863': ('f3957863-98db-49b8-a739-c32c1c974e21', "Méthode : montrer qu'une équation a exactement une solution"),
    'f61ddbbb': ('f61ddbbb-d952-4b9b-9f1e-28335a508b32', "Tableau de variations d'une fonction avec exponentielle"),
    'f6415cb9': ('f6415cb9-d177-406d-9745-8c7f30840def', 'Opérations sur les limites : formes indéterminées'),
    'fda3dc0b': ('fda3dc0b-3e60-4b32-aaf7-e87c78fc3032', 'Dériver x ↦ e^(u(x))'),
    'fe7f5218': ('fe7f5218-5a09-4ef4-844b-e0d1202dda83', 'Théorème des valeurs intermédiaires : cas strictement monotone'),
}
# Nombre de variations des modèles existants (prod, 2026-12-13) : une quantité ne dépasse pas les variations retenues
NB_VARIATIONS_RETENUES = {'bb7dc033': 3, 'b838be78': 1, '9eec2c3e': 3}
# Modèles neufs de chaque série, repérée par (groupe, type), et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    ('Limites et asymptotes', 'Cours'): [('A1', 1), ('A2', 3)],
    ('Calculer des limites', 'Méthodes'): [('B1', 3)],
    ('Exploiter le tableau de variation', 'Méthodes'): [('C1', 2)],
    ('Encadrer une solution', 'Méthodes'): [('D1', 2)],
    ('Fonction réciproque', 'Cours'): [('E1', 1)],
    ('Dériver une composée', 'Cours'): [('F1', 1), ('F2', 3)],
    ('Dériver une composée', 'Méthodes'): [('F3', 3)],
    ('Étudier une fonction', 'Applications'): [('G1', 3)],
    ('Équations et inéquations avec exp', 'Méthodes'): [('H1', 2)],
    ('Équations et inéquations avec exp', 'Applications'): [('H2', 2), ('H3', 2)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte) — phase 0
NEUFS_PAR_BILAN = {COMPO.P1: ['A2', 'B1'], COMPO.P2: ['C1', 'D1'],
                   COMPO.P3: ['F2', 'F3', 'G1', 'H1', 'H2', 'H3']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tcomp-series-continuite/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 13, len(neufs)
assert all(n[0] for n in neufs.values())


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m, q=None):
    id8, quantite = m[0], m[1]
    variations = m[2] if len(m) > 2 else None
    if variations is not None:
        assert len(variations) == NB_VARIATIONS_RETENUES[id8], id8
    return item(*EX[id8], quantite if q is None else q, variations)


series = []
partie_ex = []  # lignes des séries de la partie en cours (pour son bilan)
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
        items, vus = [], set()
        for m, typ in partie_ex:
            if m[0] not in CARTES and typ not in ('Algorithmes', 'Démonstrations') and m[0] not in vus:
                vus.add(m[0])
                items.append(existant(m, 1))
        for cle in NEUFS_PAR_BILAN[p]:
            ident, nom, carte = neufs[cle]
            assert not carte, cle
            items.append(item(ident, nom, 1))
        partie_ex = []
    else:
        items = [existant(m) for m in s['m']]
        partie_ex += [(m, t) for m in s['m']]
        for cle, q in NEUFS_PAR_SERIE.get((g, t), []):
            ident, nom, _ = neufs[cle]
            items.append(item(ident, nom, q))
            places.add(cle)
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres)
assert len(series) == 38, len(series)

doc = {'modeleDeChapitre': {'titre': 'Résoudre f(x) = k sans formule : continuité et variations',
                            'id': 'd6391a1e-2620-49c9-8f44-c81f635d71cd'},
       'grade': 'T_COMP', 'niveauxAcceptes': ['1_SPE', 'T_SPE'], 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-continuite.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
