"""Ajoute les erreurs prévues aux 4 modèles publiés repris dans les séries du chapitre « le cercle » (6e).

Chantier series-6e-cercle, section « Erreurs prévues des modèles publiés : phase 0 » du journal ; phase 0
validée par David le 2026-12-13. Source : l'instantané de prod `scripts/questions/6e-series-cercle-publies/`
(export du 2026-12-13) ; sortie : `scripts/questions/6e-series-cercle-erreurs/`, lot `cercle-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des 5 cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre.

Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution. Deux erreurs seulement là
où il n'y en a pas trois de réelles (3ec74bbc, b8939937). Une erreur qui tombe sur la bonne réponse d'un tirage
(addition sans retenue de 4a86db27) est ignorée par le juge : la formule rend alors la bonne réponse.

Usage : python3 docs/wip/questions/series-6e-cercle-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as F

SOURCE = 'scripts/questions/6e-series-cercle-publies'
SORTIE = 'scripts/questions/6e-series-cercle-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def fr(x):
    """Nombre décimal exact → saisie d'élève (virgule)."""
    x = F(x)
    n = 0
    while x.denominator != 1 and n < 8:
        x *= 10
        n += 1
    assert x.denominator == 1, 'non décimal'
    s = str(x.numerator).rjust(n + 1, '0')
    ent, dec = (s[:-n], s[-n:]) if n else (s, '')
    dec = dec.rstrip('0')
    return ent + ('{,}' + dec if dec else '')


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_DIFFERENCE = ('Tu as fait une soustraction : le point C est sur le segment [AB], donc [AB] est fait de [AC]'
                ' et de [CB]. On additionne leurs longueurs.')
M_PARTIES = ('Tu as additionné les chiffres après la virgule comme un nombre entier : 10 dixièmes font'
             ' 1 unité.')
M_RETENUE = 'Tu as oublié la retenue : les dixièmes font plus d\'une unité, elle s\'ajoute aux unités.'

M_AB_RECOPIE = 'Tu as recopié la longueur AB : I est le milieu de [AB], donc AI est la moitié de AB.'
M_AB_DOUBLE = 'Tu as doublé AB : I est le milieu de [AB], donc AI est la moitié de AB, pas le double.'
M_AI_RECOPIE = 'Tu as recopié la longueur AI : I est le milieu de [AB], donc AB est le double de AI.'
M_AI_MOITIE = 'Tu as pris la moitié de AI : I est le milieu de [AB], donc AB est le double de AI.'

M_INVERSE = ('Tu as fait l\'inverse : le diamètre est le double du rayon, et le rayon la moitié du'
             ' diamètre.')
M_RECOPIE = ('Tu as recopié la longueur donnée : le diamètre est le double du rayon, et le rayon la moitié du'
             ' diamètre.')

M_DEUX = ('Deux cercles ne se coupent pas toujours en deux points : compare la somme des deux rayons avec la'
          ' distance AB.')
M_UN = ('Un seul point, c\'est quand les deux cercles se touchent : la somme des deux rayons est alors égale à'
        ' AB. Compare-les.')
M_ZERO = ('Aucun point, c\'est quand les deux cercles ne se touchent pas : la somme des deux rayons est alors'
          ' plus petite que AB. Compare-les.')

# ---------------------------------------------------------------------------------------------
# Erreurs : (variation, case, [erreurs])
# ---------------------------------------------------------------------------------------------

# 4a86db27 v1 : AC = p/10, CB = q/10, AB = (p + q)/10. Avec retenue (mod(p,10) + mod(q,10) ≥ 10) : parties
# additionnées à part (3,4 + 2,8 → 5,12) et retenue oubliée (5,2) ; sans retenue, la bonne réponse.
RET = 'mod(p,10)+mod(q,10)>=10'
JUSTE_4A = '{{eval:(p+q)/10;d}}'

ERREURS = {
    '4a86db27': [
        (0, 0, [E('{{eval:abs(p-q)/10;d}}', M_DIFFERENCE, 'Différence au lieu de la somme'),
                E('{{if:' + RET + '|{{eval:(100*(floor(p/10)+floor(q/10))+mod(p,10)+mod(q,10))/100;d}}|'
                  + JUSTE_4A + '}}', M_PARTIES, 'Dixièmes additionnés comme un entier'),
                E('{{if:' + RET + '|{{eval:(p+q-10)/10;d}}|' + JUSTE_4A + '}}', M_RETENUE,
                  'Retenue oubliée')]),
    ],
    '3ec74bbc': [
        (0, 0, [E('{{eval:h/5;d}}', M_AB_RECOPIE, 'AB recopié'),
                E('{{eval:2*h/5;d}}', M_AB_DOUBLE, 'AB doublé')]),
        (1, 0, [E('{{eval:a/10;d}}', M_AI_RECOPIE, 'AI recopié'),
                E('{{eval:a/20;d}}', M_AI_MOITIE, 'Moitié de AI')]),
    ],
    # b8939937 v2 : k = 1, rayon r/10 → diamètre 2r/10 ; k = 2, diamètre r/5 → rayon r/10.
    'b8939937': [
        (1, 0, [E('{{if:k==1|{{eval:r/20;d}}|{{eval:2*r/5;d}}}}', M_INVERSE, 'Moitié et double inversés'),
                E('{{eval:k*r/10;d}}', M_RECOPIE, 'Longueur donnée recopiée')]),
    ],
    # 2f3da9ce v3 : nb = 3 − k points (k = 1 → 2 points, k = 2 → 1 point, k = 3 → aucun).
    '2f3da9ce': [
        (2, 0, [E('2', M_DEUX, 'Toujours deux points'),
                E('1', M_UN, 'Un seul point'),
                E('0', M_ZERO, 'Aucun point')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, (variation, variables, réponse exacte, message)
# ---------------------------------------------------------------------------------------------


def S(vi, variables, valeur, message):
    return (vi, variables, valeur, message)


V4A = {'p': 34, 'q': 28}  # 3,4 + 2,8 = 6,2
SPECS = {
    '4a86db27': [S(0, V4A, F(6, 10), M_DIFFERENCE), S(0, V4A, F(512, 100), M_PARTIES),
                 S(0, V4A, F(52, 10), M_RETENUE)],
    '3ec74bbc': [S(0, {'h': 28}, F(56, 10), M_AB_RECOPIE), S(0, {'h': 28}, F(112, 10), M_AB_DOUBLE),
                 S(1, {'a': 24}, F(24, 10), M_AI_RECOPIE), S(1, {'a': 24}, F(12, 10), M_AI_MOITIE)],
    'b8939937': [S(1, {'k': 1, 'r': 35}, F(175, 100), M_INVERSE), S(1, {'k': 1, 'r': 35}, F(35, 10), M_RECOPIE),
                 S(1, {'k': 2, 'r': 35}, 14, M_INVERSE), S(1, {'k': 2, 'r': 35}, 7, M_RECOPIE)],
    '2f3da9ce': [S(2, {'k': 2, 'n': 9}, 2, M_DEUX), S(2, {'k': 1, 'n': 9}, 1, M_UN),
                 S(2, {'k': 2, 'n': 9}, 0, M_ZERO)],
}


def spec_json(vi, variables, valeur, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': [fr(valeur)],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    m = copy.deepcopy(m)
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = erreurs
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles,', sum(len(e) for c in ERREURS.values() for _, _, e in c), 'erreurs,',
      sum(len(s) for s in SPECS.values()), 'specs écrits dans', SORTIE)
