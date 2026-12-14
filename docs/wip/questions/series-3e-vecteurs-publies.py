"""Ajoute les erreurs prévues (et leurs specs) à 2 modèles publiés repris dans les séries du chantier
series-3e-vecteurs : e7ef2835 (« Ce que conserve une translation », 4e, v1 à v3) et 95bea43b
(« Côtés opposés et diagonales d'un parallélogramme », 5e, v1, Préparation).

Lit l'export de la prod (`pnpm tsx scripts/export-question-templates.ts --dir <export> --ids …`) et
écrit un JSON par modèle dans scripts/questions/3-series-vecteurs-publies/ (lot `vecteurs-erreurs-3`
de scripts/update-published-questions.ts). Seules les cases listées reçoivent des erreurs ; ni les
variables, ni les conditions, ni les specs d'origine ne changent.

Chaque erreur est vérifiée sur TOUS les tirages (énumération des domaines) : le script refuse d'écrire
si une erreur vaut la bonne réponse sur un seul tirage.

Écart à la phase 0 : e7ef2835 v1 (longueur DE) ajoutée : la phase 0 lisait l'avertissement de
`question:specs`, qui numérote les variations depuis 1. v1 à v3 gardent deux erreurs chacune. Longueur :
AB + AD et AD (|AD − AB| vaut AB quand AD = 2 AB, tiré). Angle : 180 − α et 90 (« 90 − α »
vaut la bonne réponse pour α = 45, qui est tiré) ; aire : double et moitié (la figure ne donne aucune
autre mesure, aucune troisième erreur d'élève ne se prévoit). 95bea43b v1 : AC et BD / 2 ; « BD » vaut la
bonne réponse quand BD = AO (m = 5, p = 2, tiré).

Usage : python3 docs/wip/questions/series-3e-vecteurs-publies.py <export> scripts/questions/3-series-vecteurs-publies
"""
import json
import os
import sys

EXPORT, SORTIE = sys.argv[1], sys.argv[2]

# (id8, variation, [(réponse gabarit, fonction de valeur, message, label)], domaine, valeur juste, specs)
M_DE_SOMME = ('Tu as ajouté la longueur de la flèche : une translation fait glisser le segment sans'
              ' l\'allonger, DE = AB.')
M_DE_AD = ('AD est la longueur du glissement, pas celle du segment : une translation conserve les'
           ' longueurs, DE = AB.')
M_ANG_SUP = ('Tu as pris le supplémentaire de l\'angle : une translation conserve les angles,'
             ' l\'angle image a la même mesure.')
M_ANG_DROIT = 'Rien n\'indique un angle droit : une translation conserve la mesure de l\'angle donné.'
M_AIR_DBL = ('Une translation fait glisser la figure sans l\'agrandir : l\'aire ne double pas, elle'
             ' reste la même.')
M_AIR_MOIT = 'Une translation ne réduit pas la figure : l\'aire reste la même.'
M_AO_AC = ('Tu as donné la longueur de la diagonale entière : les diagonales se coupent en leur'
           ' milieu, O est le milieu de [AC].')
M_AO_BD2 = 'Tu as pris la moitié de l\'autre diagonale : O est le milieu de [AC], cherche avec AC.'

AJOUTS = {
    'e7ef2835': [
        (1, [('{{eval:ab+ad}}', lambda v: v['ab'] + v['ad'], M_DE_SOMME, 'AB + AD'),
             ('{{ad}}', lambda v: v['ad'], M_DE_AD, 'Longueur de la flèche')],
         [{'ab': a, 'ad': d} for a in range(3, 13) for d in range(5, 16) if d != a], lambda v: v['ab']),
        (2, [('{{eval:180-ang}}', lambda v: 180 - v['ang'], M_ANG_SUP, 'Angle supplémentaire'),
             ('90', lambda v: 90, M_ANG_DROIT, 'Angle droit')],
         [{'ang': a} for a in range(25, 81)], lambda v: v['ang']),
        (3, [('{{eval:2*air}}', lambda v: 2 * v['air'], M_AIR_DBL, 'Aire doublée'),
             ('{{eval:air/2}}', lambda v: v['air'] / 2, M_AIR_MOIT, 'Aire divisée par 2')],
         [{'air': a} for a in range(6, 41)], lambda v: v['air']),
    ],
    '95bea43b': [
        (1, [('{{c}}', lambda v: 2 * v['m'], M_AO_AC, 'Diagonale entière'),
             ('{{eval:d/2}}', lambda v: (2 * v['p'] + 1) / 2, M_AO_BD2, 'Moitié de l\'autre diagonale')],
         [{'m': m, 'p': p} for m in range(3, 9) for p in range(2, 6)], lambda v: v['m']),
    ],
}

SPECS = {
    'e7ef2835': [
        (1, {'ab': '5', 'ad': '9'}, ['14', '9'], ['5']),
        (2, {'ang': '47'}, ['133', '90'], ['47']),
        (3, {'air': '18'}, ['36', '9'], ['18']),
    ],
    '95bea43b': [
        (1, {'c': '12', 'd': '7', 'm': '6', 'p': '3'}, ['12', '3.5'], ['6']),
    ],
}


def verifier(id8, vi, erreurs, domaine, juste):
    for v in domaine:
        for _, f, _, lab in erreurs:
            if abs(f(v) - juste(v)) < 1e-9:
                raise SystemExit(f'⛔ {id8} v{vi} : « {lab} » vaut la bonne réponse pour {v}')


os.makedirs(SORTIE, exist_ok=True)
for id8, lots in AJOUTS.items():
    with open(os.path.join(EXPORT, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    for vi, erreurs, domaine, juste in lots:
        verifier(id8, vi, erreurs, domaine, juste)
        blank = m['variations'][vi]['blanks'][0]
        if blank.get('expectedErrors'):
            raise SystemExit(f'⛔ {id8} v{vi} a déjà des erreurs prévues')
        blank['expectedErrors'] = [{'answer': a, 'message': msg, 'label': lab}
                                   for a, _, msg, lab in erreurs]
    for vi, variables, reponses, _ in SPECS[id8]:
        erreurs = next(e for v, e, _, _ in AJOUTS[id8] if v == vi)
        for rep, (_, _, msg, lab) in zip(reponses, erreurs):
            m['testSpecs'].append({'description': f'Erreur prévue : {lab}', 'variationIndex': vi,
                                   'variables': variables, 'answers': [rep],
                                   'expected': {'status': 'incorrect', 'expectedErrorMessage': msg}})
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print('✓', id8, m['title'])
