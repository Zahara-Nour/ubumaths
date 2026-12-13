"""Ajoute les erreurs prévues à 6 modèles publiés de 2de repris dans les séries du chapitre géométrie repérée (1re spé).

Chantier series-1spe-geometrie-reperee (lot 3 : -p1, -p2, -p3 écrivent dans le même dossier de sortie, chacun ses
modèles). Pistes validées par David. Source : l'instantané de prod
`scripts/questions/1spe-series-geometrie-reperee-publies/` ; sortie : `scripts/questions/1spe-series-geometrie-reperee-erreurs/`.

Seuls changent : `expectedErrors` des cases sans erreur prévue et les `testSpecs` (une spec `incorrect` par erreur,
avec son message, ajoutée à la fin). Rien d'autre. Messages sans formule, pour qu'ils ne soient pas réécrits.

Règle suivie : aucune erreur prévue qui puisse valoir la bonne réponse sur un tirage permis par les variables et
les conditions. Écarts à la liste des pistes, pour cette raison :
- 36c21f21 v1 : (b ; −a) est toujours colinéaire à (−b ; a), donc jugé juste → remplacé par (b ; a) (signe oublié)
  et (a ; −b) (coordonnées échangées). v2 : (1 ; p) vaut la bonne réponse quand p = m → remplacé par (1 ; −m) ;
  (1 ; p) est gardé en v3, où la pente n'est jamais entière.
- d8a958ba v1 : « c opposé » vaut la bonne réponse quand c = 0 (A sur une droite passant par O) → remplacé par une
  erreur de signe sur un seul terme de c (−u2·xA − u1·yA, jamais égal à c car u1·yA ≠ 0).
- 7c0f1c1a v2 : « c opposé » (nul quand a·xM + b·yM = 0) et « coordonnées échangées » (a = b ou xM = yM) écartées →
  erreur de signe sur le terme en x, sur le terme en y, terme en y oublié. v3 : « coordonnées échangées »
  (x − my + p = 0) vaut la bonne droite pour m = 1 → remplacé par « ordonnée à l'origine oubliée ».
- 718b7183 : x0 ≠ 0 en v1 (p1 ≠ p2 l'impose). « Coordonnées échangées » écartée (x0 = y0 possible). En v1 et v3,
  la case x n'a qu'une erreur sûre (signe) : x non divisé (m1 − m2 = 1), x = p (p = x0)… tombent juste. En v3, la
  case y n'en a que deux (p oublié vaut juste si p = 0, pente oubliée si m = 1).
- 59f818c4 : v1 et v3, « demi-différence » (juste si xA = 0) et « somme non divisée » (juste si la somme est nulle)
  écartées → symétrique d'un point par rapport à l'autre, dans les deux sens. v2 : « moitié de xI » écartée
  (juste si xA = 1,5·xI) → B = (A + I)/2 et symétrique de I par rapport à A.
- 576e8aed : écarts pris en valeur absolue (√(Δx + Δy) d'écarts signés peut être négatif).

Usage : python3 docs/wip/questions/series-1spe-geometrie-reperee-erreurs-p3.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/1spe-series-geometrie-reperee-publies'
SORTIE = 'scripts/questions/1spe-series-geometrie-reperee-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# Vecteur directeur lu sur une équation
M_NORMAL = ('Tu as recopié les coefficients de x et de y : ce vecteur est orthogonal à la droite. Échange-les et'
            ' change le signe du premier.')
M_SIGNE_B = 'Tu as oublié un signe : la première coordonnée est l\'opposé du coefficient de y.'
M_ECHANGE_COEFS = ('Tu as échangé les coordonnées : la première est l\'opposé du coefficient de y, la seconde le'
                   ' coefficient de x.')
M_PENTE_ECHANGEE = 'Tu as échangé les coordonnées : quand x augmente de 1, y varie de la pente.'
M_NORMAL_REDUITE = 'Ce vecteur est orthogonal à la droite : quand x augmente de 1, y varie de la pente.'
M_SIGNE_PENTE = 'Erreur de signe : quand x augmente de 1, y varie de la pente, avec son signe.'
M_FRACTION_INVERSEE = 'Tu as inversé la fraction : quand x augmente du dénominateur, y varie du numérateur.'
M_DENOM_PENTE = 'Tu as oublié le dénominateur de la pente : quand x augmente de 1, y varie de toute la fraction.'
M_ORDONNEE_PENTE = 'Tu as pris l\'ordonnée à l\'origine : c\'est la pente qui donne la direction de la droite.'

# Équation par un point et un vecteur directeur
M_U_NORMAL = ('Tu as pris les coordonnées du vecteur directeur comme coefficients de x et de y : il serait'
              ' orthogonal à la droite. Écris que AM et ce vecteur sont colinéaires.')
M_C_SIGNE = 'Erreur de signe sur la constante : vérifie que les coordonnées de A vérifient ton équation.'
M_SIGNE_COEF_Y = 'Erreur de signe sur le coefficient de y : écris que le déterminant de AM et du vecteur est nul.'
M_ECHANGE_U = ('Tu as échangé les coordonnées du vecteur directeur : écris que le déterminant de AM et du vecteur'
               ' est nul.')
M_VERTICALE = ('Le vecteur directeur est vertical : la droite est parallèle à l\'axe des ordonnées, tous ses points'
               ' ont la même abscisse.')
M_SIGNE_XA = 'Erreur de signe : tous les points de la droite ont l\'abscisse de A.'

# Équation cartésienne
M_SIGNE_PRODUIT = 'Erreur de signe dans un des produits : remplace x et y par les coordonnées de M, puis isole c.'
M_TERME_Y_OUBLIE = 'Tu as oublié le terme en y : remplace x et y par les coordonnées de M.'
M_Y_SIGNE = 'En passant y dans l\'autre membre, il change de signe.'
M_P_SIGNE = 'Erreur de signe sur la constante : seul y change de membre, la constante garde son signe.'
M_P_OUBLIE = 'Tu as oublié l\'ordonnée à l\'origine : tous les termes passent dans le même membre.'
M_DENOM = 'Tu as oublié le dénominateur : multiplie les deux membres par le dénominateur pour chasser la fraction.'
M_P_NON_MULT = 'Tu n\'as pas multiplié tous les termes : la constante aussi est multipliée par le dénominateur.'

# Point d'intersection
M_X_SIGNE = 'Erreur de signe sur x : en passant un terme dans l\'autre membre, il change de signe.'
M_X_SIGNE_VERTICALE = 'Erreur de signe : tous les points de d ont l\'abscisse donnée par son équation.'
M_NON_DIVISE = 'Tu as oublié de diviser : isole x en divisant par son coefficient.'
M_DIVISE_ENVERS = 'Tu as divisé à l\'envers : divise le second membre par le coefficient de x.'
M_MELANGE = 'Tu as mélangé les deux droites : calcule y avec la pente et l\'ordonnée à l\'origine d\'une même droite.'
M_Y_X_OPPOSE = 'Tu as remplacé x par son opposé : remplace x par l\'abscisse trouvée, entre parenthèses.'
M_Y_TERME_X = 'Tu as oublié le terme en x : remplace x par l\'abscisse de I dans l\'équation de la droite.'

# Milieu
M_SYMETRIQUE = ('Tu as calculé le symétrique d\'un point par rapport à l\'autre : le milieu a pour coordonnées les'
                ' moyennes de celles des deux points.')
M_A_PLUS_I = ('Tu as calculé le milieu de A et de I : ici, c\'est I le milieu, cherche le point B dont la moyenne'
              ' avec A donne I.')
M_SYMETRIQUE_I = ('Tu as calculé le symétrique de I par rapport à A : c\'est B le symétrique de A par rapport'
                  ' à I.')

# Distance
M_AB2 = 'Tu as calculé le carré de la distance : prends sa racine carrée.'
M_SANS_CARRES = ('Tu as additionné les écarts : élève chaque différence au carré, additionne, puis prends la racine'
                 ' carrée.')
M_RACINE_SANS_CARRES = 'Élève chaque différence au carré avant d\'additionner sous la racine.'


# ---------------------------------------------------------------------------------------------
# Erreurs prévues : { id8: [(variation, case, [erreurs])] } (indices à partir de 0)
# ---------------------------------------------------------------------------------------------

ERREURS = {
    # Vecteur directeur d'une droite donnée par une équation (vecteur, colinéaire)
    '36c21f21': [
        (0, 0, [E('({{a}};{{b}})', M_NORMAL, 'Vecteur normal (a ; b)'),
                E('({{b}};{{a}})', M_SIGNE_B, 'Signe de −b oublié'),
                E('({{a}};{{eval:-(b)}})', M_ECHANGE_COEFS, 'Coordonnées échangées')]),
        (1, 0, [E('({{m}};1)', M_PENTE_ECHANGEE, '(m ; 1)'),
                E('({{m}};-1)', M_NORMAL_REDUITE, 'Vecteur normal (m ; −1)'),
                E('(1;{{eval:-(m)}})', M_SIGNE_PENTE, 'Signe de la pente')]),
        (2, 0, [E('({{n}};{{q}})', M_FRACTION_INVERSEE, 'Fraction inversée'),
                E('(1;{{n}})', M_DENOM_PENTE, 'Dénominateur oublié'),
                E('(1;{{p}})', M_ORDONNEE_PENTE, 'Ordonnée à l\'origine (1 ; p)')]),
    ],
    # Équation d'une droite par un point et un vecteur directeur
    'd8a958ba': [
        (0, 0, [E('{{u1}}x{{u2;+}}y{{eval:-(u1)*(xa)-(u2)*(ya);+}}=0', M_U_NORMAL, 'Vecteur directeur pris comme normal'),
                E('{{u2}}x{{eval:-(u1);+}}y{{eval:-(u2)*(xa)-(u1)*(ya);+}}=0', M_C_SIGNE, 'Signe de c'),
                E('{{u2}}x{{u1;+}}y{{eval:-(u2)*(xa)-(u1)*(ya);+}}=0', M_SIGNE_COEF_Y, 'Signe du coefficient de y'),
                E('{{u1}}x{{eval:-(u2);+}}y{{eval:(u2)*(ya)-(u1)*(xa);+}}=0', M_ECHANGE_U,
                  'Coordonnées du vecteur échangées')]),
        (1, 0, [E('y={{xa}}', M_VERTICALE, 'y = xA'),
                E('y={{ya}}', M_VERTICALE, 'Droite horizontale y = yA'),
                E('x={{eval:-(xa)}}', M_SIGNE_XA, 'Signe de xA')]),
    ],
    # Équation cartésienne d'une droite (v2 : c ; v3, v4 : forme cartésienne)
    '7c0f1c1a': [
        (1, 0, [E('{{eval:(a)*(xm)-(b)*(ym)}}', M_SIGNE_PRODUIT, 'Signe du terme en x'),
                E('{{eval:-(a)*(xm)+(b)*(ym)}}', M_SIGNE_PRODUIT, 'Signe du terme en y'),
                E('{{eval:-(a)*(xm)}}', M_TERME_Y_OUBLIE, 'Terme en y oublié')]),
        (2, 0, [E('{{m}}x+y{{p;+}}=0', M_Y_SIGNE, 'mx + y + p = 0'),
                E('{{m}}x-y{{eval:-(p);+}}=0', M_P_SIGNE, 'Constante de signe opposé'),
                E('{{m}}x-y=0', M_P_OUBLIE, 'Ordonnée à l\'origine oubliée')]),
        (3, 0, [E('{{n}}x-y{{p;+}}=0', M_DENOM, 'Dénominateur oublié'),
                E('{{n}}x{{eval:-(q);+}}y{{p;+}}=0', M_P_NON_MULT, 'Constante non multipliée'),
                E('{{n}}x{{eval:-(q);+}}y{{eval:-(q)*(p);+}}=0', M_P_SIGNE, 'Constante de signe opposé'),
                E('{{n}}x{{q;+}}y{{eval:(q)*(p);+}}=0', M_Y_SIGNE, 'Signe de y')]),
    ],
    # Point d'intersection de deux droites (cases x et y)
    '718b7183': [
        (0, 0, [E('{{eval:-(x0)}}', M_X_SIGNE, 'Signe de x')]),
        (0, 1, [E('{{eval:(m2)*(x0)+(p1)}}', M_MELANGE, 'Pente de l\'autre droite'),
                E('{{eval:(m1)*(x0)+(p2)}}', M_MELANGE, 'Ordonnée à l\'origine de l\'autre droite'),
                E('{{eval:-(m1)*(x0)+(p1)}}', M_Y_X_OPPOSE, 'Calculé avec l\'opposé de x')]),
        (1, 0, [E('{{eval:-((p2)-(p1))/((m1)-(m2))}}', M_X_SIGNE, 'Signe de x'),
                E('{{eval:(p2)-(p1)}}', M_NON_DIVISE, 'Pas divisé par le coefficient de x'),
                E('{{eval:((m1)-(m2))/((p2)-(p1))}}', M_DIVISE_ENVERS, 'Division à l\'envers')]),
        (1, 1, [E('{{eval:(m2)*((p2)-(p1))/((m1)-(m2))+(p1)}}', M_MELANGE, 'Pente de l\'autre droite'),
                E('{{eval:(m1)*((p2)-(p1))/((m1)-(m2))+(p2)}}', M_MELANGE, 'Ordonnée à l\'origine de l\'autre droite'),
                E('{{eval:-(m1)*((p2)-(p1))/((m1)-(m2))+(p1)}}', M_Y_X_OPPOSE, 'Calculé avec l\'opposé de x')]),
        (2, 0, [E('{{eval:-(x0)}}', M_X_SIGNE_VERTICALE, 'Signe de x')]),
        (2, 1, [E('{{eval:-(m)*(x0)+(p)}}', M_Y_X_OPPOSE, 'Calculé avec l\'opposé de x'),
                E('{{p}}', M_Y_TERME_X, 'Terme en x oublié')]),
    ],
    # Coordonnées du milieu d'un segment (v1 à v3 ; v4 en a déjà)
    '59f818c4': [
        (0, 0, [E('{{eval:2*(bx)-(ax)}}', M_SYMETRIQUE, 'Symétrique de A par rapport à B'),
                E('{{eval:2*(ax)-(bx)}}', M_SYMETRIQUE, 'Symétrique de B par rapport à A')]),
        (0, 1, [E('{{eval:2*(by)-(ay)}}', M_SYMETRIQUE, 'Symétrique de A par rapport à B'),
                E('{{eval:2*(ay)-(by)}}', M_SYMETRIQUE, 'Symétrique de B par rapport à A')]),
        (1, 0, [E('{{eval:((ax)+(ix))/2}}', M_A_PLUS_I, 'B = (A + I)/2'),
                E('{{eval:2*(ax)-(ix)}}', M_SYMETRIQUE_I, 'Symétrique de I par rapport à A')]),
        (1, 1, [E('{{eval:((ay)+(iy))/2}}', M_A_PLUS_I, 'B = (A + I)/2'),
                E('{{eval:2*(ay)-(iy)}}', M_SYMETRIQUE_I, 'Symétrique de I par rapport à A')]),
        (2, 0, [E('{{eval:2*(cx)-(ax)}}', M_SYMETRIQUE, 'Symétrique de A par rapport à C'),
                E('{{eval:2*(ax)-(cx)}}', M_SYMETRIQUE, 'Symétrique de C par rapport à A')]),
        (2, 1, [E('{{eval:2*(cy)-(ay)}}', M_SYMETRIQUE, 'Symétrique de A par rapport à C'),
                E('{{eval:2*(ay)-(cy)}}', M_SYMETRIQUE, 'Symétrique de C par rapport à A')]),
    ],
    # Distance entre deux points (v1 : entière ; v2 : racine)
    '576e8aed': [
        (0, 0, [E('{{c}}', M_AB2, 'AB² sans racine'),
                E('{{eval:(x)+(y)}}', M_SANS_CARRES, 'Écarts additionnés'),
                E('\\sqrt{ {{eval:(x)+(y)}} }', M_RACINE_SANS_CARRES, '√(Δx + Δy)')]),
        (1, 0, [E('{{c}}', M_AB2, 'AB² sans racine'),
                E('{{eval:(x)+(y)}}', M_SANS_CARRES, 'Écarts additionnés'),
                E('\\sqrt{ {{eval:(x)+(y)}} }', M_RACINE_SANS_CARRES, '√(Δx + Δy)')]),
    ],
}


# ---------------------------------------------------------------------------------------------
# Specs : une par erreur prévue (variables fixées, réponses concrètes)
# ---------------------------------------------------------------------------------------------

def S(vi, variables, answers, message):
    return (vi, variables, answers, message)


V_36_1 = {'a': 2, 'b': -3, 'c': 5}             # (3 ; 2)
V_36_2 = {'m': 3, 'p': -2}                     # (1 ; 3)
V_36_3 = {'q': 3, 'n': 2, 'p': 4}              # (3 ; 2)
V_D8_1 = {'xa': 2, 'ya': -1, 'u1': 3, 'u2': 2}  # 2x − 3y − 7 = 0
V_D8_2 = {'xa': 3, 'ya': -2, 'u2': 4}          # x = 3
V_7C_2 = {'a': 2, 'b': -3, 'xm': 3, 'ym': 4}   # c = 6
V_7C_3 = {'m': 2, 'p': -3}                     # 2x − y − 3 = 0
V_7C_4 = {'q': 3, 'n': 2, 'p': 4}              # 2x − 3y + 12 = 0
V_71_1 = {'x0': 2, 'y0': -1, 'm1': 3, 'm2': -2}  # I(2 ; −1), p1 = −7, p2 = 3
V_71_2 = {'m1': 3, 'm2': 1, 'p1': -2, 'p2': 3}   # I(5/2 ; 11/2)
V_71_3 = {'x0': 2, 'm': 3, 'p': -1}              # I(2 ; 5)
V_59_1 = {'ax': 3, 'ay': -1, 'bx': -2, 'by': 5}  # I(0,5 ; 2)
V_59_2 = {'ax': 3, 'ay': -1, 'ix': 1, 'iy': 2}   # B(−1 ; 5)
V_59_3 = {'ax': 1, 'ay': -3, 'cx': 5, 'cy': 2}   # O'(3 ; −0,5)
V_57_1 = {'t': 0, 'x': 3, 'y': 4, 'c': 25, 'r': 5, 'ax': 1, 'ay': 2, 'sx': 1, 'sy': -1}  # 5
V_57_2 = {'t': 2, 'x': 2, 'y': 5, 'c': 29, 'ax': 1, 'ay': 2, 'sx': 1, 'sy': 1}           # √29

SPECS = {
    '36c21f21': [
        S(0, V_36_1, ['(2;-3)'], M_NORMAL), S(0, V_36_1, ['(-3;2)'], M_SIGNE_B), S(0, V_36_1, ['(2;3)'], M_ECHANGE_COEFS),
        S(1, V_36_2, ['(3;1)'], M_PENTE_ECHANGEE), S(1, V_36_2, ['(3;-1)'], M_NORMAL_REDUITE),
        S(1, V_36_2, ['(1;-3)'], M_SIGNE_PENTE),
        S(2, V_36_3, ['(2;3)'], M_FRACTION_INVERSEE), S(2, V_36_3, ['(1;2)'], M_DENOM_PENTE),
        S(2, V_36_3, ['(1;4)'], M_ORDONNEE_PENTE),
    ],
    'd8a958ba': [
        S(0, V_D8_1, ['3x+2y-4=0'], M_U_NORMAL), S(0, V_D8_1, ['2x-3y-1=0'], M_C_SIGNE),
        S(0, V_D8_1, ['2x+3y-1=0'], M_SIGNE_COEF_Y), S(0, V_D8_1, ['3x-2y-8=0'], M_ECHANGE_U),
        S(1, V_D8_2, ['y=3'], M_VERTICALE), S(1, V_D8_2, ['y=-2'], M_VERTICALE), S(1, V_D8_2, ['x=-3'], M_SIGNE_XA),
    ],
    '7c0f1c1a': [
        S(1, V_7C_2, ['18'], M_SIGNE_PRODUIT), S(1, V_7C_2, ['-18'], M_SIGNE_PRODUIT),
        S(1, V_7C_2, ['-6'], M_TERME_Y_OUBLIE),
        S(2, V_7C_3, ['2x+y-3=0'], M_Y_SIGNE), S(2, V_7C_3, ['2x-y+3=0'], M_P_SIGNE), S(2, V_7C_3, ['2x-y=0'], M_P_OUBLIE),
        S(3, V_7C_4, ['2x-y+4=0'], M_DENOM), S(3, V_7C_4, ['2x-3y+4=0'], M_P_NON_MULT),
        S(3, V_7C_4, ['2x-3y-12=0'], M_P_SIGNE), S(3, V_7C_4, ['2x+3y+12=0'], M_Y_SIGNE),
    ],
    '718b7183': [
        S(0, V_71_1, ['-2', '-1'], M_X_SIGNE),
        S(0, V_71_1, ['2', '-11'], M_MELANGE), S(0, V_71_1, ['2', '9'], M_MELANGE), S(0, V_71_1, ['2', '-13'], M_Y_X_OPPOSE),
        S(1, V_71_2, ['-\\frac{5}{2}', '\\frac{11}{2}'], M_X_SIGNE),
        S(1, V_71_2, ['5', '\\frac{11}{2}'], M_NON_DIVISE),
        S(1, V_71_2, ['\\frac{2}{5}', '\\frac{11}{2}'], M_DIVISE_ENVERS),
        S(1, V_71_2, ['\\frac{5}{2}', '\\frac{1}{2}'], M_MELANGE),
        S(1, V_71_2, ['\\frac{5}{2}', '\\frac{21}{2}'], M_MELANGE),
        S(1, V_71_2, ['\\frac{5}{2}', '-\\frac{19}{2}'], M_Y_X_OPPOSE),
        S(2, V_71_3, ['-2', '5'], M_X_SIGNE_VERTICALE),
        S(2, V_71_3, ['2', '-7'], M_Y_X_OPPOSE), S(2, V_71_3, ['2', '-1'], M_Y_TERME_X),
    ],
    '59f818c4': [
        S(0, V_59_1, ['-7', '2'], M_SYMETRIQUE), S(0, V_59_1, ['8', '2'], M_SYMETRIQUE),
        S(0, V_59_1, ['0,5', '11'], M_SYMETRIQUE), S(0, V_59_1, ['0,5', '-7'], M_SYMETRIQUE),
        S(1, V_59_2, ['2', '5'], M_A_PLUS_I), S(1, V_59_2, ['5', '5'], M_SYMETRIQUE_I),
        S(1, V_59_2, ['-1', '0,5'], M_A_PLUS_I), S(1, V_59_2, ['-1', '-4'], M_SYMETRIQUE_I),
        S(2, V_59_3, ['9', '-0,5'], M_SYMETRIQUE), S(2, V_59_3, ['-3', '-0,5'], M_SYMETRIQUE),
        S(2, V_59_3, ['3', '7'], M_SYMETRIQUE), S(2, V_59_3, ['3', '-8'], M_SYMETRIQUE),
    ],
    '576e8aed': [
        S(0, V_57_1, ['25'], M_AB2), S(0, V_57_1, ['7'], M_SANS_CARRES), S(0, V_57_1, ['\\sqrt{7}'], M_RACINE_SANS_CARRES),
        S(1, V_57_2, ['29'], M_AB2), S(1, V_57_2, ['7'], M_SANS_CARRES), S(1, V_57_2, ['\\sqrt{7}'], M_RACINE_SANS_CARRES),
    ],
}


def spec_json(id8, vi, variables, answers, message):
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
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(id8, *s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
