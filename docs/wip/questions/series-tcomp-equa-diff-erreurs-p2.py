"""Ajoute les erreurs prévues à 5 modèles publiés repris dans les séries du chapitre des équations différentielles
(Tle compl.), partie 2 : 32bb4b83, 2a1413ff, 968f4295, 848e62ff, 3885e298.

Chantier series-tcomp-equa-diff. Phase 0 validée par David le 2026-12-14 (journal, « Erreurs prévues des 15
publiés »). Source : l'instantané de prod `scripts/questions/tcomp-series-equa-diff-publies/` ; sortie :
`scripts/questions/tcomp-series-equa-diff-erreurs/` (même dossier que la partie 1, ids disjoints).

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre.

Messages sans formule, pour qu'ils ne soient pas réécrits à la résolution. Aucune erreur ne vaut la bonne réponse
sur un tirage : une erreur qui pourrait la valoir sur quelques tirages (quotient renversé quand |a| = |b|, division
oubliée quand a = 1, coefficients échangés quand a = k…) prend sur ces tirages-là la valeur d'une erreur écrite avant
elle (gabarit `{{if}}`), qui garde son message ; aucun tirage n'est changé (ni variable, ni condition).

Usage : python3 docs/wip/questions/series-tcomp-equa-diff-erreurs-p2.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tcomp-series-equa-diff-publies'
SORTIE = 'scripts/questions/tcomp-series-equa-diff-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Gabarits (même écriture que les réponses attendues des modèles)
# ---------------------------------------------------------------------------------------------

def lin(c):
    """c·x écrit sans coefficient 1 ; c est une expression des variables."""
    return ('{{if:' + c + '==1|x}}{{if:' + c + '==-1|-x}}{{if:' + c + '!=1 && ' + c + '!=-1|{{eval:' + c +
            '}}x}}')


def signe(m):
    """+m ou −m, rien si m = 0."""
    return '{{if:' + m + '>0|+{{eval:' + m + '}}}}{{if:' + m + '<0|{{eval:' + m + '}}}}'


def terme_exp(k, expo):
    """k·e^{expo} sans coefficient ±1 ; rien si k = 0."""
    return ('{{if:' + k + '==1|e^{' + expo + '}}}{{if:' + k + '==-1|-e^{' + expo + '}}}{{if:' + k + '!=1 && ' + k +
            '!=-1 && ' + k + '!=0|{{eval:' + k + '}}e^{' + expo + '}}}')


def affine_exp(k, expo, m):
    """k·e^{expo} + m ; m seul si k = 0 (m jamais nul ici)."""
    return (terme_exp(k, expo) + '{{if:' + k + '==0|{{eval:' + m + '}}}}{{if:' + k + '!=0 && ' + m + '>0|+{{eval:' +
            m + '}}}}{{if:' + k + '!=0 && ' + m + '<0|{{eval:' + m + '}}}}')


def si(cond, contraire, oui, non):
    """Deux gabarits complémentaires, sans « sinon » imbriqué."""
    return '{{if:' + cond + '|' + oui + '}}{{if:' + contraire + '|' + non + '}}'


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# 32bb4b83 : solution constante
M_SIGNE_C = "La dérivée d'une constante est nulle : a fois c plus b vaut 0, donc c vaut moins b sur a. Vérifie le" \
            ' signe.'
M_RENVERSE_C = 'Le quotient est renversé : on divise le terme constant par le coefficient de y.'
M_DIVISION_C = 'Il reste à diviser par le coefficient de y.'
M_SANS_ISOLER_C = "L'équation n'est pas écrite avec y′ seul à gauche : pour une constante, la dérivée est nulle et il" \
                  ' reste a fois c égal au second membre.'
M_DIVISE_P = "Le coefficient de y′ ne joue aucun rôle : la dérivée d'une constante est nulle, on ne divise pas par lui."
M_P_SUR_A = 'Pour une constante, le membre de gauche est nul : le coefficient de y′ disparaît, on ne divise pas le' \
            ' coefficient de y par lui.'

# 2a1413ff : condition initiale, y′ = ay + b
M_C_Y0 = "La constante C n'est pas la valeur en 0 : en 0, la solution vaut C plus la solution constante. Retire la" \
         ' solution constante.'
M_SIGNE_CONST = 'La solution constante vaut moins b sur a : vérifie son signe.'
M_EXP_SIGNE = "L'exposant est a fois x, avec le signe de a : vérifie le signe de l'exposant."
M_ISOLER = "Isole d'abord y′ : le terme en y passe de l'autre côté et son coefficient change de signe, dans" \
           " l'exposant aussi."

# 968f4295 : condition initiale, y′ = ay
M_AJOUTEE = "La constante multiplie l'exponentielle, elle ne s'ajoute pas."
M_ECHANGES = "Le coefficient de x dans l'exposant vient de l'équation, le facteur devant vient de la condition" \
             ' initiale : ils sont échangés.'
M_NON_DIVISE = "Divise d'abord les deux membres par le coefficient de y′."
M_RENVERSE_P = 'Le quotient est renversé : on divise le coefficient de y par celui de y′.'
M_F1_F0 = "La condition est donnée en 1, pas en 0 : en 1, l'exponentielle ne vaut pas 1."
M_C_SIGNE_F1 = 'C fois e puissance a vaut la valeur donnée, donc C vaut cette valeur fois e puissance moins a :' \
               " vérifie le signe de l'exposant."

# 848e62ff : Euler lu en Python
M_H = 'Chaque pas ajoute h fois la pente, pas la pente seule : multiplie par h.'
M_UN_PAS = "La boucle fait n tours : ici, deux pas d'Euler, pas un seul."
M_PENTE = 'Au second tour, la pente se recalcule avec la nouvelle valeur de y.'

# 3885e298 : dérivée de e puissance kx
M_FACTEUR = "Pour dériver e puissance kx, on multiplie par la dérivée de l'exposant, qui vaut k."
M_SIGNE_K = "La dérivée de l'exposant kx est k, avec son signe."
M_X = "La dérivée de l'exposant kx est k, sans x."

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

AX = lin('a')
MAX = lin('-a')

# 32bb4b83
C1_SIGNE = '{{eval:b/a}}'
C2_SIGNE = '{{eval:-b/a}}'

# 968f4295 v1, v2, v3 : k·e^{ax}
F_K_AX = terme_exp('k', AX)
F_K_MAX = terme_exp('k', MAX)
# Gabarits courts (la limite de 500 caractères d'une erreur prévue) : le modèle a `cleanCoefficients`, qui retire
# les coefficients 1 et −1 des erreurs prévues comme de l'attendu
SIMPLE_K_AX = '{{eval:k}}e^{ {{eval:a}}x}'
SIMPLE_K_MAX = '{{eval:k}}e^{ {{eval:-a}}x}'

ERREURS = {
    '32bb4b83': [
        # y′ = ay + b, c = −b/a
        (0, 0, [E(C1_SIGNE, M_SIGNE_C, 'Signe (b/a)'),
                E(si('a*a==b*b', 'a*a!=b*b', C1_SIGNE, '{{eval:-a/b}}'), M_RENVERSE_C, 'Quotient renversé'),
                E(si('a==1', 'a!=1', C1_SIGNE, '{{eval:-b}}'), M_DIVISION_C, 'Division oubliée')]),
        # y′ + ay = b, c = b/a
        (1, 0, [E(C2_SIGNE, M_SANS_ISOLER_C, '−b/a sans isoler y′'),
                E(si('a*a==b*b', 'a*a!=b*b', C2_SIGNE, '{{eval:a/b}}'), M_RENVERSE_C, 'Quotient renversé'),
                E(si('a==1', 'a!=1', C2_SIGNE, '{{eval:b}}'), M_DIVISION_C, 'Division oubliée')]),
        # py′ = ay + b, c = −b/a
        (2, 0, [E('{{eval:-b/(a*p)}}', M_DIVISE_P, 'Divisé par p'),
                E(C1_SIGNE, M_SIGNE_C, 'Signe (b/a)'),
                E('{{eval:-p*b/a}}', M_P_SUR_A, 'a divisé par p')]),
    ],
    '2a1413ff': [
        # y′ = ay + b, b = −am : f = (y0 − m)e^{ax} + m
        (0, 0, [E(affine_exp('y0', AX, 'm'), M_C_Y0, 'C = f(0)'),
                E(affine_exp('y0+m', AX, '-m'), M_SIGNE_CONST, 'Signe de la solution constante'),
                E(affine_exp('y0-m', MAX, 'm'), M_EXP_SIGNE, 'e^(−ax)')]),
        # y′ + ay = b, b = am : f = (y0 − m)e^{−ax} + m
        (1, 0, [E(affine_exp('y0-m', AX, 'm'), M_ISOLER, 'Signe de a non changé'),
                E(affine_exp('y0', MAX, 'm'), M_C_Y0, 'C = f(0)'),
                E(affine_exp('y0+m', MAX, '-m'), M_SANS_ISOLER_C, '−b/a sans isoler y′')]),
        # y′ = ay + b, a = ±2, b impair : f = (y0 + b/a)e^{ax} − b/a
        (2, 0, [E(affine_exp('y0', AX, '-b/a'), M_C_Y0, 'C = f(0)'),
                E(affine_exp('y0-b/a', AX, 'b/a'), M_SIGNE_CONST, 'Signe de la solution constante'),
                E(affine_exp('y0+b/a', MAX, '-b/a'), M_EXP_SIGNE, 'e^(−ax)')]),
    ],
    '968f4295': [
        # y′ = ay, f(0) = k : f = k e^{ax}
        (0, 0, [E(F_K_MAX, M_EXP_SIGNE, 'e^(−ax)'),
                E('e^{' + AX + '}{{if:k>0|+{{eval:k}}}}{{if:k<0|{{eval:k}}}}', M_AJOUTEE, 'Constante ajoutée'),
                E(si('a==k', 'a!=k', SIMPLE_K_MAX, '{{eval:a}}e^{ {{eval:k}}x}'), M_ECHANGES, 'a et C échangés')]),
        # y′ + ay = 0, f(0) = k : f = k e^{−ax}
        (1, 0, [E(F_K_AX, M_ISOLER, 'Signe de a non changé'),
                E('e^{' + MAX + '}{{if:k>0|+{{eval:k}}}}{{if:k<0|{{eval:k}}}}', M_AJOUTEE, 'Constante ajoutée'),
                E(si('a==-k', 'a!=-k', SIMPLE_K_AX, '{{eval:-a}}e^{ {{eval:k}}x}'), M_ECHANGES, 'a et C échangés')]),
        # py′ = (pa)y, f(0) = k : f = k e^{ax}
        (2, 0, [E(terme_exp('k', lin('p*a')), M_NON_DIVISE, 'Non divisé par p'),
                E(si('a*a==1', 'a*a!=1', '{{eval:k}}e^{ {{eval:p*a}}x}', '{{eval:k}}e^{ {{eval:1/a}}x}'), M_RENVERSE_P,
                  'Quotient renversé'),
                E('e^{' + AX + '}{{if:k>0|+{{eval:k}}}}{{if:k<0|{{eval:k}}}}', M_AJOUTEE, 'Constante ajoutée')]),
        # y′ = ay, f(1) = k : f = k e^{ax − a}
        (3, 0, [E(F_K_AX, M_F1_F0, 'f(1) traité comme f(0)'),
                E(terme_exp('k', AX + signe('a')), M_C_SIGNE_F1, 'C = k e^a'),
                E(terme_exp('k', MAX + signe('a')), M_EXP_SIGNE, 'e^(−ax)')]),
    ],
    '848e62ff': [
        # Deux pas d'Euler, h = 0,5
        (0, 0, [E('{{eval:(1+a)*(y0+a*y0+b)+b;d}}', M_H, 'h oublié'),
                E('{{eval:y1;d}}', M_UN_PAS, 'Un pas de moins'),
                E('{{eval:y0+(a*y0+b);d}}', M_PENTE, 'Pente non recalculée')]),
    ],
    '3885e298': [
        (0, 0, [E('1', M_FACTEUR, 'Facteur oublié'), E('{{eval:-a}}', M_SIGNE_K, 'Signe'),
                E('{{a}}x', M_X, 'kx au lieu de k')]),
    ],
}

# Specs : id8 → [(variation, variables, réponses, message)]
V2A = {'a': 2, 'm': 3, 'y0': 5}      # y′ = 2y − 6, f(0) = 5 → 2e^{2x} + 3
V2B = {'a': 2, 'm': 3, 'y0': 1}      # y′ + 2y = 6, f(0) = 1 → −2e^{−2x} + 3
V2C = {'a': 2, 'b': 3, 'y0': 1}      # y′ = 2y + 3, f(0) = 1 → 5/2 e^{2x} − 3/2
V8 = {'a': 1, 'b': 1, 'y0': 4, 'y1': 6.5, 'y2': 10.25}   # 4 → 6,5 → 10,25
SPECS = {
    '32bb4b83': [
        (0, {'a': 2, 'b': -6}, ['-3'], M_SIGNE_C),
        (0, {'a': 2, 'b': -6}, ['\\frac{1}{3}'], M_RENVERSE_C),
        (0, {'a': 2, 'b': -6}, ['6'], M_DIVISION_C),
        (1, {'a': 2, 'b': 8}, ['-4'], M_SANS_ISOLER_C),
        (1, {'a': 2, 'b': 8}, ['\\frac{1}{4}'], M_RENVERSE_C),
        (1, {'a': 2, 'b': 8}, ['8'], M_DIVISION_C),
        (2, {'a': 2, 'b': -8, 'p': 3}, ['\\frac{4}{3}'], M_DIVISE_P),
        (2, {'a': 2, 'b': -8, 'p': 3}, ['-4'], M_SIGNE_C),
        (2, {'a': 2, 'b': -8, 'p': 3}, ['12'], M_P_SUR_A),
    ],
    '2a1413ff': [
        (0, V2A, ['5e^{2x}+3'], M_C_Y0),
        (0, V2A, ['8e^{2x}-3'], M_SIGNE_CONST),
        (0, V2A, ['2e^{-2x}+3'], M_EXP_SIGNE),
        (1, V2B, ['-2e^{2x}+3'], M_ISOLER),
        (1, V2B, ['e^{-2x}+3'], M_C_Y0),
        (1, V2B, ['4e^{-2x}-3'], M_SANS_ISOLER_C),
        (2, V2C, ['e^{2x}-\\frac{3}{2}'], M_C_Y0),
        (2, V2C, ['-\\frac{1}{2}e^{2x}+\\frac{3}{2}'], M_SIGNE_CONST),
        (2, V2C, ['\\frac{5}{2}e^{-2x}-\\frac{3}{2}'], M_EXP_SIGNE),
    ],
    '968f4295': [
        (0, {'a': 3, 'k': 2}, ['2e^{-3x}'], M_EXP_SIGNE),
        (0, {'a': 3, 'k': 2}, ['e^{3x}+2'], M_AJOUTEE),
        (0, {'a': 3, 'k': 2}, ['3e^{2x}'], M_ECHANGES),
        (1, {'a': 2, 'k': 3}, ['3e^{2x}'], M_ISOLER),
        (1, {'a': 2, 'k': 3}, ['e^{-2x}+3'], M_AJOUTEE),
        (1, {'a': 2, 'k': 3}, ['-2e^{3x}'], M_ECHANGES),
        (2, {'a': 3, 'k': 4, 'p': 2}, ['4e^{6x}'], M_NON_DIVISE),
        (2, {'a': 3, 'k': 4, 'p': 2}, ['4e^{\\frac{1}{3}x}'], M_RENVERSE_P),
        (2, {'a': 3, 'k': 4, 'p': 2}, ['e^{3x}+4'], M_AJOUTEE),
        (3, {'a': 2, 'k': 3}, ['3e^{2x}'], M_F1_F0),
        (3, {'a': 2, 'k': 3}, ['3e^{2x+2}'], M_C_SIGNE_F1),
        (3, {'a': 2, 'k': 3}, ['3e^{-2x+2}'], M_EXP_SIGNE),
    ],
    '848e62ff': [
        (0, V8, ['19'], M_H),
        (0, V8, ['6.5'], M_UN_PAS),
        (0, V8, ['9'], M_PENTE),
    ],
    '3885e298': [
        (0, {'a': -3}, ['1'], M_FACTEUR),
        (0, {'a': -3}, ['3'], M_SIGNE_K),
        (0, {'a': -3}, ['-3x'], M_X),
    ],
}


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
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
print(len(ERREURS), 'modèles écrits dans', SORTIE)
