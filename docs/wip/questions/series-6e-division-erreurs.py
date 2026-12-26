"""Ajoute les erreurs prévues aux 8 modèles publiés repris dans les séries du chapitre « Faire des parts égales :
la division » (6e).

Chantier series-6e-division, section « Erreurs prévues des modèles publiés : phase 0 » du journal ; phase 0
validée par David le 2026-12-13. Source : l'instantané de prod `scripts/questions/6e-series-division-publies/`
(export du 2026-12-13) ; sortie : `scripts/questions/6e-series-division-erreurs/`, lot `division-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre. 3f4bacc6 v6 (jour de la semaine)
reste sans erreur prévue : case à choix, les pièges sont les autres jours.

Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution. Les réponses des specs sont
calculées ici (fractions exactes), et le script vérifie qu'aucune erreur ne tombe sur la bonne réponse.

Usage : python3 docs/wip/questions/series-6e-division-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as F

SOURCE = 'scripts/questions/6e-series-division-publies'
SORTIE = 'scripts/questions/6e-series-division-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def fr(x):
    """Nombre décimal exact → saisie d'élève (virgule, espace fine des milliers)."""
    x = F(x)
    neg = x < 0
    x = abs(x)
    n = 0
    while x.denominator != 1 and n < 8:
        x *= 10
        n += 1
    assert x.denominator == 1, 'non décimal'
    s = str(x.numerator).rjust(n + 1, '0')
    ent, dec = (s[:-n], s[-n:]) if n else (s, '')
    dec = dec.rstrip('0')
    groupes = []
    while len(ent) > 3:
        groupes.insert(0, ent[-3:])
        ent = ent[:-3]
    groupes.insert(0, ent)
    ent = '\\,'.join(groupes) if len(''.join(groupes)) > 3 else ''.join(groupes)
    return ('-' if neg else '') + ent + ('{,}' + dec if dec else '')




# ---------------------------------------------------------------------------------------------
# Messages (sans formule ni variable : ils ne sont pas réécrits à la résolution)
# ---------------------------------------------------------------------------------------------

M_VIRGULE_OUBLIEE = 'Tu as oublié la virgule : place-la au quotient quand tu abaisses le chiffre des dixièmes.'
M_RANG_TROP = 'Ta virgule est décalée d\'un rang : vérifie en multipliant ton quotient par le diviseur.'
M_MULTIPLIE = 'Tu as multiplié : pour partager en parts égales, on divise.'
M_RESTE_VIRGULE = ('Le reste n\'est pas la partie décimale : change-le en dixièmes et continue la'
                   ' division après la virgule.')
M_ENTIER_SEUL = 'Tu t\'es arrêté au quotient entier : il reste quelque chose, continue après la virgule.'
M_DIXIEMES_SEULS = 'Tu t\'es arrêté aux dixièmes : il reste encore quelque chose, continue aux centièmes.'
M_TRONQUE = 'Tu as tronqué : pour arrondir au centième, regarde le chiffre des millièmes.'
M_ARRONDI_DIXIEME = 'Tu as arrondi au dixième : on demande une valeur arrondie au centième.'

M_BOITE_INCOMPLETE = 'La dernière boîte n\'est pas pleine : ne la compte pas.'
M_ECHANGES = 'Tu as échangé le quotient et le reste.'
M_MANQUANTS = 'Tu as compté ce qui manque pour remplir une boîte de plus : on demande ce qui reste.'
M_PLUS_UN_OUBLIE = ('Il reste des élèves après les cars pleins : il faut un car de plus pour les'
                    ' transporter.')
M_RESTE_DONNE = 'Tu as donné le reste : on demande un nombre de cars.'
M_UNITE_DE_TROP = 'Tu as compté une unité de trop : la dernière n\'est pas complète.'
M_COMPLEMENT = 'Tu as compté ce qui manque pour compléter une unité de plus : on demande ce qui reste.'

M_ADDITION = 'Tu as additionné les deux nombres : ici, on multiplie.'
M_ZERO_OUBLIE = 'Tu as oublié un zéro : vérifie l\'ordre de grandeur de ta réponse.'
M_UNE_BOITE = 'Tu as donné ce que contient une seule boîte : on demande le total.'
M_SOUSTRAIT = 'Tu as soustrait : pour partager en parts égales, on divise.'
M_MULTIPLIE_PART = 'Tu as multiplié : la part de chacun est plus petite que la somme partagée.'
M_LONGUEUR_MORCEAU = 'Tu as donné la longueur d\'un morceau : on demande le nombre de morceaux.'
M_SOUSTRAIT_MORCEAU = 'Tu as retiré un seul morceau : cherche combien de fois un morceau tient dans le ruban.'

M_CARTON_INCOMPLET = 'Le dernier carton n\'est pas plein : ne le compte pas.'
M_RESTE_CARTONS = 'Tu as donné le reste : on demande le nombre de cartons pleins.'
M_BARQUE_OUBLIEE = ('Il reste des enfants après les barques pleines : il faut une barque de plus pour'
                    ' qu\'ils traversent tous.')
M_RESTE_BARQUES = 'Tu as donné le reste : on demande un nombre de barques.'
M_QUOTIENT_BILLES = 'Tu as donné le nombre de billes de chaque ami : on demande celles qui restent à Hugo.'
M_MANQUE_BILLES = ('Tu as compté les billes qui manquent pour en donner une de plus à chacun : on demande'
                   ' celles qui restent.')

M_UNE_MOITIE = 'Tu n\'as pris la moitié qu\'une fois : diviser par 4, c\'est prendre la moitié de la moitié.'
M_ZERO_QUOTIENT = 'Tu as oublié un zéro : vérifie l\'ordre de grandeur de ta réponse.'
M_TRONQUE_4 = 'Tu t\'es arrêté au quotient entier : il reste quelque chose, continue après la virgule.'
M_RESTE_VIRGULE_4 = ('Le reste n\'est pas la partie décimale : change-le en dixièmes et continue la'
                     ' division.')

M_PARTIES_SEPAREES = ('Tu as pris la moitié de la partie entière et de la partie décimale séparément :'
                      ' la retenue de la partie entière passe aux dixièmes.')
M_DOUBLE = 'Tu as calculé le double : la moitié est plus petite que le nombre.'
M_RESTE_OUBLIE_MOITIE = 'Tu as oublié la moitié du dernier chiffre : continue la division aux centièmes.'


# ---------------------------------------------------------------------------------------------
# Erreurs prévues : { id8: [(variation, case, [(formule, réponse python, message, étiquette)])] }
# (indices à partir de 0). La réponse python, sous les variables de la spec, fait la spec.
# ---------------------------------------------------------------------------------------------

def e(formule, py, message, label):
    return (formule, py, message, label)


ERREURS = {
    '7f0fbff0': [
        (0, 0, [e('{{a}}', lambda v: v['a'], M_VIRGULE_OUBLIEE, 'Virgule oubliée'),
                e('{{eval:a/100;d}}', lambda v: F(v['a'], 100), M_RANG_TROP, 'Un rang de trop')]),
    ],
    '26aceb03': [
        (0, 0, [e('{{Q}}', lambda v: v['Q'], M_VIRGULE_OUBLIEE, 'Virgule oubliée'),
                e('{{eval:Q/10;d}}', lambda v: F(v['Q'], 10), M_RANG_TROP, 'Virgule décalée'),
                e('{{eval:d*d*Q/100;d}}', lambda v: F(v['d'] ** 2 * v['Q'], 100), M_MULTIPLIE,
                  'Multiplié au lieu de divisé')]),
        (1, 0, [e('{{eval:floor(n/d)+mod(n,d)/10;d}}', lambda v: v['n'] // v['d'] + F(v['n'] % v['d'], 10),
                  M_RESTE_VIRGULE, 'Reste écrit après la virgule'),
                e('{{eval:floor(n/d)}}', lambda v: v['n'] // v['d'], M_ENTIER_SEUL, 'Quotient entier'),
                e('{{eval:floor(10*n/d)/10;d}}', lambda v: F(10 * v['n'] // v['d'], 10), M_DIXIEMES_SEULS,
                  'Arrêtée aux dixièmes')]),
        (2, 0, [e('{{eval:floor(100*n/d)/100;d}}', lambda v: F(100 * v['n'] // v['d'], 100), M_TRONQUE,
                  'Troncature'),
                e('{{eval:round(10*n/d)/10;d}}', lambda v: F(round(F(10 * v['n'], v['d'])), 10),
                  M_ARRONDI_DIXIEME, 'Arrondi au dixième'),
                e('{{eval:floor(n/d)+mod(n,d)/10;d}}', lambda v: v['n'] // v['d'] + F(v['n'] % v['d'], 10),
                  M_RESTE_VIRGULE, 'Reste écrit après la virgule')]),
    ],
    '87cfa41b': [
        (vi, 0, [e('{{eval:n*n*j/10;d}}', lambda v: F(v['n'] ** 2 * v['j'], 10),
                   M_MULTIPLIE, 'Multiplié au lieu de divisé'),
                 e('{{j}}', lambda v: v['j'], M_VIRGULE_OUBLIEE, 'Virgule oubliée'),
                 e('{{eval:j/100;d}}', lambda v: F(v['j'], 100), M_RANG_TROP, 'Un rang de trop')])
        for vi in (0, 2)
    ] + [
        (1, 0, [e('{{eval:n*n*q/10;d}}', lambda v: F(v['n'] ** 2 * v['q'], 10), M_MULTIPLIE,
                  'Multiplié au lieu de divisé'),
                e('{{q}}', lambda v: v['q'], M_VIRGULE_OUBLIEE, 'Virgule oubliée'),
                e('{{eval:q/100;d}}', lambda v: F(v['q'], 100), M_RANG_TROP, 'Un rang de trop')]),
    ],
    '3f4bacc6': [
        (0, 0, [e('{{eval:q+1}}', lambda v: v['q'] + 1, M_BOITE_INCOMPLETE, 'Boîte incomplète comptée'),
                e('{{r}}', lambda v: v['r'], M_ECHANGES, 'Quotient et reste échangés')]),
        (0, 1, [e('{{eval:d-r}}', lambda v: v['d'] - v['r'], M_MANQUANTS, 'Œufs manquants'),
                e('{{q}}', lambda v: v['q'], M_ECHANGES, 'Quotient et reste échangés')]),
        (1, 0, [e('{{q}}', lambda v: v['q'], M_PLUS_UN_OUBLIE, 'Le + 1 oublié'),
                e('{{r}}', lambda v: v['r'], M_RESTE_DONNE, 'Reste donné')]),
        (2, 0, [e('{{r}}', lambda v: v['r'], M_ECHANGES, 'Quotient et reste échangés'),
                e('{{eval:q+1}}', lambda v: v['q'] + 1, M_UNITE_DE_TROP, 'Une unité de trop')]),
        (2, 1, [e('{{q}}', lambda v: v['q'], M_ECHANGES, 'Quotient et reste échangés'),
                e('{{eval:d-r}}', lambda v: v['d'] - v['r'], M_COMPLEMENT,
                  'Complément au lieu du reste')]),
    ],
    'e55366fc': [
        (0, 0, [e('{{eval:g+p}}', lambda v: v['g'] + v['p'], M_ADDITION, 'Additionné'),
                e('{{eval:g*q}}', lambda v: v['g'] * v['q'], M_ZERO_OUBLIE, 'Zéro oublié'),
                e('{{p}}', lambda v: v['p'], M_UNE_BOITE, 'Une seule boîte')]),
        (1, 0, [e('{{eval:g*p-g}}', lambda v: v['g'] * v['p'] - v['g'], M_SOUSTRAIT, 'Soustrait'),
                e('{{q}}', lambda v: v['q'], M_ZERO_OUBLIE, 'Zéro oublié'),
                e('{{eval:g*g*p}}', lambda v: v['g'] ** 2 * v['p'], M_MULTIPLIE_PART, 'Multiplié')]),
        (2, 0, [e('{{p}}', lambda v: v['p'], M_LONGUEUR_MORCEAU, 'Longueur d\'un morceau'),
                e('{{eval:g*p-p}}', lambda v: v['g'] * v['p'] - v['p'], M_SOUSTRAIT_MORCEAU, 'Soustrait')]),
    ],
    'b3771f79': [
        (0, 0, [e('{{eval:q+1}}', lambda v: v['q'] + 1, M_CARTON_INCOMPLET, 'Carton incomplet compté'),
                e('{{r}}', lambda v: v['r'], M_RESTE_CARTONS, 'Reste donné')]),
        (1, 0, [e('{{q}}', lambda v: v['q'], M_BARQUE_OUBLIEE, 'Le + 1 oublié'),
                e('{{r}}', lambda v: v['r'], M_RESTE_BARQUES, 'Reste donné')]),
        (2, 0, [e('{{q}}', lambda v: v['q'], M_QUOTIENT_BILLES, 'Quotient donné'),
                e('{{eval:n-r}}', lambda v: v['n'] - v['r'], M_MANQUE_BILLES, 'Complément au lieu du reste')]),
    ],
    '1f2d5097': [
        (0, 0, [e('{{eval:2*q}}', lambda v: 2 * v['q'], M_UNE_MOITIE, 'Une seule moitié')]),
        (1, 0, [e('{{eval:2*q}}', lambda v: 2 * v['q'], M_UNE_MOITIE, 'Une seule moitié'),
                e('{{k}}', lambda v: v['k'], M_ZERO_QUOTIENT, 'Zéro oublié')]),
        (2, 0, [e('{{q}}', lambda v: v['q'], M_TRONQUE_4, 'Quotient tronqué'),
                e('{{eval:q+r/10;d}}', lambda v: v['q'] + F(v['r'], 10), M_RESTE_VIRGULE_4,
                  'Reste écrit après la virgule')]),
    ],
    '3437286f': [
        (0, 0, [e('{{eval:floor(floor(n/10)/2)+mod(n,10)/20;d}}',
                  lambda v: v['n'] // 10 // 2 + F(v['n'] % 10, 20), M_PARTIES_SEPAREES, 'Parties séparées'),
                e('{{eval:n/5;d}}', lambda v: F(v['n'], 5), M_DOUBLE, 'Double')]),
        (1, 0, [e('{{eval:floor(floor(n/100)/2)+mod(n,100)/200;d}}',
                  lambda v: v['n'] // 100 // 2 + F(v['n'] % 100, 200), M_PARTIES_SEPAREES,
                  'Parties séparées'),
                e('{{eval:n/50;d}}', lambda v: F(v['n'], 50), M_DOUBLE, 'Double')]),
        (2, 0, [e('{{eval:floor(n/2)/10;d}}', lambda v: F(v['n'] // 2, 10), M_RESTE_OUBLIE_MOITIE,
                  'Reste oublié'),
                e('{{eval:floor(floor(n/10)/2)+mod(n,10)/20;d}}',
                  lambda v: v['n'] // 10 // 2 + F(v['n'] % 10, 20), M_PARTIES_SEPAREES, 'Parties séparées'),
                e('{{eval:n/5;d}}', lambda v: F(v['n'], 5), M_DOUBLE, 'Double')]),
    ],
}

# Variables des specs (une par variation) et bonne réponse (python), pour vérifier qu'aucune erreur ne
# tombe sur elle.
VARS = {
    ('7f0fbff0', 0): ({'a': 7, 'b': 9}, lambda v: F(v['a'], 10)),  # 6,3 ÷ 9 = 0,7
    ('26aceb03', 0): ({'d': 3, 'Q': 215}, lambda v: F(v['Q'], 100)),  # 6,45 ÷ 3 = 2,15
    ('26aceb03', 1): ({'sd': 1, 'd': 4, 'n': 9}, lambda v: F(v['n'], v['d'])),  # 9 ÷ 4 = 2,25
    ('26aceb03', 2): ({'sd': 1, 'd': 6, 'n': 73}, lambda v: F(round(F(100 * v['n'], v['d'])), 100)),
    ('87cfa41b', 0): ({'o': 0, 'n': 3, 'j': 25}, lambda v: F(v['j'], 10)),  # 7,50 € ÷ 3
    ('87cfa41b', 1): ({'n': 6, 'q': 7}, lambda v: F(v['q'], 10)),  # 4,2 m ÷ 6
    ('87cfa41b', 2): ({'o': 1, 'n': 4, 'j': 19}, lambda v: F(v['j'], 10)),  # 7,60 € ÷ 4
    ('3f4bacc6', 0): ({'sd': 2, 'd': 12, 'q': 8, 'r': 7}, None),  # 103 œufs
    ('3f4bacc6', 1): ({'sc': 2, 'c': 45, 'q': 5, 'r': 7}, lambda v: v['q'] + 1),  # 232 élèves
    ('3f4bacc6', 2): ({'s': 0, 'd': 7, 'q': 9, 'r': 3}, None),  # 66 jours
    ('e55366fc', 0): ({'g': 7, 'q': 8, 'z': 2}, lambda v: v['g'] * v['p']),
    ('e55366fc', 1): ({'g': 7, 'q': 8, 'z': 2}, lambda v: v['p']),
    ('e55366fc', 2): ({'g': 7, 'q': 8, 'z': 2}, lambda v: v['g']),
    ('b3771f79', 0): ({'n': 8, 'q': 7, 'r': 3}, lambda v: v['q']),
    ('b3771f79', 1): ({'n': 6, 'q': 7, 'r': 4}, lambda v: v['q'] + 1),
    ('b3771f79', 2): ({'n': 5, 'q': 7, 'r': 3}, lambda v: v['r']),
    ('1f2d5097', 0): ({'q': 32}, lambda v: v['q']),
    ('1f2d5097', 1): ({'k': 62}, lambda v: 10 * v['k']),
    ('1f2d5097', 2): ({'q': 4, 'r': 1}, lambda v: v['q'] + F(v['r'], 4)),
    ('3437286f', 0): ({'n': 136}, lambda v: F(v['n'], 20)),
    ('3437286f', 1): ({'n': 122}, lambda v: F(v['n'], 200)),
    ('3437286f', 2): ({'n': 39}, lambda v: F(v['n'], 20)),
}
# Valeurs dérivées dont les formules ont besoin
DERIVEES = {'e55366fc': lambda v: {**v, 'm': 10, 'p': v['q'] * 10},
            '1f2d5097': lambda v: {**v, 'q': v.get('q', 10 * v.get('k', 0))}}
BONNES_PAR_CASE = {('3f4bacc6', 0, 0): lambda v: v['q'], ('3f4bacc6', 0, 1): lambda v: v['r'],
                   ('3f4bacc6', 2, 0): lambda v: v['q'], ('3f4bacc6', 2, 1): lambda v: v['r']}


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers, 'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


os.makedirs(SORTIE, exist_ok=True)
n_err = n_specs = 0
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = copy.deepcopy(json.load(f))
    specs = []
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = [E(f, msg, lab) for f, _, msg, lab in erreurs]
        n_err += len(erreurs)
        variables, bonne = VARS[(id8, vi)]
        v = DERIVEES.get(id8, lambda x: x)(dict(variables))
        bonne = BONNES_PAR_CASE.get((id8, vi, ci), bonne)
        nb_cases = len(m['variations'][vi]['blanks'])
        for _, py, msg, _ in erreurs:
            x = py(v)
            assert F(x) != F(bonne(v)), f'{id8} v{vi + 1} : l\'erreur « {msg} » tombe sur la bonne réponse'
            if nb_cases == 1:
                answers = [fr(x)]
            else:
                # Autre case : sa bonne réponse
                autre = BONNES_PAR_CASE[(id8, vi, 1 - ci)](v)
                answers = [fr(x), fr(autre)] if ci == 0 else [fr(autre), fr(x)]
            specs.append(spec_json(vi, variables, answers, msg))
    m['testSpecs'] = m.get('testSpecs', []) + specs
    n_specs += len(specs)
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles,', n_err, 'erreurs,', n_specs, 'specs écrits dans', SORTIE)
