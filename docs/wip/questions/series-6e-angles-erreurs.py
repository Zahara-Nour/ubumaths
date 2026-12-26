"""Ajoute les erreurs prévues aux 2 modèles publiés repris dans les séries du chapitre « les angles » (6e).

Chantier series-6e-angles, section « Erreurs prévues des modèles publiés : phase 0 » du journal ; phase 0
validée par David le 2026-12-14. Source : l'instantané de prod `scripts/questions/6e-series-angles-publies/`
(export du 2026-12-14) ; sortie : `scripts/questions/6e-series-angles-erreurs/`, lot `angles-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des 2 cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre.

Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution. Deux erreurs seulement
pour e60b68f8 v3 : pas de troisième erreur réelle.

Usage : python3 docs/wip/questions/series-6e-angles-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as F

SOURCE = 'scripts/questions/6e-series-angles-publies'
SORTIE = 'scripts/questions/6e-series-angles-erreurs'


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

M_COMPLEMENTAIRE = ('Tu as complété jusqu\'à un angle droit : deux angles supplémentaires forment ensemble un'
                    ' angle plat, pas un angle droit.')
M_PLEIN = ('Tu as complété jusqu\'à un angle plein : deux angles supplémentaires forment ensemble un angle'
           ' plat, la moitié d\'un tour.')
M_RECOPIE_SUPP = ('Tu as recopié la mesure donnée : les deux angles ne sont pas égaux, ensemble ils forment'
                  ' un angle plat.')

M_MOITIE = ('Tu as pris la moitié : la bissectrice partage l\'angle en deux, donc l\'angle entier est le'
            ' double de chaque moitié.')
M_RECOPIE_BISS = ('Tu as recopié la mesure donnée : elle ne mesure qu\'une des deux moitiés de l\'angle. L\'angle'
                  ' entier en est le double.')

# ---------------------------------------------------------------------------------------------
# Erreurs : (variation, case, [erreurs])
# ---------------------------------------------------------------------------------------------

ERREURS = {
    # c8741112 v3 : supplémentaire d'un angle de a°, a de 20 à 70, réponse 180 − a.
    'c8741112': [
        (2, 0, [E('{{eval:90-a}}', M_COMPLEMENTAIRE, 'Complément à 90'),
                E('{{eval:360-a}}', M_PLEIN, 'Complément à 360'),
                E('{{a}}', M_RECOPIE_SUPP, 'Mesure recopiée')]),
    ],
    # e60b68f8 v3 : angle entier d'après sa moitié c, c de 20 à 80, réponse 2c.
    'e60b68f8': [
        (2, 0, [E('{{eval:c/2;d}}', M_MOITIE, 'Moitié au lieu du double'),
                E('{{c}}', M_RECOPIE_BISS, 'Mesure recopiée')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, (variation, variables, réponse exacte, message)
# ---------------------------------------------------------------------------------------------


def S(vi, variables, valeur, message):
    return (vi, variables, valeur, message)


SPECS = {
    'c8741112': [S(2, {'a': 40}, 50, M_COMPLEMENTAIRE), S(2, {'a': 40}, 320, M_PLEIN),
                 S(2, {'a': 40}, 40, M_RECOPIE_SUPP)],
    'e60b68f8': [S(2, {'c': 35}, F(35, 2), M_MOITIE), S(2, {'c': 35}, 35, M_RECOPIE_BISS)],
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
