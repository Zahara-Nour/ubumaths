"""Écrit les 9 modèles neufs du groupe « Fonctions affines » (objectifs 8 à 13).

Usage : python3 docs/wip/questions/objectifs-1gen-lineaire/g2.py scripts/questions/1gen-objectifs-lineaire-affines
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], DROITE, G)
SIX = ('-6 ; 6', '-6 ; 6')
VIDE = 'Repère gradué de 1 en 1, de −6 à 6 sur les deux axes.'

# --- Objectif 8 : coefficient directeur par deux points ------------------------------------------------
E8 = [err('{{eval:dx/dy}}', 'Quotient renversé', 'C\'est l\'écart des ordonnées qu\'on divise par l\'écart des abscisses.'),
      err('{{eval:-dy/dx}}', 'Signe', 'Soustrais les coordonnées dans le même ordre en haut et en bas.'),
      err('{{dy}}', 'Écart non divisé', 'Divise l\'écart des ordonnées par l\'écart des abscisses.')]
P8 = [var('xa', '-5..5'), var('ya', '-8..8')]
S8 = 'La droite $(AB)$ passe par les points $A({{xa}}\\,;{{ya}})$ et $B({{xb}}\\,;{{yb}})$.\n\nSon coefficient directeur est $?$.'
B8 = [var('xb', 'eval:xa+dx'), var('yb', 'eval:ya+dy')]
CALC8 = '$m=\\dfrac{y_B-y_A}{x_B-x_A}=\\dfrac{ {{yb}}-{{ya;()}} }{ {{xb}}-{{xa;()}} }=\\dfrac{ {{dy}} }{ {{dx}} }'
H8 = 'De $A$ à $B$, de combien change l\'ordonnée ? Et l\'abscisse ?'
modele('O8a-coefficient-deux-points', 'Calculer le coefficient directeur d\'une droite avec deux points', 'Résultat entier, puis fractionnaire.', '1GEN-064',
       [variation(S8, P8 + [var('m', '2..5;±'), var('dx', '2..4'), var('dy', 'eval:m*dx')] + B8, [case('{{m}}', E8)],
                  [CALC8 + '={{m}}$.'], H8),
        variation(S8, P8 + [var('dx', '2..5'), var('dy', '1..7;±')] + B8, [{**case('{{eval:dy/dx}}', E8), 'acceptDecimal': True}],
                  [CALC8 + '$.'], H8, ['gcd(abs(dy),dx) == 1'])],
       [{'xa': -1, 'ya': 4, 'm': -3, 'dx': 2}, {'xa': 2, 'ya': -1, 'dx': 3, 'dy': -4}], noeud=COEF, delay=60)

# --- Objectif 9 : tracer, un point et un coefficient fractionnaire --------------------------------------
FR = '{{if:k<0|-}}\\dfrac{ {{eval:abs(k)}} }{ {{q}} }'
MONTE = '{{if:k>0|monte|descend}} de ${{eval:abs(k)}}$'
modele('O9a-tracer-point-coefficient', 'Tracer une droite avec un point et son coefficient directeur', 'Coefficient fractionnaire.', '1GEN-063',
       [variation('La droite $d$ passe par le point $A({{xa}}\\,;{{ya}})$ et son coefficient directeur est $' + FR + '$.\n\nTrace la droite $d$ : place deux de ses points.\n\n'
                  + courbe(SIX, 'tracer: y = {{k}}/{{q}}x + {{c}}/{{q}}', VIDE),
                  [var('q', '2..4'), var('k', '1..5;±'), var('xa', '-5..2'), var('ya', '-4..4'), var('c', 'eval:q*ya-k*xa')], [],
                  ['On place $A({{xa}}\\,;{{ya}})$.', 'Le coefficient directeur est $' + FR + '$ : quand on avance de ${{q}}$, on ' + MONTE + '. On arrive en $B({{eval:xa+q}}\\,;{{eval:ya+k}})$.',
                   courbe(SIX, 'f(x) = ({{k}})/({{q}})*x+({{c}})/({{q}})   bleu   nom=d\npoints: A({{xa}} ; {{ya}}), B({{eval:xa+q}} ; {{eval:ya+k}})', 'Droite d et deux de ses points, A et B.')],
                  'Le dénominateur dit de combien avancer, le numérateur de combien monter ou descendre.', ['gcd(abs(k),q) == 1', 'abs(ya+k) <= 6'])],
       [{'q': 3, 'k': -2, 'xa': -1, 'ya': 2}],
       [spec('A et B', 0, ['-1;2/2;0'], 'correct', {'q': 3, 'k': -2, 'xa': -1, 'ya': 2, 'c': 4}), spec('deux autres points', 0, ['-4;4/5;-2'], 'correct', {'q': 3, 'k': -2, 'xa': -1, 'ya': 2, 'c': 4}),
        spec('numérateur et dénominateur échangés', 0, ['-1;2/1;-1'], 'incorrect', {'q': 3, 'k': -2, 'xa': -1, 'ya': 2, 'c': 4}),
        spec('signe', 0, ['-1;2/2;4'], 'incorrect', {'q': 3, 'k': -2, 'xa': -1, 'ya': 2, 'c': 4})], noeud=EQ, delay=75)

# --- Objectif 10 : tracer la droite d'une fonction affine ------------------------------------------------
CF = '\\mathcal{C}_f'


def tracer(formule, equation, dessin, variables, xb, yb, etape, conditions):
    return variation('La fonction $f$ est définie par $f(x)=' + formule + '$.\n\nTrace la droite qui la représente : place deux de ses points.\n\n' + courbe(SIX, 'tracer: y = ' + equation, VIDE),
                     variables, [], ['$f(0)={{b}}$ : la droite passe par $A(0\\,;{{b}})$.', etape + ' On arrive en $B(%s\\,;%s)$.' % (xb, yb),
                                     courbe(SIX, 'f(x) = %s   bleu   nom=%s\npoints: A(0 ; {{b}}), B(%s ; %s)' % (dessin, CF, xb, yb), 'Droite représentant f et deux de ses points, A et B.')],
                     'Place le point d\'abscisse $0$, puis sers-toi du coefficient directeur.', conditions)


modele('O10a-tracer-formule', 'Tracer la droite d\'une fonction affine : cas 1', 'Formule écrite b − ax ou b + ax.', '1GEN-020',
       [tracer('{{b}}{{a;+}}x', '{{a}}x + {{b}}', '({{a}})*x+({{b}})', [var('a', '2..4;±'), var('b', '1..5;±')], '1', '{{eval:a+b}}',
               'Le coefficient directeur est ${{a}}$ : quand on avance de $1$, on {{if:a>0|monte|descend}} de ${{eval:abs(a)}}$.', ['a != b', 'abs(a+b) <= 6'])],
       [{'a': -2, 'b': 3}],
       [spec('juste', 0, ['0;3/1;1'], 'correct', {'a': -2, 'b': 3}), spec('deux autres points', 0, ['-1;5/3;-3'], 'correct', {'a': -2, 'b': 3}),
        spec('nombres échangés : y = 3x − 2', 0, ['0;-2/1;1'], 'incorrect', {'a': -2, 'b': 3}), spec('signe', 0, ['0;3/1;5'], 'incorrect', {'a': -2, 'b': 3})], delay=75)
modele('O10b-tracer-fraction', 'Tracer la droite d\'une fonction affine : cas 2', 'Coefficient fractionnaire.', '1GEN-020',
       [tracer(FR + 'x{{b;+}}', '{{k}}/{{q}}x + {{b}}', '({{k}})/({{q}})*x+({{b}})', [var('q', '2..4'), var('k', '1..5;±'), var('b', '1..4;±')], '{{q}}', '{{eval:b+k}}',
               'Le coefficient directeur est $' + FR + '$ : quand on avance de ${{q}}$, on ' + MONTE + '.', ['gcd(abs(k),q) == 1', 'abs(b+k) <= 6'])],
       [{'q': 3, 'k': -2, 'b': 1}],
       [spec('juste', 0, ['0;1/3;-1'], 'correct', {'q': 3, 'k': -2, 'b': 1}), spec('deux autres points', 0, ['-3;3/6;-3'], 'correct', {'q': 3, 'k': -2, 'b': 1}),
        spec('fraction renversée', 0, ['0;1/2;-2'], 'incorrect', {'q': 3, 'k': -2, 'b': 1}), spec('signe', 0, ['0;1/3;3'], 'incorrect', {'q': 3, 'k': -2, 'b': 1})], delay=75)

# --- Objectif 11 : image et antécédent --------------------------------------------------------------------
LD = 'La droite ci-dessous représente une fonction affine $f$.\n\n'


def droite(a='{{a}}', deux=1):
    return courbe(SIX, f'f(x) = ({a})*x+({{{{b}}}})   bleu   nom={CF}', 'Droite représentant f ; elle passe par (0 ; {{b}}) et ({{c}} ; {{y}}).')


VI = [[var('a', '1..3;±'), var('b', '-4..4'), var('c', '1..5;±'), var('y', 'eval:a*c+b')],
      [var('a', '-1.5|-0.5|0.5|1.5'), var('b', '-3..3'), var('c', '-4|-2|2|4'), var('y', 'eval:a*c+b')]]
DEDANS = ['abs(y) <= 5']
modele('O11a-lire-image', 'Lire une image sur la droite d\'une fonction affine', 'Coefficient entier, puis demi-entier.', '1GEN-051',
       [variation(LD + droite() + '\n\n$f({{c}})=?$', v,
                  [case('{{y}}', [err('{{b}}', 'Ordonnée à l\'origine', 'Tu as lu l\'image de $0$ : pars de l\'abscisse ${{c}}$.'), err('{{eval:-y}}', 'Signe', 'Vérifie le signe de l\'ordonnée lue.'),
                                  err('{{eval:(c-b)/a}}', 'Antécédent lu', 'Tu as lu un antécédent : pars de l\'abscisse ${{c}}$, puis lis l\'ordonnée.')])],
                  ['Le point de la droite d\'abscisse ${{c}}$ a pour ordonnée ${{y}}$ : $f({{c}})={{y}}$.'], 'Une image se lit sur l\'axe des ordonnées : pars de l\'abscisse ${{c}}$.',
                  DEDANS + distinctes('y', 'b', '-y', '(c-b)/a')) for v in VI],
       [{'a': 2, 'b': -1, 'c': 2}, {'a': -0.5, 'b': 3, 'c': -4}], delay=30)
modele('O11b-lire-antecedent', 'Lire un antécédent sur la droite d\'une fonction affine', 'Coefficient entier, puis demi-entier.', '1GEN-051',
       [variation(LD + droite() + '\n\nL\'antécédent de ${{y}}$ par $f$ est $?$.', v,
                  [case('{{c}}', [err('{{eval:a*y+b}}', 'Image lue', 'Tu as lu une image : pars de l\'ordonnée ${{y}}$, puis lis l\'abscisse.'), err('{{eval:-c}}', 'Signe', 'Vérifie le signe de l\'abscisse lue.'),
                                  err('{{b}}', 'Ordonnée à l\'origine', 'Tu as lu l\'image de $0$ : cherche le point d\'ordonnée ${{y}}$.')])],
                  ['Le point de la droite d\'ordonnée ${{y}}$ a pour abscisse ${{c}}$ : l\'antécédent de ${{y}}$ est ${{c}}$.'], 'Un antécédent se lit sur l\'axe des abscisses : pars de l\'ordonnée ${{y}}$.',
                  DEDANS + distinctes('c', 'a*y+b', '-c', 'b')) for v in VI],
       [{'a': 2, 'b': -1, 'c': 2}, {'a': -0.5, 'b': 3, 'c': -4}], delay=30)

# --- Objectif 12 : expression à partir de la droite ---------------------------------------------------------
modele('O12a-expression-droite', 'Trouver l\'expression d\'une fonction affine à partir de sa droite', 'Coefficient fractionnaire.', '1GEN-051',
       [variation(LD + courbe(SIX, 'f(x) = ({{k}})/({{q}})*x+({{b}})   bleu   nom=' + CF, 'Droite représentant f ; elle passe par (0 ; {{b}}) et ({{q}} ; {{eval:b+k}}).') + '\n\n$f(x)=?$',
                  [var('q', '2..3'), var('k', '1..5;±'), var('b', '1..4;±')],
                  [case('{{if:k<0|-}}\\frac{ {{eval:abs(k)}} }{ {{q}} }x{{b;+}}', [err('\\frac{ {{q}} }{ {{k}} }x{{b;+}}', 'Fraction renversée', 'Le coefficient directeur est la montée divisée par l\'avancée.'),
                                                             err('\\frac{ {{eval:-k}} }{ {{q}} }x{{b;+}}', 'Signe', 'Regarde si la droite monte ou descend.'),
                                                             err('{{b}}x+\\frac{ {{k}} }{ {{q}} }', 'Nombres échangés', 'C\'est le coefficient directeur qui multiplie $x$.')], LIB)],
                  ['La droite coupe l\'axe des ordonnées au point d\'ordonnée ${{b}}$ : l\'ordonnée à l\'origine est ${{b}}$.',
                   'Quand on avance de ${{q}}$, on ' + MONTE + ' : le coefficient directeur est $' + FR + '$.', '$f(x)=' + FR + 'x{{b;+}}$.'],
                  'Cherche deux points de la droite placés sur des nœuds du quadrillage.', ['gcd(abs(k),q) == 1', 'abs(b+k) <= 5'])],
       [[{'q': 3, 'k': -2, 'b': 1}, {'q': 2, 'k': 3, 'b': -4}]], delay=75)

# --- Objectif 13 : sens de variation ---------------------------------------------------------------------------
O13 = ['croissante', 'décroissante', 'ni croissante, ni décroissante']
N13 = ['Croissante', 'Décroissante', 'Ni l\'une ni l\'autre']


def sens(definition, juste, messages, variables, etapes, hint, conditions=None):
    return qcm(definition + '\n\nLa fonction $f$ est :', O13, juste, {i: (N13[i], m) for i, m in messages.items() if i != juste}, variables, etapes, hint, conditions)


MF = {0: 'Le nombre qui multiplie $x$ est négatif.', 1: 'Le nombre qui multiplie $x$ est positif.', 2: 'Une fonction affine garde toujours le même sens.'}
HF = 'Quel nombre multiplie $x$ ? Son signe décide.'
DEFF = 'La fonction $f$ est définie par $f(x)=%s$.'
modele('O13a-sens-formule', 'Donner le sens de variation d\'une fonction affine : cas 1', 'Par la formule.', '1GEN-051',
       [sens(DEFF % '{{b}}-{{a}}x', 1, MF, [var('a', '2..9'), var('b', '10..60')], ['Le coefficient directeur est $-{{a}}$, négatif : $f$ est décroissante.'], HF),
        sens(DEFF % '-{{b}}+{{a}}x', 0, MF, [var('a', '2..9'), var('b', '10..60')], ['Le coefficient directeur est ${{a}}$, positif : $f$ est croissante.'], HF),
        sens(DEFF % '-{{a}}(x-{{b}})', 1, MF, [var('a', '2..9'), var('b', '2..9')], ['$f(x)=-{{a}}x+{{eval:a*b}}$ : le coefficient directeur est $-{{a}}$, négatif. $f$ est décroissante.'], 'Développe : quel nombre multiplie $x$ ?')],
       [{'a': 3, 'b': 40}, {'a': 3, 'b': 40}, {'a': 3, 'b': 5}], delay=30)
MI = {0: 'Range les deux nombres dans l\'ordre, puis compare leurs images.', 1: 'Range les deux nombres dans l\'ordre, puis compare leurs images.', 2: MF[2]}
HI = 'Quand $x$ augmente, l\'image augmente-t-elle ou diminue-t-elle ?'
V13 = [var('p', '-6..2'), var('d', '2..7'), var('m', 'eval:p+d'), var('c', '-9..9'), var('h', '3..12')]
D13 = 'La fonction $f$ est affine, avec $f({{m}})=%s$ et $f({{p}})={{c}}$.'
modele('O13b-sens-deux-images', 'Donner le sens de variation d\'une fonction affine : cas 2', 'Par deux images.', '1GEN-051',
       [sens(D13 % '{{eval:c+h}}', 0, MI, V13, ['De ${{p}}$ à ${{m}}$, $x$ augmente. L\'image passe de ${{c}}$ à ${{eval:c+h}}$ : elle augmente, donc $f$ est croissante.'], HI),
        sens(D13 % '{{eval:c-h}}', 1, MI, V13, ['De ${{p}}$ à ${{m}}$, $x$ augmente. L\'image passe de ${{c}}$ à ${{eval:c-h}}$ : elle diminue, donc $f$ est décroissante.'], HI)],
       [{'p': -2, 'd': 5, 'c': 1, 'h': 4}] * 2, delay=40)
