"""Ajoute les erreurs prévues au modèle publié eadf2049, repris dans les séries du chapitre « médiatrice et
symétrie axiale » (6e).

Chantier series-6e-symetrie, section « Erreurs prévues des modèles publiés : phase 0 » du journal ; phase 0
validée par David le 2026-12-14. Source : l'instantané de prod `scripts/questions/6e-series-symetrie-publies/`
(export du 2026-12-14) ; sortie : `scripts/questions/6e-series-symetrie-erreurs/`, lot `symetrie-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des 3 cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre.

a, c, n en millimètres (réponses en cm). Aucune erreur ne coïncide avec la bonne réponse (a, c, n > 0).
Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution.

Usage : python3 docs/wip/questions/series-6e-symetrie-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as F

SOURCE = 'scripts/questions/6e-series-symetrie-publies'
SORTIE = 'scripts/questions/6e-series-symetrie-erreurs'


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

M1_SANS_MB = ('Tu as oublié le côté MB. M est sur la médiatrice de [AB] : MB est égal à MA, il compte'
              ' aussi dans le périmètre.')
M1_SANS_AB = 'Tu as oublié le côté AB : le périmètre du triangle est la somme de ses trois côtés.'
M1_QUATRE = ('Tu as compté quatre côtés : le triangle MAB n\'en a que trois, MA, MB (égal à MA) et AB,'
             ' chacun une fois.')

M2_SANS_MOITIE = ('Tu as trouvé MA + MB ensemble. Comme MA = MB, il faut encore partager ce résultat en'
                  ' deux.')
M2_AB_GARDE = ('Tu as partagé tout le périmètre en deux sans retirer d\'abord AB : enlève AB, puis partage'
               ' ce qui reste entre MA et MB.')
M2_AB_AJOUTE = ('Tu as ajouté AB au périmètre au lieu de le retirer : MA + MB, c\'est le périmètre moins'
                ' AB.')

M3_MOITIE = ('Tu as additionné seulement MA et NB : le quadrilatère AMBN a quatre côtés, et MB = MA,'
             ' NA = NB.')
M3_SANS_NA = ('Tu as oublié NA. N est aussi sur la médiatrice de [AB] : NA est égal à NB, il compte dans'
              ' le périmètre.')
M3_SANS_MB = ('Tu as oublié MB. M est sur la médiatrice de [AB] : MB est égal à MA, il compte dans le'
              ' périmètre.')

# ---------------------------------------------------------------------------------------------
# Erreurs : (variation, case, [erreurs])
# ---------------------------------------------------------------------------------------------

ERREURS = {
    'eadf2049': [
        # v1 : périmètre de MAB = (2a + c) / 10
        (0, 0, [E('{{eval:(a+c)/10;d}}', M1_SANS_MB, 'MB oublié'),
                E('{{eval:2*a/10;d}}', M1_SANS_AB, 'AB oublié'),
                E('{{eval:2*(a+c)/10;d}}', M1_QUATRE, 'Quatre côtés')]),
        # v2 : MA = a / 10, d'après P = (2a + c) / 10
        (1, 0, [E('{{eval:2*a/10;d}}', M2_SANS_MOITIE, 'Pas partagé en deux'),
                E('{{eval:(2*a+c)/20;d}}', M2_AB_GARDE, 'AB pas retiré'),
                E('{{eval:(a+c)/10;d}}', M2_AB_AJOUTE, 'AB ajouté')]),
        # v3 : périmètre de AMBN = 2(a + n) / 10
        (2, 0, [E('{{eval:(a+n)/10;d}}', M3_MOITIE, 'MA + NB seulement'),
                E('{{eval:(2*a+n)/10;d}}', M3_SANS_NA, 'NA oublié'),
                E('{{eval:(a+2*n)/10;d}}', M3_SANS_MB, 'MB oublié')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, (variation, variables, réponse exacte, message)
# ---------------------------------------------------------------------------------------------


def S(vi, variables, valeur, message):
    return (vi, variables, valeur, message)


V1 = {'a': 45, 'c': 50}
V3 = {'a': 45, 'n': 30}
SPECS = {
    'eadf2049': [S(0, V1, F(95, 10), M1_SANS_MB), S(0, V1, 9, M1_SANS_AB), S(0, V1, 19, M1_QUATRE),
                 S(1, V1, 9, M2_SANS_MOITIE), S(1, V1, 7, M2_AB_GARDE), S(1, V1, F(95, 10), M2_AB_AJOUTE),
                 S(2, V3, F(75, 10), M3_MOITIE), S(2, V3, 12, M3_SANS_NA), S(2, V3, F(105, 10), M3_SANS_MB)],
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
print(len(ERREURS), 'modèle(s),', sum(len(e) for c in ERREURS.values() for _, _, e in c), 'erreurs,',
      sum(len(s) for s in SPECS.values()), 'specs écrits dans', SORTIE)
