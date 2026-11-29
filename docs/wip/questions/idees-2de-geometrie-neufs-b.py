"""Écrit une partie des modèles neufs du chantier idees-2de-geometrie (N4, N5 et les deux modèles
de Q2) dans scripts/questions/idees-2de-geometrie-neufs/.

Phase 0 validée par David (journal docs/wip/idees-2de-geometrie-progress.md, fiches N4, N5,
question Q2 ; réponse du 2026-11-29 : « Je te suis », Q2 : oui, deux modèles sans point) :
- N4 « Point d'intersection de deux droites lu sur un graphique » (2-319, nœud Géométrie >
  Géométrie repérée > intersection de deux droites) : (a) point à coordonnées entières dans la
  fenêtre, lu ; (b) point dans la fenêtre à coordonnées demi-entières : équations réduites lues
  (cases), puis calcul ; (c) point HORS de la fenêtre : équations lues, puis calcul.
- N5 « Tracer une droite par un point et sa pente » (2-313, nœud Fonctions > Fonctions affines >
  coefficient directeur et ordonnée à l'origine) : geste `tracer:` (deux points posés) ;
  (a) pente entière, (b) pente p/q, q ∈ {2 ; 3}.
- Q2 « Résoudre un système de deux équations » et « Problème à deux inconnues » : HORS programme
  de Seconde. Les bornes de 2de (docs/systeme/programmes/bornes/lycee/2de.md, l. 23) disent
  « aucun système général (seulement l'intersection de deux droites données par leur équation
  réduite) » : rangés SANS point (`"point": null`), comme les autres idées hors programme de
  Seconde (décision du 2026-11-20), au nœud Matrices > Systèmes linéaires > résolution.

Ni theme, ni domain, ni subdomain, ni id : create-questions --publier écrit l'id. `level`
provisoire (1 et 2), à recaler sur les niveaux libres des nœuds en prod avant la publication.
⚠️ Le dossier reçoit aussi les fichiers d'une autre session (N1 à N3) : ce script n'écrit que
les siens et n'en supprime aucun.

Règles suivies (couvrir-un-niveau.md § 5) : erreurs prévues sur les cases d'écriture ordinaire
seulement (pas sur le geste de N5), chacune avec sa spec `incorrect` qui nomme son message ; un
coup de pouce par variation, sans la réponse ; la consigne dit la forme exigée (« équation
réduite »). Trois erreurs par case quand l'erreur est réelle ; deux sinon (on n'invente pas).

Hasard construit (pièges) :
- Deux erreurs prévues d'une même case ne doivent JAMAIS avoir la même valeur sur un tirage (le
  rejeu attendrait l'un des messages et verrait l'autre) : chaque variation porte les conditions
  qui les séparent (ex. N4 (a) : |a − b| ⩾ 2, sinon « coordonnées inversées » et « lu à une
  graduation près » se confondent ; N4 (b) : m1 ≠ 1, sinon « p oublié » (m1·x) vaut x, l'erreur
  « inversées » de la case y). Une erreur qui tombe sur la bonne réponse est ignorée : permis.
- N4 : les droites sont écrites en entiers dans le bloc (`(n)*(x-(a))/(q)+(b)`), jamais avec une
  fraction LaTeX sortie d'un eval (le bloc ```courbe lit la syntaxe mathAST).
  (a) pente de d2 = n2/q2 réduite (pgcd 1), écart de pentes ⩾ 1/2, et un second nœud de d2 dans
  la fenêtre (I ± (q2 ; n2)). (b) pentes impaires d'écart 2, ordonnées à l'origine d'écart
  impair : x = Δp / ±2 est demi-entier, y aussi (pente impaire). (c) pentes n1/q et
  n2/q = n1/q − s(q − 1)/q (écart 1/2 ou 2/3), Δp multiple de q − 1 : I à coordonnées entières,
  hors de [−6 ; 6]² ; le corrigé montre I dans une fenêtre agrandie.
- N5 : la droite à tracer est écrite en cartésienne entière (`n x − q y + (q·yA − n·xA) = 0`) ;
  A + (q ; n) est un nœud de la fenêtre (A de −3 à 3 sur x, de −2 à 2 sur y, |n| ⩽ 4).
- Q2 : solution entière de −6 à 6 tirée d'abord, seconds membres calculés ; systèmes non
  dégénérés (déterminant non nul). Problèmes : quantités ⩾ 2 (« 2 stylos », jamais « 1 stylos »).

Usage : python3 docs/wip/questions/idees-2de-geometrie-neufs-b.py scripts/questions/idees-2de-geometrie-neufs
"""
import json
import os
import re
import sys
from fractions import Fraction as F
from math import gcd

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
SHARED = {'blankDefaults': {'acceptDecimal': True}, 'cleanCoefficients': True}
POINT_NUL = None

# Le message est réécrit à la résolution (couvrir-un-niveau.md § 5) : la spec le nomme sous sa
# forme réécrite. Les messages évitent les parenthèses dans les formules.
REECRITURES = []


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    return texte


def resoudre(texte, v):
    """Remplace les {{nom}} simples d'un message par leur valeur (pour les specs)."""
    return rw(re.sub(r'\{\{(\w+)\}\}', lambda mo: str(v[mo.group(1)]), texte))


def spec(desc, vi, variables_, status, answers, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = resoudre(message, variables_)
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def modele(title, description, level, delay, variations, specs, rangement, options=None):
    m = {'rangement': rangement, 'title': title, 'description': description, 'grades': ['2'],
         'level': level, 'delay': delay, 'status': 'draft', 'shared': SHARED}
    if options:
        m['options'] = options
    m['variations'] = variations
    m['testSpecs'] = specs
    return m


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, **reglages):
    c = {'expectedAnswer': attendue}
    c.update(reglages)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables, 'conditions': conditions or []}
    if blanks is not None:
        v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


def latex(q):
    """Écriture LaTeX d'un rationnel, pour les réponses des specs."""
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    signe = '-' if q < 0 else ''
    return signe + '\\frac{' + str(abs(q.numerator)) + '}{' + str(q.denominator) + '}'


def decimal(q):
    """Écriture décimale à virgule d'un rationnel décimal (spec)."""
    q = F(q)
    s = ('%.6f' % float(q)).rstrip('0').rstrip('.')
    return s.replace('.', ',')


def verifier(cond, texte):
    if not cond:
        raise SystemExit('Spec hors des conditions : ' + texte)


def coef(m, lettre='x'):
    """Écriture d'un monôme m·lettre pour une réponse de spec (1x → x)."""
    m = F(m)
    if m == 1:
        return lettre
    if m == -1:
        return '-' + lettre
    return latex(m) + lettre


def signe(p):
    p = F(p)
    return ('+' if p >= 0 else '') + latex(p)


def reduite(m, p):
    return 'y=' + coef(m) + signe(p)


def monome(e):
    """m·x écrit proprement dans le corrigé (cleanCoefficients ne nettoie pas sous \\textcolor)."""
    return ('{{if:' + e + '==1|x}}{{if:' + e + '==-1|-x}}{{if:abs(' + e + ')!=1|{{eval:' + e
            + '}}x}}')


# =============================================================================================
# N4 — 2-319 : point d'intersection de deux droites lu sur un graphique.
# =============================================================================================

def repere(f1, f2, description, *autres):
    return bloc('courbe', 'x: -6 ; 6', 'y: -6 ; 6', 'grille: 1 ; 1',
                'f(x) = ' + f1 + '   bleu   nom=d_1',
                'g(x) = ' + f2 + '   rouge   nom=d_2',
                *autres, 'taille: moyenne', 'description: ' + description)


M4_INV_X = 'Tu as échangé l\'abscisse et l\'ordonnée : l\'abscisse se lit sur l\'axe horizontal.'
M4_INV_Y = 'Tu as échangé l\'abscisse et l\'ordonnée : l\'ordonnée se lit sur l\'axe vertical.'
M4_GRAD_X = ('Relis l\'abscisse : suis la ligne verticale du quadrillage qui passe par le point '
             'd\'intersection jusqu\'à l\'axe des abscisses.')
M4_GRAD_Y = ('Relis l\'ordonnée : suis la ligne horizontale du quadrillage qui passe par le point '
             'd\'intersection jusqu\'à l\'axe des ordonnées.')
M4_EQ_INV = ('Tu as échangé la pente et l\'ordonnée à l\'origine : l\'ordonnée à l\'origine se '
             'lit là où la droite coupe l\'axe des ordonnées, elle s\'ajoute au terme en $x$.')
M4_EQ_SIGNE = ('Regarde le signe de la pente : une droite qui monte quand on va vers la droite a '
               'une pente positive, une droite qui descend a une pente négative.')
M4_EQ_RECIP = ('La pente, c\'est le déplacement vertical divisé par le déplacement horizontal, '
               'pas l\'inverse.')
M4_CALC_INV = 'Tu as échangé l\'abscisse et l\'ordonnée du point $I$.'
M4_CALC_SIGNE = ('Vérifie les signes : regroupe les termes en $x$ d\'un côté du signe égal et les '
                 'nombres de l\'autre, en changeant le signe de ce qui change de côté.')
M4_CALC_DIV = 'Il reste à diviser par le coefficient de $x$ pour trouver l\'abscisse.'
M4_CALC_P = ('Pour trouver l\'ordonnée, remplace $x$ dans l\'équation de $d_1$ sans oublier '
             'l\'ordonnée à l\'origine.')


def erreurs_equation(m, p, recip):
    """Erreurs prévues de l'équation réduite y = m x + p (m, p : expressions eval)."""
    return [erreur('y={{eval:' + p + '}}x{{eval:' + m + ';+}}', M4_EQ_INV,
                   'Pente et ordonnée à l\'origine échangées'),
            erreur('y={{eval:-(' + m + ')}}x{{eval:' + p + ';+}}', M4_EQ_SIGNE,
                   'Signe de la pente'),
            erreur('y={{eval:' + recip + '}}x{{eval:' + p + ';+}}', M4_EQ_RECIP,
                   'Pente horizontal sur vertical')]


def cases_calcul(x, y, dp, m1):
    """Cases de I calculé : x, y (expressions eval), dp = p2 − p1, m1 = pente de d1."""
    return [case('{{eval:' + x + '}}', [
                erreur('{{eval:' + y + '}}', M4_CALC_INV, 'Coordonnées inversées'),
                erreur('{{eval:-(' + x + ')}}', M4_CALC_SIGNE, 'Signe de l\'abscisse'),
                erreur('{{eval:' + dp + '}}', M4_CALC_DIV, 'Division oubliée')]),
            case('{{eval:' + y + '}}', [
                erreur('{{eval:' + x + '}}', M4_CALC_INV, 'Coordonnées inversées'),
                erreur('{{eval:(' + m1 + ')*(' + x + ')}}', M4_CALC_P,
                       'Ordonnée à l\'origine oubliée')])]


n4, n4s = [], []

# --- V0 : I(a ; b) à coordonnées entières dans la fenêtre, lu.
n4.append(variation(
    'Les droites $d_1$ et $d_2$ sont tracées dans le repère ci-dessous. Elles se coupent en un '
    'point $I$.\n\n'
    + repere('({{m1}})*(x-({{a}}))+({{b}})', '({{n2}})*(x-({{a}}))/({{q2}})+({{b}})',
             'Deux droites sécantes d_1 et d_2 dans un repère gradué de 1 en 1, de −6 à 6.')
    + '\n\nLis les coordonnées du point $I$.\n\n$I(?\\,;?)$',
    [var('a', '-3..3'), var('b', '-3..3'), var('m1', '1..3;±'), var('n2', '1..4;±'),
     var('q2', '1|2|3')],
    [case('{{a}}', [erreur('{{b}}', M4_INV_X, 'Coordonnées inversées'),
                    erreur('{{eval:a+1}}', M4_GRAD_X, 'Abscisse lue une graduation trop loin'),
                    erreur('{{eval:a-1}}', M4_GRAD_X, 'Abscisse lue une graduation trop tôt')]),
     case('{{b}}', [erreur('{{a}}', M4_INV_Y, 'Coordonnées inversées'),
                    erreur('{{eval:b+1}}', M4_GRAD_Y, 'Ordonnée lue une graduation trop haut'),
                    erreur('{{eval:b-1}}', M4_GRAD_Y, 'Ordonnée lue une graduation trop bas')])],
    ['Le point $I$ est le seul point commun aux deux droites.',
     bloc('courbe', 'x: -6 ; 6', 'y: -6 ; 6', 'grille: 1 ; 1',
          'f(x) = ({{m1}})*(x-({{a}}))+({{b}})   bleu   nom=d_1',
          'g(x) = ({{n2}})*(x-({{a}}))/({{q2}})+({{b}})   rouge   nom=d_2',
          'points: I({{a}} ; {{b}})', 'taille: moyenne',
          'description: Les droites d_1 et d_2 et leur point d\'intersection I.'),
     'Son abscisse se lit sur l\'axe horizontal, son ordonnée sur l\'axe vertical : $I('
     + couleur('{{a}}') + '\\,;' + couleur('{{b}}') + ')$.'],
    'Repère le point où les deux droites se croisent, puis lis son abscisse sur l\'axe '
    'horizontal et son ordonnée sur l\'axe vertical.',
    ['gcd(abs(n2), q2) == 1', 'abs(n2/q2) <= 3', 'abs(n2/q2 - m1) >= 1/2', 'abs(a-b) >= 2',
     '(abs(a+q2) <= 6 and abs(b+n2) <= 6) or (abs(a-q2) <= 6 and abs(b-n2) <= 6)']))
for a, b, m1, n2, q2 in [(2, -1, -2, 1, 2), (-3, 1, 1, -2, 3)]:
    verifier(gcd(abs(n2), q2) == 1 and abs(F(n2, q2) - m1) >= F(1, 2) and abs(a - b) >= 2,
             'N4 V0')
    v = {'a': a, 'b': b, 'm1': m1, 'n2': n2, 'q2': q2}
    t = '(' + str(a) + ' ; ' + str(b) + ')'
    n4s += [
        spec('Lu : I' + t, 0, v, 'correct', [str(a), str(b)]),
        spec('Erreur : abscisse et ordonnée inversées (x)', 0, v, 'incorrect',
             [str(b), str(b)], M4_INV_X),
        spec('Erreur : abscisse une graduation trop loin', 0, v, 'incorrect',
             [str(a + 1), str(b)], M4_GRAD_X),
        spec('Erreur : abscisse une graduation trop tôt', 0, v, 'incorrect',
             [str(a - 1), str(b)], M4_GRAD_X),
        spec('Erreur : abscisse et ordonnée inversées (y)', 0, v, 'incorrect',
             [str(a), str(a)], M4_INV_Y),
        spec('Erreur : ordonnée une graduation trop haut', 0, v, 'incorrect',
             [str(a), str(b + 1)], M4_GRAD_Y),
        spec('Erreur : ordonnée une graduation trop bas', 0, v, 'incorrect',
             [str(a), str(b - 1)], M4_GRAD_Y),
    ]

# --- V1 : I dans la fenêtre, coordonnées demi-entières : équations lues, puis calcul.
X1 = '(p2-p1)/(m1-m2)'
Y1 = 'm1*(' + X1 + ')+p1'
ENONCE_CALCUL = (
    '\n\n1. Lis l\'**équation réduite** de chacune des deux droites.\n\n'
    'Équation réduite de $d_1$ : $?$\n\nÉquation réduite de $d_2$ : $?$\n\n'
    '2. Les droites se coupent en un point $I$. {phrase} Calcule ses coordonnées à partir des '
    'deux équations.\n\n$I(?\\,;?)$')
n4.append(variation(
    'Les droites $d_1$ et $d_2$ sont tracées dans le repère ci-dessous.\n\n'
    + repere('({{m1}})*x+({{p1}})', '({{m2}})*x+({{p2}})',
             'Deux droites sécantes d_1 et d_2 dans un repère gradué de 1 en 1, de −6 à 6.')
    + ENONCE_CALCUL.format(phrase='Ses coordonnées ne sont pas entières : on ne peut pas les '
                                  'lire avec précision.'),
    [var('u', '1|3'), var('sg', '-1|1'), var('m1', 'eval:sg*u'), var('s', '-1|1'),
     var('m2', 'eval:m1-2*s'), var('p1', '1..4;±'), var('dp', '1|3|5|7'), var('t', '-1|1'),
     var('p2', 'eval:p1+t*dp')],
    [case('y={{m1}}x{{p1;+}}', erreurs_equation('m1', 'p1', '1/m1'),
          answerKind='equation', requiredForm='reduite'),
     case('y={{m2}}x{{p2;+}}', erreurs_equation('m2', 'p2', '1/m2'),
          answerKind='equation', requiredForm='reduite')]
    + cases_calcul(X1, Y1, 'p2-p1', 'm1'),
    ['$d_1$ coupe l\'axe des ordonnées en ${{p1}}$ ; quand on avance de $1$, elle '
     '{{if:m1>0|monte|descend}} de ${{eval:abs(m1)}}$ : $d_1 : y = ' + couleur(monome('m1') + ' {{p1;+}}')
     + '$.',
     '$d_2$ coupe l\'axe des ordonnées en ${{p2}}$ ; quand on avance de $1$, elle '
     '{{if:m2>0|monte|descend}} de ${{eval:abs(m2)}}$ : $d_2 : y = ' + couleur(monome('m2') + ' {{p2;+}}')
     + '$.',
     '$I$ est sur les deux droites : son abscisse vérifie ${{m1}}x {{p1;+}} = {{m2}}x {{p2;+}}$, '
     'soit ${{eval:m1-m2}}x = {{eval:p2-p1}}$, donc $x = ' + couleur('{{eval:' + X1 + '}}') + '$.',
     'Son ordonnée : $y = {{m1}} \\times \\left( {{eval:' + X1 + '}} \\right) {{p1;+}} = '
     + couleur('{{eval:' + Y1 + '}}') + '$.',
     'Donc $I\\left( ' + couleur('{{eval:' + X1 + '}}') + '\\,;' + couleur('{{eval:' + Y1 + '}}')
     + ' \\right)$.'],
    'Pour chaque droite, lis l\'ordonnée à l\'origine sur l\'axe des ordonnées, puis la pente en '
    'avançant de $1$. Le point $I$ vérifie les deux équations à la fois.',
    ['abs(m2) <= 3', 'p2 != 0', 'abs(p2) <= 4', 'm1 != 1', 'abs(' + X1 + ') <= 5',
     'abs(' + Y1 + ') <= 5', '(' + X1 + ')+(' + Y1 + ') != 0']))


def n4_v1(u, sg, s, p1, dp, t):
    m1 = sg * u
    m2 = m1 - 2 * s
    p2 = p1 + t * dp
    x = F(p2 - p1, m1 - m2)
    y = m1 * x + p1
    verifier(abs(m2) <= 3 and p2 != 0 and abs(p2) <= 4 and m1 != 1 and abs(x) <= 5
             and abs(y) <= 5 and x + y != 0, 'N4 V1')
    return ({'u': u, 'sg': sg, 'm1': m1, 's': s, 'm2': m2, 'p1': p1, 'dp': dp, 't': t,
             'p2': p2}, m1, m2, p1, p2, x, y)


for base in [(3, 1, 1, -2, 3, 1), (1, -1, -1, 2, 1, -1)]:
    v, m1, m2, p1, p2, x, y = n4_v1(*base)
    e1, e2 = reduite(m1, p1), reduite(m2, p2)
    xs, ys = latex(x), latex(y)
    n4s += [
        spec('Calculé : ' + e1 + ', ' + e2 + ', I(' + xs + ' ; ' + ys + ')', 1, v, 'correct',
             [e1, e2, xs, ys]),
        spec('Coordonnées en écriture décimale', 1, v, 'correct',
             [e1, e2, decimal(x), decimal(y)]),
        spec('Équation de d1 écrite p + mx', 1, v, 'correct',
             ['y=' + latex(p1) + ('+' if m1 > 0 else '-') + coef(abs(m1)), e2, xs, ys]),
        spec('Erreur : pente et ordonnée à l\'origine échangées', 1, v, 'incorrect',
             [reduite(p1, m1), e2, xs, ys], M4_EQ_INV),
        spec('Erreur : signe de la pente', 1, v, 'incorrect',
             [reduite(-m1, p1), e2, xs, ys], M4_EQ_SIGNE),
        spec('Erreur : coordonnées inversées (x)', 1, v, 'incorrect',
             [e1, e2, ys, ys], M4_CALC_INV),
        spec('Erreur : signe de l\'abscisse', 1, v, 'incorrect',
             [e1, e2, latex(-x), ys], M4_CALC_SIGNE),
        spec('Erreur : division oubliée', 1, v, 'incorrect',
             [e1, e2, str(p2 - p1), ys], M4_CALC_DIV),
        spec('Erreur : coordonnées inversées (y)', 1, v, 'incorrect',
             [e1, e2, xs, xs], M4_CALC_INV),
        spec('Erreur : ordonnée à l\'origine oubliée', 1, v, 'incorrect',
             [e1, e2, xs, latex(m1 * x)], M4_CALC_P),
    ]
    if abs(m2) != 1:
        n4s.append(spec('Erreur : pente de d2 horizontal sur vertical', 1, v, 'incorrect',
                        [e1, reduite(F(1, m2), p2), xs, ys], M4_EQ_RECIP))

# --- V2 : I HORS de la fenêtre : équations lues, puis calcul (2-319 au sens strict).
n4.append(variation(
    'Les droites $d_1$ et $d_2$ sont tracées dans le repère ci-dessous.\n\n'
    + repere('({{n1}})/({{q}})*x+({{p1}})', '({{n2}})/({{q}})*x+({{p2}})',
             'Deux droites d_1 et d_2 dans un repère gradué de 1 en 1, de −6 à 6 ; elles ne se '
             'coupent pas dans la fenêtre.')
    + ENONCE_CALCUL.format(phrase='Ce point n\'est pas dans la fenêtre du graphique.'),
    [var('q', '2|3'), var('n1', '1..6;±'), var('s', '-1|1'), var('n2', 'eval:n1-s*(q-1)'),
     var('p1', '1..4;±'), var('p2', '1..4;±'), var('X', 'eval:s*q*(p2-p1)/(q-1)'),
     var('Y', 'eval:n1*X/q+p1')],
    [case('y={{eval:n1/q}}x{{p1;+}}', erreurs_equation('n1/q', 'p1', 'q/n1'),
          answerKind='equation', requiredForm='reduite'),
     case('y={{eval:n2/q}}x{{p2;+}}', erreurs_equation('n2/q', 'p2', 'q/n2'),
          answerKind='equation', requiredForm='reduite')]
    + cases_calcul('X', 'Y', 'p2-p1', 'n1/q'),
    ['$d_1$ coupe l\'axe des ordonnées en ${{p1}}$ ; quand on avance de ${{q}}$, elle '
     '{{if:n1>0|monte|descend}} de ${{eval:abs(n1)}}$ : sa pente est ${{eval:n1/q}}$ '
     'et $d_1 : y = ' + couleur(monome('n1/q') + ' {{p1;+}}') + '$.',
     '$d_2$ coupe l\'axe des ordonnées en ${{p2}}$ ; quand on avance de ${{q}}$, elle '
     '{{if:n2>0|monte|descend}} de ${{eval:abs(n2)}}$ : sa pente est ${{eval:n2/q}}$ '
     'et $d_2 : y = ' + couleur(monome('n2/q') + ' {{p2;+}}') + '$.',
     '$I$ est sur les deux droites : son abscisse vérifie '
     '${{eval:n1/q}}x {{p1;+}} = {{eval:n2/q}}x {{p2;+}}$, soit '
     '${{eval:(n1-n2)/q}}x = {{eval:p2-p1}}$, donc $x = ' + couleur('{{X}}') + '$.',
     'Son ordonnée : $y = {{eval:n1/q}} \\times \\left( {{X}} \\right) {{p1;+}} = '
     + couleur('{{Y}}') + '$. Donc $I\\left( ' + couleur('{{X}}') + '\\,;' + couleur('{{Y}}')
     + ' \\right)$.',
     'Dans une fenêtre plus grande, on voit les deux droites se couper en $I$ :',
     bloc('courbe', 'x: {{eval:min(-6,X-3)}} ; {{eval:max(6,X+3)}}',
          'y: {{eval:min(-6,Y-3)}} ; {{eval:max(6,Y+3)}}',
          'f(x) = ({{n1}})/({{q}})*x+({{p1}})   bleu   nom=d_1',
          'g(x) = ({{n2}})/({{q}})*x+({{p2}})   rouge   nom=d_2',
          'points: I({{X}} ; {{Y}})', 'taille: moyenne',
          'description: Les droites d_1 et d_2 dans une fenêtre agrandie, et leur point '
          'd\'intersection I.')],
    'Pour chaque droite, lis l\'ordonnée à l\'origine, puis la pente entre deux points du '
    'quadrillage. Le point $I$ n\'est pas visible : il se calcule, il vérifie les deux équations '
    'à la fois.',
    ['abs(n1) <= 2*q', 'n2 != 0', 'abs(n2) <= 2*q', 'n1 != q', 'mod(abs(p2-p1), q-1) == 0',
     'abs(X) > 6 or abs(Y) > 6', 'abs(X) <= 15', 'abs(Y) <= 15', 'X + Y != 0',
     'Y != p2-p1']))


def n4_v2(q, n1, s, p1, p2):
    n2 = n1 - s * (q - 1)
    x = F(s * q * (p2 - p1), q - 1)
    y = F(n1, q) * x + p1
    verifier(abs(n1) <= 2 * q and n2 != 0 and abs(n2) <= 2 * q and n1 != q
             and x.denominator == 1 and y.denominator == 1 and (abs(x) > 6 or abs(y) > 6)
             and abs(x) <= 15 and abs(y) <= 15 and x + y != 0 and y != p2 - p1, 'N4 V2')
    return ({'q': q, 'n1': n1, 's': s, 'n2': n2, 'p1': p1, 'p2': p2, 'X': int(x), 'Y': int(y)},
            F(n1, q), F(n2, q), p1, p2, x, y)


for base in [(2, 1, -1, 3, -1), (3, -2, 1, -3, 1)]:
    v, m1, m2, p1, p2, x, y = n4_v2(*base)
    e1, e2 = reduite(m1, p1), reduite(m2, p2)
    xs, ys = latex(x), latex(y)
    n4s += [
        spec('Hors fenêtre : ' + e1 + ', ' + e2 + ', I(' + xs + ' ; ' + ys + ')', 2, v,
             'correct', [e1, e2, xs, ys]),
        spec('Pente en écriture décimale', 2, v, 'correct',
             ['y=' + decimal(m1) + 'x' + signe(p1), e2, xs, ys]) if m1.denominator == 2
        else spec('Pente de d2 en écriture décimale', 2, v, 'correct',
                  [e1, 'y=' + decimal(m2) + 'x' + signe(p2), xs, ys]) if m2.denominator == 2
        else spec('Hors fenêtre, réponse redonnée', 2, v, 'correct', [e1, e2, xs, ys]),
        spec('Erreur : pente et ordonnée à l\'origine échangées', 2, v, 'incorrect',
             ['y=' + latex(p1) + 'x' + signe(m1), e2, xs, ys], M4_EQ_INV),
        spec('Erreur : signe de la pente', 2, v, 'incorrect',
             [reduite(-m1, p1), e2, xs, ys], M4_EQ_SIGNE),
        spec('Erreur : pente horizontal sur vertical', 2, v, 'incorrect',
             [reduite(1 / m1, p1), e2, xs, ys], M4_EQ_RECIP),
        spec('Erreur : coordonnées inversées (x)', 2, v, 'incorrect',
             [e1, e2, ys, ys], M4_CALC_INV),
        spec('Erreur : signe de l\'abscisse', 2, v, 'incorrect',
             [e1, e2, latex(-x), ys], M4_CALC_SIGNE),
        spec('Erreur : division oubliée', 2, v, 'incorrect',
             [e1, e2, str(p2 - p1), ys], M4_CALC_DIV),
        spec('Erreur : coordonnées inversées (y)', 2, v, 'incorrect',
             [e1, e2, xs, xs], M4_CALC_INV),
        spec('Erreur : ordonnée à l\'origine oubliée', 2, v, 'incorrect',
             [e1, e2, xs, latex(m1 * x)], M4_CALC_P),
    ]

N4 = modele(
    'Point d\'intersection de deux droites lu sur un graphique',
    'Coordonnées du point d\'intersection de deux droites tracées : lu quand il est à '
    'coordonnées entières, calculé à partir des équations réduites lues quand ses coordonnées '
    'sont demi-entières ou qu\'il est hors de la fenêtre ; pièges : coordonnées inversées, '
    'lecture à une graduation près, pente lue à l\'envers, signe en résolvant',
    1, 180, n4, n4s,
    {'noeud': 'Géométrie > Géométrie repérée > intersection de deux droites', 'point': '2-319'})


# =============================================================================================
# N5 — 2-313 : tracer une droite par un point et sa pente (geste tracer:).
# =============================================================================================

def repere_tracer(tracer):
    return bloc('courbe', 'x: -6 ; 6', 'y: -6 ; 6', 'grille: 1 ; 1',
                'points: A({{xa}} ; {{ya}})', 'tracer: ' + tracer, 'taille: moyenne',
                'description: Repère gradué de 1 en 1, de −6 à 6 sur les deux axes, où est '
                'placé le point A.')


def correction_tracer(avance, monte, pente_tex, n_expr, q_expr):
    """avance, monte : textes ; n_expr / q_expr : expressions eval du déplacement."""
    return [
        'La pente ' + pente_tex + ' se lit comme un déplacement : quand on avance de '
        + avance + ', la droite ' + monte + '.',
        'On part de $A({{xa}}\\,;{{ya}})$ et on se déplace ainsi : on arrive en $B('
        + '{{eval:xa+' + q_expr + '}}\\,;{{eval:ya+' + n_expr + '}})$, un second point de la '
        'droite.',
        bloc('courbe', 'x: -6 ; 6', 'y: -6 ; 6', 'grille: 1 ; 1',
             'f(x) = (' + n_expr + ')*(x-({{xa}}))/(' + q_expr + ')+({{ya}})   bleu   nom=d',
             'points: A({{xa}} ; {{ya}}), B({{eval:xa+' + q_expr + '}} ; {{eval:ya+' + n_expr
             + '}})', 'taille: moyenne',
             'description: La droite d passant par A et B.'),
        'La droite $d$ est la droite $(AB)$.']


n5, n5s = [], []

# --- V0 : pente entière de −4 à 4 (non nulle)
n5.append(variation(
    'Dans le repère ci-dessous, on a placé le point $A({{xa}}\\,;{{ya}})$.\n\nTrace la droite '
    '$d$ qui passe par $A$ et dont la pente est ${{m}}$ : place deux de ses points.\n\n'
    + repere_tracer('y = {{m}}x + {{eval:ya-m*xa}}'),
    [var('xa', '-3..3'), var('ya', '-2..2'), var('m', '1..4;±')],
    None,
    correction_tracer('$1$', '{{if:m>0|monte|descend}} de ${{eval:abs(m)}}$', '${{m}}$',
                      '{{m}}', '1'),
    'Depuis $A$, avance de $1$ vers la droite, puis monte de la pente (descends si elle est '
    'négative) : tu obtiens un second point de la droite.'))
for xa, ya, m in [(1, -2, 3), (-2, 1, -2)]:
    v = {'xa': xa, 'ya': ya, 'm': m}
    n5s += [
        spec('Pente ' + str(m) + ' : A et A + (1 ; m)', 0, v, 'correct',
             [f'{xa};{ya}/{xa + 1};{ya + m}']),
        spec('Deux autres points de la droite', 0, v, 'correct',
             [f'{xa - 1};{ya - m}/{xa + 2};{ya + 2 * m}']),
        spec('Erreur : signe de la pente', 0, v, 'incorrect', [f'{xa};{ya}/{xa + 1};{ya - m}']),
        spec('Erreur : horizontal et vertical échangés', 0, v, 'incorrect',
             [f'{xa};{ya}/{xa + m};{ya + 1}']),
        spec('Erreur : ordonnée de A prise pour l\'ordonnée à l\'origine', 0, v, 'incorrect',
             [f'0;{ya}/1;{ya + m}']),
        spec('Erreur : deux fois le même point', 0, v, 'incorrect', [f'{xa};{ya}/{xa};{ya}']),
    ]

# --- V1 : pente n/q, q ∈ {2 ; 3}, fraction irréductible
n5.append(variation(
    'Dans le repère ci-dessous, on a placé le point $A({{xa}}\\,;{{ya}})$.\n\nTrace la droite '
    '$d$ qui passe par $A$ et dont la pente est $\\dfrac{ {{n}} }{ {{q}} }$ : place deux de ses '
    'points.\n\n'
    + repere_tracer('{{n}}x - {{q}}y + {{eval:q*ya-n*xa}} = 0'),
    [var('xa', '-3..3'), var('ya', '-2..2'), var('q', '2|3'), var('n', '1..4;±')],
    None,
    correction_tracer('${{q}}$', '{{if:n>0|monte|descend}} de ${{eval:abs(n)}}$',
                      '$\\dfrac{ {{n}} }{ {{q}} }$', '{{n}}', '{{q}}'),
    'Une pente $\\dfrac{p}{q}$ se lit ainsi : en avançant de $q$, on monte de $p$ (on descend si '
    '$p$ est négatif). Pars de $A$.',
    ['gcd(abs(n), q) == 1']))
for xa, ya, q, n in [(-1, 2, 2, -3), (2, -1, 3, 2)]:
    v = {'xa': xa, 'ya': ya, 'q': q, 'n': n}
    n5s += [
        spec('Pente ' + str(n) + '/' + str(q) + ' : A et A + (q ; n)', 1, v, 'correct',
             [f'{xa};{ya}/{xa + q};{ya + n}']),
        spec('Deux autres points de la droite', 1, v, 'correct',
             [f'{xa - q};{ya - n}/{xa + 2 * q};{ya + 2 * n}']),
        spec('Erreur : signe de la pente', 1, v, 'incorrect', [f'{xa};{ya}/{xa + q};{ya - n}']),
        spec('Erreur : pente q/n (horizontal et vertical échangés)', 1, v, 'incorrect',
             [f'{xa};{ya}/{xa + n};{ya + q}']),
        spec('Erreur : on avance de 1 et on monte de n', 1, v, 'incorrect',
             [f'{xa};{ya}/{xa + 1};{ya + n}']),
        spec('Erreur : deux fois le même point', 1, v, 'incorrect', [f'{xa};{ya}/{xa};{ya}']),
    ]

N5 = modele(
    'Tracer une droite par un point et sa pente',
    'Tracer dans un repère (deux points posés) la droite qui passe par un point A donné et dont '
    'la pente est donnée, entière ou fractionnaire ; pièges : signe de la pente, horizontal et '
    'vertical échangés, avancer de 1 pour une pente p/q',
    1, 120, n5, n5s,
    {'noeud': 'Fonctions > Fonctions affines > coefficient directeur et ordonnée à l\'origine',
     'point': '2-313'})


# =============================================================================================
# Q2 (a) — Résoudre un système de deux équations (hors programme de 2de, sans point).
# =============================================================================================

M_SYS_INV = 'Tu as échangé $x$ et $y$ : le couple donne d\'abord $x$, puis $y$.'
M_SUB_DISTRIB = ('En remplaçant, multiplie toute l\'expression par ${{d}}$, le nombre seul '
                 'compris.')
M_SUB_DISTRIB_C = ('En remplaçant, multiplie toute l\'expression par ${{c}}$, le nombre seul '
                   'compris.')
M_SUB_SIGNE = ('Attention au signe : un nombre qui passe de l\'autre côté du signe égal change '
               'de signe.')
M_SUB_CASCADE_Y = ('Ton $y$ vient d\'un $x$ faux : en remplaçant $y$ dans la seconde équation, '
                   'multiplie toute son expression par ${{d}}$.')
M_SUB_CASCADE_X = ('Ton $x$ vient d\'un $y$ faux : en remplaçant $x$ dans la seconde équation, '
                   'multiplie toute son expression par ${{c}}$.')
M_COMB_MEMBRES = ('En soustrayant les deux équations, soustrais aussi les seconds membres : tu '
                  'les as additionnés.')
M_COMB_ISOLE = ('Attention au signe quand tu isoles $y$ : le terme en $x$ change de signe en '
                'passant de l\'autre côté du signe égal.')

COUPLE = '\n\nDonne la solution du système.\n\n$(x\\,;y)=(?\\,;?)$'
SOLUTION = 'La solution du système est le couple $(' + couleur('{{x0}}') + '\\,;' \
    + couleur('{{y0}}') + ')$.'

q2a, q2as = [], []

# --- V0 : substitution, la première équation est résolue en y
XE1 = '(r-b)/(c+d*a)'
XE2 = '(r+d*b)/(c+d*a)'
YC = 'a*(' + XE1 + ')+b'
q2a.append(variation(
    'Résous le système suivant par **substitution**.\n\n'
    '$$\\begin{cases} y = {{a}}x {{b;+}} \\\\ {{c}}x {{d;+}}y = {{r}} \\end{cases}$$' + COUPLE,
    [var('x0', '-6..6'), var('y0', '-6..6'), var('a', '2..4;±'), var('c', '2..5;±'),
     var('d', '2..5;±'), var('b', 'eval:y0-a*x0'), var('r', 'eval:c*x0+d*y0')],
    [case('{{x0}}', [erreur('{{y0}}', M_SYS_INV, 'Couple inversé'),
                     erreur('{{eval:' + XE1 + '}}', M_SUB_DISTRIB, 'Distributivité oubliée'),
                     erreur('{{eval:' + XE2 + '}}', M_SUB_SIGNE, 'Signe en changeant de membre')]),
     case('{{y0}}', [erreur('{{x0}}', M_SYS_INV, 'Couple inversé'),
                     erreur('{{eval:' + YC + '}}', M_SUB_CASCADE_Y,
                            'y calculé avec un x faux (distributivité)')])],
    ['La première équation donne $y$ en fonction de $x$ : on remplace $y$ par '
     '${{a}}x {{b;+}}$ dans la seconde.',
     '${{c}}x {{d;+}}\\left( {{a}}x {{b;+}} \\right) = {{r}}$, soit '
     '${{eval:c+d*a}}x {{eval:d*b;+}} = {{r}}$.',
     'Donc ${{eval:c+d*a}}x = {{eval:r-d*b}}$ et $x = ' + couleur('{{x0}}') + '$.',
     'Puis $y = {{a}} \\times \\left( {{x0}} \\right) {{b;+}} = ' + couleur('{{y0}}') + '$.',
     SOLUTION],
    'Remplace $y$ par son expression dans la seconde équation : il ne reste qu\'une équation en '
    '$x$.',
    ['b != 0', 'abs(b) <= 12', 'c + d*a != 0', 'x0 != y0', 'y0 != ' + XE1, 'y0 != ' + XE2,
     'x0 != ' + YC]))


def q2_v0(x0, y0, a, c, d):
    b = y0 - a * x0
    e = c * x0 + d * y0
    xe1 = F(e - b, c + d * a)
    xe2 = F(e + d * b, c + d * a)
    yc = a * xe1 + b
    verifier(b != 0 and abs(b) <= 12 and c + d * a != 0 and x0 != y0 and y0 != xe1
             and y0 != xe2 and x0 != yc and xe1 != x0 and xe2 != x0, 'Q2 V0')
    return {'x0': x0, 'y0': y0, 'a': a, 'c': c, 'd': d, 'b': b, 'r': e}, xe1, xe2, yc


for base in [(2, -3, -2, 3, 2), (-1, 5, 3, -2, 3)]:
    v, xe1, xe2, yc = q2_v0(*base)
    x0, y0 = str(v['x0']), str(v['y0'])
    q2as += [
        spec('Substitution : (' + x0 + ' ; ' + y0 + ')', 0, v, 'correct', [x0, y0]),
        spec('Erreur : couple inversé (x)', 0, v, 'incorrect', [y0, y0], M_SYS_INV),
        spec('Erreur : distributivité oubliée', 0, v, 'incorrect', [latex(xe1), y0],
             M_SUB_DISTRIB),
        spec('Erreur : signe en changeant de membre', 0, v, 'incorrect', [latex(xe2), y0],
             M_SUB_SIGNE),
        spec('Erreur : couple inversé (y)', 0, v, 'incorrect', [x0, x0], M_SYS_INV),
        spec('Erreur : y calculé avec un x faux', 0, v, 'incorrect', [x0, latex(yc)],
             M_SUB_CASCADE_Y),
    ]

# --- V1 : substitution, la première équation est résolue en x
YE1 = '(r-b)/(c*a+d)'
YE2 = '(r+c*b)/(c*a+d)'
XC = 'a*(' + YE1 + ')+b'
q2a.append(variation(
    'Résous le système suivant par **substitution**.\n\n'
    '$$\\begin{cases} x = {{a}}y {{b;+}} \\\\ {{c}}x {{d;+}}y = {{r}} \\end{cases}$$' + COUPLE,
    [var('x0', '-6..6'), var('y0', '-6..6'), var('a', '2..4;±'), var('c', '2..5;±'),
     var('d', '2..5;±'), var('b', 'eval:x0-a*y0'), var('r', 'eval:c*x0+d*y0')],
    [case('{{x0}}', [erreur('{{y0}}', M_SYS_INV, 'Couple inversé'),
                     erreur('{{eval:' + XC + '}}', M_SUB_CASCADE_X,
                            'x calculé avec un y faux (distributivité)')]),
     case('{{y0}}', [erreur('{{x0}}', M_SYS_INV, 'Couple inversé'),
                     erreur('{{eval:' + YE1 + '}}', M_SUB_DISTRIB_C, 'Distributivité oubliée'),
                     erreur('{{eval:' + YE2 + '}}', M_SUB_SIGNE,
                            'Signe en changeant de membre')])],
    ['La première équation donne $x$ en fonction de $y$ : on remplace $x$ par '
     '${{a}}y {{b;+}}$ dans la seconde.',
     '${{c}}\\left( {{a}}y {{b;+}} \\right) {{d;+}}y = {{r}}$, soit '
     '${{eval:c*a+d}}y {{eval:c*b;+}} = {{r}}$.',
     'Donc ${{eval:c*a+d}}y = {{eval:r-c*b}}$ et $y = ' + couleur('{{y0}}') + '$.',
     'Puis $x = {{a}} \\times \\left( {{y0}} \\right) {{b;+}} = ' + couleur('{{x0}}') + '$.',
     SOLUTION],
    'Remplace $x$ par son expression dans la seconde équation : il ne reste qu\'une équation en '
    '$y$.',
    ['b != 0', 'abs(b) <= 12', 'c*a + d != 0', 'x0 != y0', 'x0 != ' + YE1, 'x0 != ' + YE2,
     'y0 != ' + XC]))


def q2_v1(x0, y0, a, c, d):
    b = x0 - a * y0
    e = c * x0 + d * y0
    ye1 = F(e - b, c * a + d)
    ye2 = F(e + c * b, c * a + d)
    xc = a * ye1 + b
    verifier(b != 0 and abs(b) <= 12 and c * a + d != 0 and x0 != y0 and x0 != ye1
             and x0 != ye2 and y0 != xc and ye1 != y0 and ye2 != y0, 'Q2 V1')
    return {'x0': x0, 'y0': y0, 'a': a, 'c': c, 'd': d, 'b': b, 'r': e}, ye1, ye2, xc


for base in [(5, -1, 2, 3, -4), (-3, 2, -2, -2, 5)]:
    v, ye1, ye2, xc = q2_v1(*base)
    x0, y0 = str(v['x0']), str(v['y0'])
    q2as += [
        spec('Substitution en x : (' + x0 + ' ; ' + y0 + ')', 1, v, 'correct', [x0, y0]),
        spec('Erreur : couple inversé (x)', 1, v, 'incorrect', [y0, y0], M_SYS_INV),
        spec('Erreur : x calculé avec un y faux', 1, v, 'incorrect', [latex(xc), y0],
             M_SUB_CASCADE_X),
        spec('Erreur : couple inversé (y)', 1, v, 'incorrect', [x0, x0], M_SYS_INV),
        spec('Erreur : distributivité oubliée', 1, v, 'incorrect', [x0, latex(ye1)],
             M_SUB_DISTRIB_C),
        spec('Erreur : signe en changeant de membre', 1, v, 'incorrect', [x0, latex(ye2)],
             M_SUB_SIGNE),
    ]

# --- V2 : combinaison, tous les coefficients de 2 à 5 en valeur absolue
DET = '(a1*b2-a2*b1)'
XM = '(e1*b2+e2*b1)/' + DET
YS = '(e1+a1*x0)/b1'


def par(nom):
    return '{{if:' + nom + '<0|\\left( {{' + nom + '}} \\right)|{{' + nom + '}}}}'


q2a.append(variation(
    'Résous le système suivant par **combinaison**.\n\n'
    '$$\\begin{cases} {{a1}}x {{b1;+}}y = {{e1}} \\\\ {{a2}}x {{b2;+}}y = {{e2}} \\end{cases}$$'
    + COUPLE,
    [var('x0', '-6..6'), var('y0', '-6..6'), var('a1', '2..5;±'), var('b1', '2..5;±'),
     var('a2', '2..5;±'), var('b2', '2..5;±'), var('e1', 'eval:a1*x0+b1*y0'),
     var('e2', 'eval:a2*x0+b2*y0')],
    [case('{{x0}}', [erreur('{{y0}}', M_SYS_INV, 'Couple inversé'),
                     erreur('{{eval:' + XM + '}}', M_COMB_MEMBRES,
                            'Seconds membres additionnés')]),
     case('{{y0}}', [erreur('{{x0}}', M_SYS_INV, 'Couple inversé'),
                     erreur('{{eval:' + YS + '}}', M_COMB_ISOLE, 'Signe en isolant y')])],
    ['On élimine $y$ : on multiplie la première équation par ' + '${{b2}}$' + ' et la seconde '
     'par ${{b1}}$.',
     '$$\\begin{cases} {{eval:a1*b2}}x {{eval:b1*b2;+}}y = {{eval:e1*b2}} \\\\ '
     '{{eval:a2*b1}}x {{eval:b1*b2;+}}y = {{eval:e2*b1}} \\end{cases}$$',
     'On soustrait la seconde équation de la première : ${{eval:a1*b2-a2*b1}}x = {{eval:e1*b2-e2*b1}}$, '
     'donc $x = ' + couleur('{{x0}}') + '$.',
     'On remplace dans la première équation : ${{a1}} \\times ' + par('x0') + ' {{b1;+}}y = '
     '{{e1}}$, donc ${{b1}}y = {{eval:e1-a1*x0}}$ et $y = ' + couleur('{{y0}}') + '$.',
     SOLUTION],
    'Multiplie chaque équation par un nombre bien choisi pour que les termes en $y$ aient le '
    'même coefficient, puis soustrais-les : $y$ disparaît.',
    [DET + ' != 0', 'abs(b1) != abs(b2)', 'x0 != y0', 'y0 != ' + XM, 'x0 != ' + YS]))


def q2_v2(x0, y0, a1, b1, a2, b2):
    e1 = a1 * x0 + b1 * y0
    e2 = a2 * x0 + b2 * y0
    det = a1 * b2 - a2 * b1
    xm = F(e1 * b2 + e2 * b1, det)
    ys = F(e1 + a1 * x0, b1)
    verifier(det != 0 and abs(b1) != abs(b2) and x0 != y0 and y0 != xm and x0 != ys and xm != x0 and ys != y0,
             'Q2 V2')
    return ({'x0': x0, 'y0': y0, 'a1': a1, 'b1': b1, 'a2': a2, 'b2': b2, 'e1': e1, 'e2': e2},
            xm, ys)


for base in [(3, -2, 2, 3, 5, -4), (-1, 4, -3, 2, 4, 5)]:
    v, xm, ys = q2_v2(*base)
    x0, y0 = str(v['x0']), str(v['y0'])
    q2as += [
        spec('Combinaison : (' + x0 + ' ; ' + y0 + ')', 2, v, 'correct', [x0, y0]),
        spec('Erreur : couple inversé (x)', 2, v, 'incorrect', [y0, y0], M_SYS_INV),
        spec('Erreur : seconds membres additionnés', 2, v, 'incorrect', [latex(xm), y0],
             M_COMB_MEMBRES),
        spec('Erreur : couple inversé (y)', 2, v, 'incorrect', [x0, x0], M_SYS_INV),
        spec('Erreur : signe en isolant y', 2, v, 'incorrect', [x0, latex(ys)], M_COMB_ISOLE),
    ]

RANGEMENT_Q2 = {'noeud': 'Matrices > Systèmes linéaires > résolution', 'point': POINT_NUL}

Q2A = modele(
    'Résoudre un système de deux équations',
    'Résoudre un système de deux équations linéaires à deux inconnues, à solution entière : '
    'par substitution (une équation déjà résolue en y ou en x) ou par combinaison ; pièges : '
    'distributivité oubliée en substituant, signe en changeant de membre, seconds membres '
    'additionnés, couple inversé. Hors programme de Seconde.',
    1, 180, q2a, q2as, RANGEMENT_Q2)


# =============================================================================================
# Q2 (b) — Problème à deux inconnues (hors programme de 2de, sans point).
# =============================================================================================

q2b, q2bs = [], []

# --- V0 : têtes et pattes (poules et lapins)
M_PB_INV_P = 'Tu as échangé les poules et les lapins.'
M_PB_DIV2 = ('Tu as trouvé le nombre de pattes en trop des lapins : chaque lapin en a $2$ de '
             'plus qu\'une poule, il reste à diviser par $2$.')
M_PB_CASCADE_P = ('Ton nombre de poules vient d\'un nombre de lapins faux : chaque lapin a $2$ '
                  'pattes de plus qu\'une poule, divise les pattes en trop par $2$.')
q2b.append(variation(
    'Dans une basse-cour, il n\'y a que des poules et des lapins. Charlie compte ${{T}}$ têtes '
    'et ${{P}}$ pattes.\n\nCombien y a-t-il de poules ? de lapins ?\n\n'
    'Nombre de poules : $?$\n\nNombre de lapins : $?$',
    [var('n1', '6..20'), var('n2', '4..15'), var('T', 'eval:n1+n2'),
     var('P', 'eval:2*n1+4*n2')],
    [case('{{n1}}', [erreur('{{n2}}', M_PB_INV_P, 'Poules et lapins échangés'),
                     erreur('{{eval:n1-n2}}', M_PB_CASCADE_P,
                            'Lapins non divisés par 2, puis poules')]),
     case('{{n2}}', [erreur('{{n1}}', M_PB_INV_P, 'Poules et lapins échangés'),
                     erreur('{{eval:2*n2}}', M_PB_DIV2, 'Division par 2 oubliée')])],
    ['On note $p$ le nombre de poules et $\\ell$ le nombre de lapins. Chaque animal a une tête ; '
     'une poule a $2$ pattes, un lapin $4$ :',
     '$$\\begin{cases} p + \\ell = {{T}} \\\\ 2p + 4\\ell = {{P}} \\end{cases}$$',
     'On multiplie la première équation par $2$ et on la soustrait de la seconde : '
     '$2\\ell = {{P}} - {{eval:2*T}} = {{eval:P-2*T}}$, donc $\\ell = ' + couleur('{{n2}}') + '$.',
     'Puis $p = {{T}} - {{n2}} = ' + couleur('{{n1}}') + '$.',
     'Vérification : ${{n1}} \\times 2 + {{n2}} \\times 4 = {{P}}$ pattes. Il y a $'
     + couleur('{{n1}}') + '$ poules et $' + couleur('{{n2}}') + '$ lapins.'],
    'Choisis deux inconnues, le nombre de poules et le nombre de lapins, puis écris une équation '
    'pour les têtes et une pour les pattes.',
    ['n1 != n2', 'n1 != 2*n2']))
for n1, n2 in [(12, 7), (9, 14)]:
    verifier(n1 != n2 and n1 != 2 * n2, 'Q2b V0')
    v = {'n1': n1, 'n2': n2, 'T': n1 + n2, 'P': 2 * n1 + 4 * n2}
    q2bs += [
        spec(f'{n1 + n2} têtes, {2 * n1 + 4 * n2} pattes : {n1} poules, {n2} lapins', 0, v,
             'correct', [str(n1), str(n2)]),
        spec('Erreur : poules et lapins échangés (poules)', 0, v, 'incorrect',
             [str(n2), str(n2)], M_PB_INV_P),
        spec('Erreur : poules déduites de lapins non divisés', 0, v, 'incorrect',
             [str(n1 - n2), str(n2)], M_PB_CASCADE_P),
        spec('Erreur : poules et lapins échangés (lapins)', 0, v, 'incorrect',
             [str(n1), str(n1)], M_PB_INV_P),
        spec('Erreur : division par 2 oubliée', 0, v, 'incorrect', [str(n1), str(2 * n2)],
             M_PB_DIV2),
    ]

# --- V1 : deux achats (cahiers et stylos), prix en dixièmes d'euro
M_PB_INV_A = 'Tu as échangé le prix d\'un cahier et celui d\'un stylo.'
M_PB_MEMBRES = ('En soustrayant les deux équations, soustrais aussi les montants payés : tu les '
                'as additionnés.')
M_PB_ISOLE = ('Attention au signe : pour isoler le prix des stylos, retire le prix des cahiers du '
              'montant payé.')
DET_A = '(u1*v2-u2*v1)'
CM = '(T1*v2+T2*v1)/(10*' + DET_A + ')'
SI = '(T1+u1*pc)/(10*v1)'
q2b.append(variation(
    'Dans une papeterie, Camille achète ${{u1}}$ cahiers et ${{v1}}$ stylos pour '
    '${{eval:(T1/10)[€]}}$. Sacha achète ${{u2}}$ cahiers et ${{v2}}$ stylos, les mêmes, pour '
    '${{eval:(T2/10)[€]}}$.\n\nQuel est le prix d\'un cahier ? d\'un stylo ?\n\n'
    'Un cahier coûte $?$ €.\n\nUn stylo coûte $?$ €.',
    [var('pc', '15..40'), var('ps', '5..15'), var('u1', '2..5'), var('v1', '2..4'),
     var('u2', '2..4'), var('v2', '2..6'), var('T1', 'eval:u1*pc+v1*ps'),
     var('T2', 'eval:u2*pc+v2*ps')],
    [case('{{eval:pc/10;d}}', [erreur('{{eval:ps/10;d}}', M_PB_INV_A, 'Prix échangés'),
                               erreur('{{eval:' + CM + '}}', M_PB_MEMBRES,
                                      'Montants additionnés')]),
     case('{{eval:ps/10;d}}', [erreur('{{eval:pc/10;d}}', M_PB_INV_A, 'Prix échangés'),
                               erreur('{{eval:' + SI + '}}', M_PB_ISOLE,
                                      'Signe en isolant le prix du stylo')])],
    ['On note $c$ le prix d\'un cahier et $s$ celui d\'un stylo, en euros :',
     '$$\\begin{cases} {{u1}}c + {{v1}}s = {{eval:T1/10;d}} \\\\ {{u2}}c + {{v2}}s = '
     '{{eval:T2/10;d}} \\end{cases}$$',
     'On élimine $s$ : on multiplie la première équation par ${{v2}}$, la seconde par ${{v1}}$, '
     'et on soustrait : ${{eval:u1*v2-u2*v1}}c = {{eval:(T1*v2-T2*v1)/10;d}}$, donc $c = '
     + couleur('{{eval:pc/10;d}}') + '$.',
     'Puis ${{v1}}s = {{eval:T1/10;d}} - {{u1}} \\times {{eval:pc/10;d}} = '
     '{{eval:v1*ps/10;d}}$, donc $s = ' + couleur('{{eval:ps/10;d}}') + '$.',
     'Un cahier coûte ${{eval:(pc/10)[€]}}$ et un stylo ${{eval:(ps/10)[€]}}$.'],
    'Choisis deux inconnues, le prix d\'un cahier et celui d\'un stylo, et écris une équation '
    'par achat. Puis résous le système par combinaison.',
    [DET_A + ' != 0', 'u1 != u2', 'pc != ps', 'ps*10*' + DET_A + ' != T1*v2+T2*v1',
     'pc*10*v1 != T1+u1*pc']))
for pc, ps, u1, v1, u2, v2 in [(25, 12, 3, 2, 2, 5), (32, 7, 2, 3, 4, 2)]:
    T1, T2 = u1 * pc + v1 * ps, u2 * pc + v2 * ps
    det = u1 * v2 - u2 * v1
    cm = F(T1 * v2 + T2 * v1, 10 * det)
    si = F(T1 + u1 * pc, 10 * v1)
    verifier(det != 0 and u1 != u2 and pc != ps and cm != F(ps, 10) and si != F(pc, 10), 'Q2b V1')
    v = {'pc': pc, 'ps': ps, 'u1': u1, 'v1': v1, 'u2': u2, 'v2': v2, 'T1': T1, 'T2': T2}
    c, s = decimal(F(pc, 10)), decimal(F(ps, 10))
    q2bs += [
        spec('Achats : cahier ' + c + ' €, stylo ' + s + ' €', 1, v, 'correct', [c, s]),
        spec('Achats : prix écrits avec deux décimales', 1, v, 'correct',
             [('%.2f' % (pc / 10)).replace('.', ','), ('%.2f' % (ps / 10)).replace('.', ',')]),
        spec('Erreur : prix échangés (cahier)', 1, v, 'incorrect', [s, s], M_PB_INV_A),
        spec('Erreur : montants additionnés', 1, v, 'incorrect', [latex(cm), s], M_PB_MEMBRES),
        spec('Erreur : prix échangés (stylo)', 1, v, 'incorrect', [c, c], M_PB_INV_A),
        spec('Erreur : signe en isolant le prix du stylo', 1, v, 'incorrect', [c, latex(si)],
             M_PB_ISOLE),
    ]

# --- V2 : âges. Alex a k fois l'âge de Lou ; dans n ans, le double.
M_PB_INV_AGE_A = 'Tu as donné l\'âge de Lou à la place de celui d\'Alex.'
M_PB_INV_AGE_L = 'Tu as donné l\'âge d\'Alex à la place de celui de Lou.'
M_PB_FUTUR = ('Dans ${{n}}$ ans, Alex aussi aura vieilli : son âge futur est son âge '
              'd\'aujourd\'hui plus ${{n}}$.')
M_PB_FUTUR_A = ('Ton âge d\'Alex vient d\'un âge de Lou faux : dans ${{n}}$ ans, Alex aussi aura '
                'vieilli de ${{n}}$ ans.')
q2b.append(variation(
    'Aujourd\'hui, Alex a ${{k}}$ fois l\'âge de Lou. Dans ${{n}}$ ans, Alex aura le double de '
    'l\'âge de Lou.\n\nQuel âge ont-ils aujourd\'hui ?\n\nÂge d\'Alex : $?$ ans\n\n'
    'Âge de Lou : $?$ ans',
    [var('y0', '5..12'), var('k', '3|4'), var('x0', 'eval:k*y0'), var('n', 'eval:y0*(k-2)')],
    [case('{{x0}}', [erreur('{{y0}}', M_PB_INV_AGE_A, 'Âges échangés'),
                     erreur('{{eval:2*k*y0}}', M_PB_FUTUR_A,
                            'Âge futur d\'Alex sans les années, puis âge d\'Alex')]),
     case('{{y0}}', [erreur('{{x0}}', M_PB_INV_AGE_L, 'Âges échangés'),
                     erreur('{{eval:2*y0}}', M_PB_FUTUR, 'Âge futur d\'Alex sans les années')])],
    ['On note $a$ l\'âge d\'Alex et $\\ell$ celui de Lou aujourd\'hui. Dans ${{n}}$ ans, ils '
     'auront $a + {{n}}$ et $\\ell + {{n}}$ ans :',
     '$$\\begin{cases} a = {{k}}\\ell \\\\ a + {{n}} = 2\\left( \\ell + {{n}} \\right) '
     '\\end{cases}$$',
     'On remplace $a$ par ${{k}}\\ell$ dans la seconde : ${{k}}\\ell + {{n}} = 2\\ell + {{eval:2*n}}$, '
     'donc {{if:k==3||${{eval:k-2}}\\ell = {{n}}$ et }}$\\ell = ' + couleur('{{y0}}') + '$.',
     'Puis $a = {{k}} \\times {{y0}} = ' + couleur('{{x0}}') + '$.',
     'Vérification : dans ${{n}}$ ans, Alex aura ${{eval:x0+n}}$ ans et Lou ${{eval:y0+n}}$ ans, '
     'la moitié. Alex a $' + couleur('{{x0}}') + '$ ans et Lou $' + couleur('{{y0}}') + '$ ans.'],
    'Choisis deux inconnues, l\'âge d\'Alex et celui de Lou aujourd\'hui. Dans quelques années, '
    'les deux auront vieilli du même nombre d\'années.'))
for y0, k in [(8, 3), (6, 4)]:
    x0, n = k * y0, y0 * (k - 2)
    v = {'y0': y0, 'k': k, 'x0': x0, 'n': n}
    q2bs += [
        spec(f'Âges : Alex {x0} ans, Lou {y0} ans', 2, v, 'correct', [str(x0), str(y0)]),
        spec('Erreur : âges échangés (Alex)', 2, v, 'incorrect', [str(y0), str(y0)],
             M_PB_INV_AGE_A),
        spec('Erreur : âge d\'Alex déduit d\'un âge de Lou faux', 2, v, 'incorrect',
             [str(2 * k * y0), str(y0)], M_PB_FUTUR_A),
        spec('Erreur : âges échangés (Lou)', 2, v, 'incorrect', [str(x0), str(x0)],
             M_PB_INV_AGE_L),
        spec('Erreur : âge futur d\'Alex sans les années', 2, v, 'incorrect',
             [str(x0), str(2 * y0)], M_PB_FUTUR),
    ]

Q2B = modele(
    'Problème à deux inconnues',
    'Mettre en équation un problème à deux inconnues (têtes et pattes, deux achats, âges) et '
    'résoudre le système obtenu ; pièges : inconnues échangées, division oubliée, montants '
    'additionnés en combinant, âge futur sans les années. Hors programme de Seconde.',
    2, 240, q2b, q2bs, RANGEMENT_Q2,
    # Des prix en euros : 2,50 € s'écrit avec son zéro (comme N3 du chantier idees-2de-fonctions)
    options={'constraints': {'zeros': 'off'}})


ecrire('n4-intersection-droites-graphique', N4)
ecrire('n5-tracer-droite-point-pente', N5)
ecrire('q2-resoudre-systeme', Q2A)
ecrire('q2-probleme-deux-inconnues', Q2B)
print('4 modèles écrits dans', DOSSIER)
