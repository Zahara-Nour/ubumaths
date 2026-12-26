"""Fichier des 33 séries de « Ramener l'immense à l'échelle humaine : la fonction logarithme » (Tle spé),
d'après la composition validée (2026-12-13) et la phase 0 du lot des 3 modèles neufs.

Usage : python3 docs/wip/questions/series-tspe-logarithme-fichier.py <worktree>
  - composition : series-tspe-logarithme-composition.py (id courts, quantités, variations retenues, bilans) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-logarithme/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-logarithme.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-logarithme-composition')
S = COMPO.S

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Groupes dont le titre court existe déjà en base (chapitre de l'exponentielle) : la partie entre dans le titre
GROUPES_AVEC_PARTIE = {'Croissances comparées'}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Fonctions': 'b138aafc-ad8a-4c13-8865-46fa2684e888',
    'Logarithmes': 'f4c26640-7694-416f-b89a-b066e7f4928d',
    "réciproque de l'exponentielle": '0adbade6-ccd6-459e-8902-7c20b5154e63',
    'courbe': '21d40810-8b89-48c9-bbe6-c2b376e1f90c',  # Fonctions > Logarithmes
    'limites usuelles': 'd4b6eedb-c034-44f3-b37e-02f203fbb228',  # Fonctions > Limites de fonctions
    'croissances comparées': 'c1f3c530-0799-4937-9909-d54bcf8112d1',  # Fonctions > Limites de fonctions
    'propriétés algébriques': 'dae7b3f1-f2c2-4c31-85e6-0949d23ecd43',
    'équations et inéquations': 'ee6b005b-726d-4836-9a78-dc271e7259cf',
    'dérivée': '2d14fb5c-ed63-4d93-a22b-b273e3cace24',
    'fonctions composées': '42dffc12-7fcf-47ff-9ddf-c027ecdcf6cb',  # Fonctions > Dérivation
}
# Modèles existants retenus (prod, tous publiés, 2026-12-13) : id8 -> (id, titre, nombre de variations)
EX = {
    '00290647': ('00290647-b4f3-4b3a-a3d4-bb99744e8e4f', 'Méthode : quelle formule pour dériver cette fonction avec ln ?', 4),
    '029e053c': ('029e053c-5304-4831-821f-c596729654cc', 'Cours : dérivée de ln et de ln u (carte)', 2),
    '043436d5': ('043436d5-b6ad-4525-ab33-6b5bb0ebc48e', 'Raisonner par équivalence', 3),
    '04f3fc54': ('04f3fc54-133f-436f-8bab-359545065a88', "Problème : utiliser l'allure des courbes de référence", 6),
    '0631932e': ('0631932e-1b09-4116-a150-d1d3cf2e6f0c', 'Cours : les limites de la fonction ln', 2),
    '14036c68': ('14036c68-6854-422b-b06d-3890b3745573', 'Résoudre une inéquation avec ln', 5),
    '1a57c0a4': ('1a57c0a4-8992-4c3f-8ca7-f1a7ce9320dc', 'ln et exp, fonctions réciproques : calculer sans calculatrice', 5),
    '2491dd75': ('2491dd75-f888-4b86-aff6-e969c375cb5c', 'Théorème des valeurs intermédiaires : nombre de solutions de f(x) = k', 5),
    '28359b03': ('28359b03-ea54-4936-bc9f-333fa53bee45', 'Problème : durée avant de passer un seuil (exp et ln)', 3),
    '28ede1b8': ('28ede1b8-76ec-4343-aab3-cd4f5f8a37a2', 'Problème : demi-vie, doublement (exp et ln)', 3),
    '2cef3442': ('2cef3442-e79c-4be5-b139-dce2d32a9fb0', 'Croissances comparées : logarithme et puissances', 4),
    '2d8d1efd': ('2d8d1efd-3882-4797-b7ed-adf3b3e40b31', 'Démontrer la dérivée de la fonction logarithme népérien', 4),
    '353b4748': ('353b4748-c1a3-43a7-8578-c63a831a3f33', 'Cours : propriétés algébriques du logarithme (carte)', 2),
    '447167a7': ('447167a7-cb4e-4e5c-96de-cd9dde2c9c32', "Méthode : étudier les variations d'une fonction avec ln (étapes)", 2),
    '49e4a5eb': ('49e4a5eb-0d99-4958-b12c-7a983acacf56', 'Cours : signe et sens de variation de exp', 2),
    '4f1e938f': ('4f1e938f-b98a-47c3-a5d8-3e7cc7484198', "Problème : seuil d'une évolution à taux fixe (ln)", 3),
    '50feeefd': ('50feeefd-27d8-4b73-9e97-e3226091fb0a', 'Dérivée de eᵘ, ln u et u²', 9),
    '560effd0': ('560effd0-8fce-46a7-b59e-bc4988f4f1fc', 'Transformer une écriture exponentielle', 4),
    '58845f60': ('58845f60-5fcc-453e-bdb1-d52b5dc0f7a4', 'Problème : optimiser une fonction avec ln', 3),
    '6137a555': ('6137a555-a62d-4382-b509-4a6f7cbd346b', "Quotient d'exponentielles", 3),
    '66f033c1': ('66f033c1-32f2-4517-a38c-819fb9b32abe', 'Résoudre une équation avec exp', 2),
    '6a5e58da': ('6a5e58da-8015-4d0d-9a1f-6c8e8d9cae4d', 'Résoudre une inéquation du type eᵘ < eᶜ', 6),
    '6db86c85': ('6db86c85-bf17-4993-a0eb-8f13a428ce2d', 'Méthode : résoudre une équation avec ln ou exp (étapes)', 2),
    '6fe11613': ('6fe11613-789b-43c1-a38b-0d72bcb0d44e', 'Résoudre une équation du type eᵘ = eᶜ', 2),
    '7179a3b5': ('7179a3b5-580a-4696-a22e-cd5f89c32c29', 'Résoudre une équation du type eᵘ = eᵛ', 2),
    '723779c8': ('723779c8-23a5-4768-9648-a19cab5558be', "Dérivée d'une fonction avec ln", 4),
    '74b103a8': ('74b103a8-2b7e-4647-b056-65a97e598659', 'Reconnaître la courbe de ln', 1),
    '76ff70eb': ('76ff70eb-efda-4ba7-8233-16c9b3d125f7', "Cours : le logarithme népérien, réciproque de l'exponentielle", 2),
    '7c8b341b': ('7c8b341b-34e4-4328-9e21-d4b508796021', 'Propriétés algébriques du logarithme', 5),
    '7f13ca89': ('7f13ca89-ad64-4665-9f6b-e11fad8f8b08', "Intervalle de croissance ou de décroissance d'une fonction avec ln", 5),
    '80c48f6c': ('80c48f6c-2d5b-4382-991d-90ecfb213baa', 'Méthode : inéquation avec ln ou exp, le sens change-t-il ?', 4),
    '86c59a05': ('86c59a05-936c-41a5-a05e-d85ab56a2bfb', 'Variations de ln : comparer, signe', 4),
    '8a28feb1': ('8a28feb1-5d10-4f61-8215-5550568f2554', 'Démontrer que (1 + x/n)ⁿ tend vers eˣ', 4),
    '97309b20': ('97309b20-645e-403b-8531-5334374a5996', 'Fonction x ↦ xᵃ : définition, valeurs, dérivée', 4),
    '99326dee': ('99326dee-fede-4759-ae26-788fac2d614f', "Limite d'une fonction avec ln, sans forme indéterminée", 6),
    '9ad36217': ('9ad36217-5f60-45c7-83ce-a1a870adc5da', 'Courbes de ln et exp : symétrie par rapport à y = x', 2),
    '9de80159': ('9de80159-979b-4917-81e4-8e956147dafc', 'Dérivée de la fonction logarithme', 2),
    'a1d2cb60': ('a1d2cb60-8303-45b8-acee-8d5710413c50', "Programmer l'algorithme de Briggs pour le logarithme en Python", 3),
    'a6b6db45': ('a6b6db45-3c42-42a3-b697-5a31f3e7f0cc', 'Limite de b + a ln x en 0', 1),
    'a6e58402': ('a6e58402-43a7-486e-8a78-086112252e04', "Ensemble de définition d'une fonction avec ln", 5),
    'a9e704c1': ('a9e704c1-9d00-4e2e-8b36-7407f9cf692b', 'Méthode : plus petit n tel que qⁿ passe un seuil (étapes)', 2),
    'ae42147e': ('ae42147e-460b-48ee-8330-f999ddc76275', 'Dériver x ↦ ln(u(x))', 5),
    'b52763c5': ('b52763c5-432d-4d8c-a680-5848e744103e', 'Cours : la fonction réciproque', 6),
    'b9d07c7b': ('b9d07c7b-1e16-4e77-8772-f6e544b7dffe', 'Cours : la courbe de la fonction ln', 2),
    'c24d21e1': ('c24d21e1-1441-4f0a-90fd-12a0288a234a', "Exponentielle d'une somme", 2),
    'd3301f2d': ('d3301f2d-6293-4766-a789-d432cb11b489', 'Résoudre une équation avec ln', 6),
    'd4c6df76': ('d4c6df76-e982-4ab1-8b24-41332f61caed', 'Vrai ou faux : comparer deux exponentielles', 3),
    'd895cd63': ('d895cd63-f60e-4507-93a7-4098d1c2670b', 'Méthode : quelle propriété du logarithme utiliser ?', 4),
    'e49adb14': ('e49adb14-031a-4457-b5f4-94e87cfd4092', 'Cours : limites de la fonction logarithme népérien', 5),
    'e6b429b4': ('e6b429b4-e6b4-41a1-b25b-57b66c989ce4', "Produit d'exponentielles", 2),
    'f1963ef2': ('f1963ef2-4618-4ae7-9491-9955dacd0258', 'Seuil : plus petit entier n tel que qⁿ dépasse une valeur (logarithme)', 4),
    'f455700a': ('f455700a-468b-4ca0-bf2d-2b7bde135416', 'Algorithme de Briggs pour le logarithme en Python', 3),
    'f68e6a98': ('f68e6a98-a41a-4f13-8c25-a5d00730f10e', 'Démontrer la limite en 0 de x ln x', 4),
    'ff945873': ('ff945873-5bd3-4966-bedf-b950781ac653', 'Cours : définition du logarithme népérien (choix)', 4),
    'ffd5c051': ('ffd5c051-3db1-416b-9279-ee740ffb8d34', 'Propriétés algébriques du logarithme', 7),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-logarithme/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')),
                                                len(d['variations']))
assert sorted(neufs) == ['N1', 'N2', 'N3'], neufs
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
    """Ligne « ecrire » de la composition : « N2 … ×3 — TSPE-443 » → item (carte : 1 question)."""
    cle = texte.split(' ')[0]
    ident, titre, carte, nv = neufs[cle]
    q = 1 if carte else int(texte.split('×')[-1].split(' ')[0])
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
        if g == 'Pour aller plus loin' or g in GROUPES_AVEC_PARTIE:
            titre = f'{COURT} · {p} · {g} · {t}'
        else:
            titre = f'{COURT} · {g} · {t}'
    serie = {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r]}
    if g is not None:
        serie['group_name'] = g
    serie.update({'part_name': p, 'form': forme, 'items': items})
    series.append(serie)

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 33, len(series)

doc = {'modeleDeChapitre': {'titre': "Ramener l'immense à l'échelle humaine : la fonction logarithme",
                            'id': '2012a7dd-eb5e-4dde-a42c-d2b23acc8e59'},
       'grade': 'T_SPE', 'niveauxAcceptes': ['T_COMP'], 'niveauxPreparation': ['1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_SPE-logarithme.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
