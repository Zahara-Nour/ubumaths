"""Écrit les modèles neufs des objectifs « Racines et factorisation » (5 à 11) du second degré de 1re spé.

Paquets validés par David le 2026-12-27 : docs/wip/objectifs-chapitre-progress.md, « Les deux paquets ».
Les modèles publiés d'où viennent les variations (1b1a6d7b, 604f83b7, 34833ca9, aab8e41c, 0dee4515,
88a4432e) restent en place : ils servent à d'autres chapitres ou à des séries.

- « Factorise, si c'est possible » : même énoncé et même bouton « pas factorisable » dans les quatre
  modèles « me tester » de l'objectif 8, pour ne pas souffler le cas.
- Discriminant (objectif 9) : a, b, c impairs, donc Δ = b² + 4ac ≡ 5 (mod 8), jamais un carré.
- Titres « cas 1 » à « cas 4 » (objectifs 8 et 9) : un titre ne doit pas donner la réponse ; le cas est dans
  la description.
- Racines dans l'ordre libre (`orderIndependent`) : pas d'erreurs prévues, le juge les ignore.

Usage : python3 docs/wip/questions/objectifs-second-degre-racines.py scripts/questions/1spe-objectifs-second-degre-racines
"""
import sys

from objectifs_second_degre_commun import IMPOSSIBLE, X, case, dossier, err, spec, var, variation

SD = 'Fonctions > Second degré'
SP = SD + ' > somme et produit des racines'
ecrire = dossier(sys.argv[1], SD)
A = '{{if:a==1||{{if:a==-1|-|{{a}}}}}}'
FACT = {'pattern': 'u*($x+v)*($x+w)'}
CARRE = {'pattern': 'u*($x+v)^2'}
B = 'eval:-a*(r+s)'
C = 'eval:a*r*s'
M_SIGNES = 'Attention aux signes : le facteur qui s\'annule en un nombre est $x$ moins ce nombre.'
M_A = 'Tu as oublié le coefficient de $x^2$ devant les parenthèses.'


def choix(options, plusieurs=False):
    return '```choix\n' + ('plusieurs: oui\n' if plusieurs else '') + ''.join('- ' + o + '\n' for o in options) + '```'


# --- Objectif 5 -------------------------------------------------------------------------------
M_CARRE = 'Vérifie le terme en $x^2$ : le carré de ${{t;()}}$ est ${{eval:t^2}}$.'
M_BX = 'Attention au signe du terme en $x$.'


def verifier(racine):
    valeur = 'eval:a*t^2+b*t+c'
    return variation(
        'Soit $P(x)={{eval:a*x^2+b*x+c}}$.\n\n$P({{t}})=?$\n\nDonc ${{t}}$ :\n\n'
        + choix(['est une racine de $P$', "n'est pas une racine de $P$"]),
        [X, var('a', '1..3;±'), var('t', '2..4;±'), var('s', '1..5;±'),
         var('k', '0' if racine else '1..6;±'), var('b', 'eval:-a*(t+s)'), var('c', 'eval:a*t*s+k'),
         var('y', valeur)],
        [case('{{y}}', [err('{{eval:a*t^2-b*t+c}}', 'Signe du terme en x', M_BX),
                        err('{{eval:-a*t^2+b*t+c}}', 'Signe du terme en x²', M_CARRE),
                        err('{{eval:2*a*t+b*t+c}}', 'Double au lieu du carré', M_CARRE)]),
         case('0' if racine else '1',
              [err('1', 'Conclusion inversée', "Un nombre est une racine quand son image est nulle.") if racine
               else err('0', 'Conclusion inversée', "Un nombre est une racine seulement quand son image est nulle.")])],
        ['$P({{t}})={{if:a==1||{{if:a==-1|-|{{a}}\\times}}}}{{t;()}}^2{{eval:b;+}}\\times{{t;()}}{{eval:c;+}}'
         '={{eval:a*t^2}}{{eval:b*t;+}}{{eval:c;+}}={{y}}$.',
         "L'image est nulle : ${{t}}$ est une racine de $P$." if racine
         else "L'image n'est pas nulle : ${{t}}$ n'est pas une racine de $P$."],
        'Remplace $x$ par ${{t}}$, avec des parenthèses si le nombre est négatif.', ['t + s != 0', 'c != 0'])


v1 = {'a': 2, 't': 3, 's': -1, 'k': 0, 'b': -4, 'c': -6, 'y': 0}
v2 = {'a': 2, 't': 3, 's': -1, 'k': 2, 'b': -4, 'c': -4, 'y': 2}
M1 = 'Vérifie le terme en $x^2$ : le carré de $3$ est $9$.'
ecrire('O5-calculer-puis-conclure', "Vérifier qu'un nombre est une racine, par le calcul",
       "Calculer P(t), puis dire si t est une racine.", '1SPE-253',
       [verifier(True), verifier(False)],
       [spec('racine', 0, ['0', '0'], 'correct', v1),
        spec('conclusion inversée', 0, ['0', '1'], 'incorrect', v1),
        spec('signe du terme en x', 0, ['24', '1'], 'incorrect', v1),
        spec('pas racine', 1, ['2', '1'], 'correct', v2),
        spec('conclusion inversée', 1, ['2', '0'], 'incorrect', v2),
        spec('signe du terme en x²', 1, ['-34', '1'], 'incorrect', v2)])

# --- Objectif 6 -------------------------------------------------------------------------------
LIBRE = {'orderIndependent': True}
RACINES = 'Les racines de $P(x)=%s$ sont $?$ et $?$.'
H6 = "Un produit est nul quand l'un de ses facteurs est nul."
v = {'a': 2, 'r': 3, 's': -5}
ecrire('O6a-racines-facteur-devant', 'Lire les racines, avec un nombre devant',
       'a(x − r)(x − s) : le facteur devant ne donne pas de racine.', '1SPE-244',
       [variation(RACINES % '{{a}}(x{{eval:-r;+}})(x{{eval:-s;+}})',
                  [var('a', '2..5;±'), var('r', '1..9;±'), var('s', '1..9;±')], [case('{{r}}'), case('{{s}}')],
                  ["${{a}}$ n'est pas nul : $P(x)=0$ si et seulement si l'une des parenthèses est nulle.",
                   '$x{{eval:-r;+}}=0\\iff x={{r}}$ et $x{{eval:-s;+}}=0\\iff x={{s}}$.'], H6,
                  ['r != s && r != -s'])],
       [spec('2(x−3)(x+5)', 0, ['3', '-5'], 'correct', v), spec('ordre libre', 0, ['-5', '3'], 'correct', v),
        spec('signes', 0, ['-3', '5'], 'incorrect', v), spec('facteur pris pour une racine', 0, ['2', '3'], 'incorrect', v)],
       options=LIBRE, delay=30)
v = {'a': 2, 'b': 3}
ecrire('O6b-racines-x-en-facteur', 'Lire les racines, avec x en facteur',
       'x(ax + ab) : 0 est une racine.', '1SPE-244',
       [variation(RACINES % 'x({{a}}x{{eval:a*b;+}})',
                  [var('a', '2..5'), var('b', '1..6;±')], [case('0'), case('{{eval:-b}}')],
                  ['Le premier facteur est nul quand $x=0$.',
                   '${{a}}x{{eval:a*b;+}}=0\\iff x=\\dfrac{ {{eval:-a*b}} }{ {{a}} }={{eval:-b}}$.'], H6)],
       [spec('x(2x+6)', 0, ['0', '-3'], 'correct', v), spec('ordre libre', 0, ['-3', '0'], 'correct', v),
        spec('nombre lu dans la parenthèse', 0, ['0', '-6'], 'incorrect', v), spec('signe', 0, ['0', '3'], 'incorrect', v)],
       options=LIBRE, delay=40)
v = {'p': 3, 'q': 2, 's': -4}
ecrire('O6c-racines-fraction', 'Lire les racines, avec une fraction',
       '(px − q)(x − s) : une racine est une fraction.', '1SPE-244',
       [variation(RACINES % '({{p}}x{{eval:-q;+}})(x{{eval:-s;+}})',
                  [var('p', '2..5'), var('q', '1..9;±'), var('s', '1..6;±')],
                  [dict(case('{{eval:q/p}}'), acceptDecimal=True), dict(case('{{s}}'), acceptDecimal=True)],
                  ['${{p}}x{{eval:-q;+}}=0\\iff x={{eval:q/p}}$.', '$x{{eval:-s;+}}=0\\iff x={{s}}$.'], H6,
                  ['gcd(abs(q),p) == 1'])],
       [spec('(3x−2)(x+4)', 0, ['\\frac{2}{3}', '-4'], 'correct', v),
        spec('ordre libre', 0, ['-4', '\\frac{2}{3}'], 'correct', v),
        spec('nombre lu dans la parenthèse', 0, ['2', '-4'], 'incorrect', v),
        spec('fraction inversée', 0, ['\\frac{3}{2}', '-4'], 'incorrect', v)],
       options=LIBRE, delay=45)
v = {'a': 2, 'b': -3, 'c': 5}
E6 = ['${{a}}x{{eval:a*b;+}}=0\\iff x=\\dfrac{ {{eval:-a*b}} }{ {{a}} }={{eval:-b}}$.', '$x{{eval:c;+}}=0\\iff x={{eval:-c}}$.']
V6 = [var('a', '2..5;±'), var('b', '1..5;±'), var('c', '1..5;±')]
ecrire('O6d-racines-facteur-dedans', 'Lire les racines, coefficient dans une parenthèse',
       '(ax + ab)(x + c), dans les deux ordres : racines entières.', '1SPE-244',
       [variation(RACINES % '({{a}}x{{eval:a*b;+}})(x{{eval:c;+}})', V6, [case('{{eval:-b}}'), case('{{eval:-c}}')], E6, H6,
                  ['abs(b) != abs(c)']),
        variation(RACINES % '(x{{eval:c;+}})({{a}}x{{eval:a*b;+}})', V6, [case('{{eval:-c}}'), case('{{eval:-b}}')],
                  E6[::-1], H6, ['abs(b) != abs(c)'])],
       [spec('(2x−6)(x+5)', 0, ['3', '-5'], 'correct', v), spec('nombre lu', 0, ['6', '-5'], 'incorrect', v),
        spec('(x+5)(2x−6)', 1, ['-5', '3'], 'correct', v), spec('signes', 1, ['5', '-3'], 'incorrect', v)],
       options=LIBRE, delay=40)

# --- Objectif 7 -------------------------------------------------------------------------------
M7 = ['Le produit des racines vaut $\\dfrac{c}{a}$ : il reste à diviser par la racine connue.',
      'Attention au signe : vérifie avec le produit des racines.',
      'Pense à diviser aussi par le coefficient de $x^2$.']
v = {'a': 2, 'r': 3, 's': -4, 'b': 2, 'c': -24}
ecrire('O7-autre-racine', "Trouver l'autre racine", "Une racine entière est donnée ; la méthode n'est pas dite.",
       '1SPE-383',
       [variation("Le nombre ${{r}}$ est une racine de $P(x)={{eval:a*x^2+b*x+c}}$. L'autre racine est $?$.",
                  [X, var('a', '1..3;±'), var('r', '1..4;±'), var('s', '1..6;±'), var('b', B), var('c', C)],
                  [case('{{s}}', [err('{{eval:c/a}}', 'Produit des racines donné', M7[0]),
                                  err('{{eval:-s}}', 'Signe', M7[1]),
                                  err('{{eval:c/r}}', 'Coefficient de x² oublié', M7[2])])],
                  ['Le produit des racines vaut $\\dfrac{c}{a}={{if:a==1||\\dfrac{ {{c}} }{ {{a}} }=}}{{eval:c/a}}$.',
                   "L'autre racine est ${{eval:c/a}}\\div{{r;()}}={{s}}$."],
                  'Que vaut le produit des deux racines ?', ['r != s && r != -s'])],
       [spec('racines 3 et −4', 0, '-4', 'correct', v), spec('produit donné', 0, '-12', 'incorrect', v, M7[0]),
        spec('signe', 0, '4', 'incorrect', v, M7[1]), spec('a oublié', 0, '-8', 'incorrect', v, M7[2])],
       noeud=SP, level=2)

# --- Objectif 8 : me tester -------------------------------------------------------------------
SI = "Factorise, si c'est possible, $P(x)={{eval:a*x^2+b*x+c}}$.\n\n$P(x)=?$"
PAS = 'pas factorisable'
H8 = 'Combien de racines ? Le signe du discriminant le dit.'
DELTA = '$\\Delta={{b;()}}^2-4\\times{{a;()}}\\times{{c;()}}={{eval:b^2-4*a*c}}$'
F2 = A + '(x{{eval:-r;+}})(x{{eval:-s;+}})'
F2S = A + '(x{{eval:r;+}})(x{{eval:s;+}})'
VRS = [X, var('r', '-6..6'), var('s', '-6..6'), var('b', B), var('c', C)]
CRS = ['r < s', 'r != 0', 's != 0', 'r != -s']
DEUX = [DELTA + ' : deux racines, ${{r}}$ et ${{s}}$.', 'Donc $P(x)=' + F2 + '$.']
v = {'a': 1, 'r': 2, 's': 3, 'b': -5, 'c': 6}
ecrire('O8a-factoriser-unitaire', 'Factoriser si possible : cas 1', 'a = 1, racines entières.', '1SPE-253',
       [variation(SI, [var('a', '1')] + VRS, [case(F2, [err(F2S, 'Signes des racines', M_SIGNES)], FACT, PAS)],
                  DEUX, H8, CRS)],
       [spec('(x−2)(x−3)', 0, '(x-2)(x-3)', 'correct', v), spec('ordre', 0, '(x-3)(x-2)', 'correct', v),
        spec('signes', 0, '(x+2)(x+3)', 'incorrect', v, M_SIGNES), spec('bouton', 0, IMPOSSIBLE, 'incorrect', v),
        spec('énoncé recopié', 0, 'x^2-5x+6', 'bad_form', v)], level=2, delay=90)
v = {'a': 2, 'r': -1, 's': 3, 'b': -4, 'c': -6}
ecrire('O8b-factoriser-coefficient', 'Factoriser si possible : cas 2',
       'a ≠ 1, racines entières.', '1SPE-253',
       [variation(SI, [var('a', '2|3|-2|-3')] + VRS,
                  [case(F2, [err('(x{{eval:-r;+}})(x{{eval:-s;+}})', 'Coefficient oublié', M_A),
                             err(F2S, 'Signes des racines', M_SIGNES)], FACT, PAS)], DEUX, H8, CRS)],
       [spec('2(x+1)(x−3)', 0, '2(x+1)(x-3)', 'correct', v), spec('coefficient oublié', 0, '(x+1)(x-3)', 'incorrect', v, M_A),
        spec('signes', 0, '2(x-1)(x+3)', 'incorrect', v, M_SIGNES), spec('bouton', 0, IMPOSSIBLE, 'incorrect', v),
        spec('factorisation partielle', 0, '2(x^2-2x-3)', 'bad_form', v)], level=2, delay=120)
v = {'a': -3, 'r': 2, 'b': 12, 'c': -12}
FD = A + '(x{{eval:-r;+}})^2'
ecrire('O8c-factoriser-racine-double', 'Factoriser si possible : cas 3', 'Δ = 0, a ≠ 1.', '1SPE-253',
       [variation(SI, [X, var('a', '2|3|-2|-3'), var('r', '1..5;±'), var('b', 'eval:-2*a*r'), var('c', 'eval:a*r^2')],
                  [case(FD, [err('(x{{eval:-r;+}})^2', 'Coefficient oublié', M_A),
                             err(A + '(x{{eval:r;+}})^2', 'Signe de la racine', M_SIGNES)], CARRE, PAS)],
                  [DELTA + ' : une racine double, $-\\dfrac{b}{2a}={{r}}$.', 'Donc $P(x)=' + FD + '$.'], H8)],
       [spec('−3(x−2)²', 0, '-3(x-2)^2', 'correct', v), spec('coefficient oublié', 0, '(x-2)^2', 'incorrect', v, M_A),
        spec('signe', 0, '-3(x+2)^2', 'incorrect', v, M_SIGNES), spec('bouton', 0, IMPOSSIBLE, 'incorrect', v)],
       level=2, delay=90)
v = {'a': 2, 'h': 1, 'k': 2, 'b': -4, 'c': 6}
ecrire('O8d-factoriser-impossible', 'Factoriser si possible : cas 4', 'Δ < 0 : pas factorisable.', '1SPE-253',
       [variation(SI, [X, var('a', '1|2|3|-1|-2|-3'), var('h', '1..5;±'), var('k', '1..6'),
                       var('b', 'eval:-2*a*h'), var('c', 'eval:a*(h^2+k)')],
                  [case('impossible', None, FACT, PAS)],
                  [DELTA + "$<0$ : $P$ n'a pas de racine, il n'est pas factorisable.".replace('$<0$', ', négatif')], H8)],
       [spec('bouton', 0, IMPOSSIBLE, 'correct', v), spec('expression tapée', 0, '2(x-1)(x-3)', 'incorrect', v)],
       level=2, delay=90)

# --- Objectif 8 : m'entraîner -----------------------------------------------------------------
v = {'a': 2, 'r': -3, 's': 1, 'b': 4, 'c': -6}
w = {'a': 3, 'r': 4, 'q': -2, 'b': -10, 'c': -8}
FQ = '{{a}}(x{{eval:-r;+}})(x{{eval:-q/a;+}})'
DONNEES = 'Les racines de $P(x)={{eval:a*x^2+b*x+c}}$ sont ${{r}}$ et $%s$. Sa forme factorisée est $P(x)=?$.'
HF = "Pense au coefficient de $x^2$, puis à un facteur par racine."
ecrire('O8e-factoriser-racines-donnees', 'Factoriser quand les racines sont données', 'Racines entières, puis une fraction.',
       '1SPE-253',
       [variation(DONNEES % '{{s}}', [var('a', '1..3;±')] + VRS,
                  [case(F2, [err('(x{{eval:-r;+}})(x{{eval:-s;+}})', 'Coefficient oublié', M_A),
                             err(F2S, 'Signes des racines', M_SIGNES)], FACT)],
                  ['Le coefficient de $x^2$ est ${{a}}$ : $P(x)=' + F2 + '$.'], HF, CRS),
        variation(DONNEES % '{{eval:q/a}}',
                  [X, var('a', '2|3'), var('r', '1..4;±'), var('q', '1..5;±'), var('b', 'eval:-(a*r+q)'), var('c', 'eval:q*r')],
                  [case(FQ, [err('(x{{eval:-r;+}})(x{{eval:-q/a;+}})', 'Coefficient oublié', M_A),
                             err('{{a}}(x{{eval:r;+}})(x{{eval:q/a;+}})', 'Signes des racines', M_SIGNES)], FACT)],
                  ['Le coefficient de $x^2$ est ${{a}}$ : $P(x)=' + FQ + '$.'], HF, ['mod(q,a) != 0', 'a*r+q != 0'])],
       [spec('2(x+3)(x−1)', 0, '2(x+3)(x-1)', 'correct', v), spec('coefficient oublié', 0, '(x+3)(x-1)', 'incorrect', v, M_A),
        spec('signes', 0, '2(x-3)(x+1)', 'incorrect', v, M_SIGNES),
        spec('fraction', 1, '3(x-4)(x+\\frac{2}{3})', 'correct', w),
        spec('signes', 1, '3(x+4)(x-\\frac{2}{3})', 'incorrect', w, M_SIGNES)], level=1)
v = {'a': -2, 'r': -1, 's': 4, 'b': 6, 'c': 8}
ecrire('O8f-factoriser-racines-a-calculer', 'Factoriser en calculant les racines', 'Discriminant positif, racines entières.',
       '1SPE-253',
       [variation("Calcule d'abord les racines de $P(x)={{eval:a*x^2+b*x+c}}$. Sa forme factorisée est $P(x)=?$.",
                  [var('a', '1..2;±')] + VRS,
                  [case(F2, [err('(x{{eval:-r;+}})(x{{eval:-s;+}})', 'Coefficient oublié', M_A),
                             err(F2S, 'Signes des racines', M_SIGNES)], FACT)], DEUX,
                  'Les racines sont $\\dfrac{-b-\\sqrt{\\Delta} }{2a}$ et $\\dfrac{-b+\\sqrt{\\Delta} }{2a}$.', CRS)],
       [spec('−2(x+1)(x−4)', 0, '-2(x+1)(x-4)', 'correct', v), spec('coefficient oublié', 0, '(x+1)(x-4)', 'incorrect', v, M_A),
        spec('signes', 0, '-2(x-1)(x+4)', 'incorrect', v, M_SIGNES)], level=2, delay=120)
M_RD = 'La racine carrée du discriminant se divise aussi par $2$.'
v = {'h': 2, 'k': 3, 'b': -4, 'c': 1}
FR = '(x{{eval:-h;+}}-\\sqrt{ {{k}} })(x{{eval:-h;+}}+\\sqrt{ {{k}} })'
ecrire('O8g-factoriser-racines-carrees', 'Factoriser avec des racines carrées', 'x² − 2hx + h² − k : racines h ± √k.', '1SPE-253',
       [variation('Avec des valeurs exactes, la forme factorisée de $P(x)={{eval:x^2+b*x+c}}$ est $P(x)=?$.',
                  [X, var('h', '1..5;±'), var('k', '2|3|5|6|7'), var('b', 'eval:-2*h'), var('c', 'eval:h^2-k')],
                  [case(FR, [err('(x{{eval:h;+}}-\\sqrt{ {{k}} })(x{{eval:h;+}}+\\sqrt{ {{k}} })', 'Signes des racines', M_SIGNES),
                             err('(x{{eval:-h;+}}-2\\sqrt{ {{k}} })(x{{eval:-h;+}}+2\\sqrt{ {{k}} })', 'Racine de Δ non divisée', M_RD)])],
                  ['$\\Delta={{b;()}}^2-4\\times{{c;()}}={{eval:4*k}}$ et $\\sqrt{\\Delta}=2\\sqrt{ {{k}} }$ : '
                   'les racines sont ${{h}}-\\sqrt{ {{k}} }$ et ${{h}}+\\sqrt{ {{k}} }$.', 'Donc $P(x)=' + FR + '$.'],
                  "Calcule les racines avec le discriminant, sans les arrondir.")],
       [spec('x²−4x+1', 0, '(x-2-\\sqrt{3})(x-2+\\sqrt{3})', 'correct', v),
        spec('signes', 0, '(x+2-\\sqrt{3})(x+2+\\sqrt{3})', 'incorrect', v, M_SIGNES),
        spec('√Δ non divisé', 0, '(x-2-2\\sqrt{3})(x-2+2\\sqrt{3})', 'incorrect', v, M_RD)], level=3, delay=120)
M_ID = ["Développe pour vérifier : le signe du terme en $x$ ne correspond pas.",
        'Ce produit ne contient pas de terme en $x$ : une autre identité convient.',
        "Ce carré contient un terme en $x$, absent ici : une autre identité convient.", 'Tu as oublié le facteur commun.']
K = '{{if:k==1||{{k}}}}'
HI = 'Quelle identité remarquable reconnais-tu, une fois le facteur commun sorti ?'
ecrire('O8h-factoriser-identite', 'Factoriser avec une identité remarquable', 'Carré, puis différence de deux carrés.', '1SPE-253',
       [variation('$$x^2{{eval:-2*r;+}}x{{eval:r^2;+}}=?$$', [var('r', '1..9;±')],
                  [case('(x{{eval:-r;+}})^2', [err('(x{{eval:r;+}})^2', 'Signe dans le carré', M_ID[0]),
                                               err('(x{{eval:-r;+}})(x{{eval:r;+}})', 'Identités confondues', M_ID[1])], CARRE)],
                  ['On reconnaît un carré : le terme en $x$ est le double produit de $x$ et de ${{eval:abs(r)}}$.',
                   '$x^2{{eval:-2*r;+}}x{{eval:r^2;+}}=(x{{eval:-r;+}})^2$.'], HI),
        variation('$$' + K + 'x^2-{{eval:k*r^2}}=?$$', [var('k', '1..3'), var('r', '1..9')],
                  [case(K + '(x-{{r}})(x+{{r}})', [err(K + '(x-{{r}})^2', 'Carré au lieu du produit', M_ID[2]),
                                                   err('(x-{{r}})(x+{{r}})', 'Facteur commun oublié', M_ID[3])], FACT)],
                  ['On reconnaît $a^2-b^2=(a-b)(a+b)${{if:k==1||, après avoir mis ${{k}}$ en facteur}}.',
                   '$' + K + 'x^2-{{eval:k*r^2}}=' + K + '(x-{{r}})(x+{{r}})$.'], HI)],
       [spec('(x−4)²', 0, '(x-4)^2', 'correct', {'r': 4}), spec('signe', 0, '(x+4)^2', 'incorrect', {'r': 4}, M_ID[0]),
        spec('identités confondues', 0, '(x-4)(x+4)', 'incorrect', {'r': 4}, M_ID[1]),
        spec('3(x−2)(x+2)', 1, '3(x-2)(x+2)', 'correct', {'k': 3, 'r': 2}),
        spec('carré', 1, '3(x-2)^2', 'incorrect', {'k': 3, 'r': 2}, M_ID[2]),
        spec('facteur oublié', 1, '(x-2)(x+2)', 'incorrect', {'k': 3, 'r': 2}, M_ID[3])], consigne='Factorise.', level=2)
M_FC = ['Tu as oublié une partie du facteur commun.', 'Attention au signe dans la parenthèse : développe pour vérifier.']
v = {'k': 2, 'm': -3}
ecrire('O8i-factoriser-x-commun', 'Factoriser avec x en facteur commun', 'kx² + kmx = kx(x + m).', '1SPE-253',
       [variation('$${{k}}x^2{{eval:k*m;+}}x=?$$', [var('k', '2..5;±'), var('m', '1..6;±')],
                  [case('{{k}}x(x{{eval:m;+}})', [err('x(x{{eval:m;+}})', 'Coefficient oublié', M_FC[0]),
                                                  err('{{k}}x(x{{eval:-m;+}})', 'Signe', M_FC[1])])],
                  ['${{k}}x$ est un facteur commun aux deux termes.', '${{k}}x^2{{eval:k*m;+}}x={{k}}x(x{{eval:m;+}})$.'],
                  'Quel facteur les deux termes ont-ils en commun ?')],
       [spec('2x(x−3)', 0, '2x(x-3)', 'correct', v), spec('coefficient oublié', 0, 'x(x-3)', 'incorrect', v, M_FC[0]),
        spec('signe', 0, '2x(x+3)', 'incorrect', v, M_FC[1])], consigne='Factorise.')
v = {'r': -2, 's': 5}
ecrire('O8j-somme-et-produit-donnes', 'Trouver deux entiers de somme et de produit donnés', 'La recherche qui sert à factoriser x² + bx + c.',
       '1SPE-258',
       [variation('Deux entiers ont pour somme ${{eval:r+s}}$ et pour produit ${{eval:r*s}}$. Ce sont $?$ et $?$.',
                  [var('r', '-7..8'), var('s', '-6..9')], [case('{{r}}'), case('{{s}}')],
                  ['On cherche les produits de deux entiers égaux à ${{eval:r*s}}$, puis on garde celui qui a la bonne somme.',
                   '${{r}}+{{s;()}}={{eval:r+s}}$ et ${{r;()}}\\times{{s;()}}={{eval:r*s}}$.'],
                  'Commence par le produit : son signe dit si les deux entiers sont de même signe.',
                  ['r < s', 'r != 0', 's != 0', 'r != -s'])],
       [spec('−2 et 5', 0, ['-2', '5'], 'correct', v), spec('ordre libre', 0, ['5', '-2'], 'correct', v),
        spec('signes', 0, ['2', '-5'], 'incorrect', v)], options=LIBRE, noeud=SP)

# --- Objectif 9 -------------------------------------------------------------------------------
METH = ['reconnaître une identité remarquable', 'mettre $x$ en facteur',
        'chercher deux entiers de somme et de produit connus', 'calculer le discriminant']
M9 = ["Regarde les termes : ils ne forment pas une identité remarquable.",
      "Il y a un terme constant : $x$ n'est pas un facteur commun.",
      'Cette recherche ne donne rien de simple ici.',
      'Le discriminant marcherait, mais une autre méthode va plus vite.']


def rapide(nom, titre, bon, messages, variations_, specs_):
    ordre = [bon] + [i for i in range(4) if i != bon]
    erreurs = [err(str(p + 1), METH[i][0].upper() + METH[i][1:].replace('$', ''), messages.get(i, M9[i]))
               for p, i in enumerate(ordre[1:])]
    ecrire(nom, titre, 'Quatre méthodes, les mêmes dans les quatre modèles.', '1SPE-253',
           [variation('La méthode la plus rapide pour factoriser $P(x)=%s$ est de :\n\n' % f + choix([METH[i] for i in ordre]),
                      vs, [case('0', erreurs)], [st], 'Regarde quels termes sont présents, et si ce sont des carrés.', cs)
            for f, vs, st, cs in variations_],
           [x for vi, vals in enumerate(specs_) for x in
            [spec('bonne méthode', vi, '0', 'correct', vals)] +
            [spec(e['label'], vi, e['answer'], 'incorrect', vals, e['message']) for e in erreurs]], delay=30)


rapide('O9a-methode-identite', 'Méthode la plus rapide pour factoriser : cas 1', 0,
       {2: "Une identité remarquable donne le résultat sans rien chercher."},
       [('x^2-{{eval:k^2}}', [var('k', '2..9')], '$x^2-{{eval:k^2}}=(x-{{k}})(x+{{k}})$, sans calcul.', []),
        ('{{eval:p^2}}x^2-{{eval:q^2}}', [var('p', '2..5'), var('q', '2..9')],
         '${{eval:p^2}}x^2-{{eval:q^2}}=({{p}}x-{{q}})({{p}}x+{{q}})$, sans calcul.', ['gcd(p,q) == 1'])],
       [{'k': 3}, {'p': 2, 'q': 5}])
rapide('O9b-methode-facteur-commun', 'Méthode la plus rapide pour factoriser : cas 2', 1,
       {2: 'Le terme constant est nul : la factorisation est immédiate autrement.'},
       [('{{a}}x^2-{{b}}x', [var('a', '2..5'), var('b', '2..9')], '$P(x)=x({{a}}x-{{b}})$ : le terme constant est nul.', [])],
       [{'a': 3, 'b': 5}])
rapide('O9c-methode-deux-entiers', 'Méthode la plus rapide pour factoriser : cas 3', 2, {},
       [('x^2-{{eval:r+s}}x+{{eval:r*s}}', [var('r', '1..4'), var('s', '5..8')],
         'Deux entiers de somme ${{eval:r+s}}$ et de produit ${{eval:r*s}}$ : ${{r}}$ et ${{s}}$. Donc $P(x)=(x-{{r}})(x-{{s}})$.',
         ['r*s != 16 || r+s != 10'])],
       [{'r': 2, 's': 5}])
rapide('O9d-methode-discriminant', 'Méthode la plus rapide pour factoriser : cas 4', 3,
       {2: "Le coefficient de $x^2$ n'est pas $1$, et les racines ne sont pas entières."},
       [('{{a}}x^2{{eval:b;+}}x-{{c}}', [var('a', '3|5|7'), var('b', '3|5|7|-3|-5|-7'), var('c', '1|3|5')],
         "Aucun terme ne manque, aucune identité n'apparaît : $\\Delta={{eval:b^2+4*a*c}}$, puis les formules.", [])],
       [{'a': 3, 'b': 5, 'c': 1}])

# --- Objectif 10 ------------------------------------------------------------------------------
ecrire = dossier(sys.argv[1], SD + ' > racines')
P2 = '(x{{eval:-r;+}})(x{{eval:-s;+}})'
V10 = [var('r', '-6..5'), var('s', '-5..6')]
M10 = ['Il y en a une infinité : multiplier par un nombre non nul ne change pas les racines.', M_SIGNES,
       'Ajouter une constante change les racines.']
v = {'r': -2, 's': 3}
ecrire('O10a-toutes-les-fonctions', "Trouver toutes les fonctions du second degré qui s'annulent en deux nombres",
       'Choix : la famille a(x − r)(x − s).', '1SPE-252',
       [variation("Les fonctions du second degré qui s'annulent en ${{r}}$ et en ${{s}}$ sont :\n\n"
                  + choix(['toutes les fonctions $x\\mapsto a' + P2 + '$, avec $a\\neq0$', 'la seule fonction $x\\mapsto ' + P2 + '$',
                           'toutes les fonctions $x\\mapsto a(x{{eval:r;+}})(x{{eval:s;+}})$, avec $a\\neq0$',
                           'toutes les fonctions $x\\mapsto ' + P2 + '+a$, avec $a\\neq0$']),
                  V10, [case('0', [err('1', 'Une seule fonction', M10[0]), err('2', 'Signes des racines', M10[1]),
                                   err('3', 'Constante ajoutée', M10[2])])],
                  ["Une telle fonction s'écrit $a" + P2 + "$, et $a$ peut être n'importe quel réel non nul."],
                  'Si une fonction convient, son double convient-il aussi ?', CRS)],
       [spec('famille', 0, '0', 'correct', v)] + [spec(m, 0, str(i + 1), 'incorrect', v, m) for i, m in enumerate(M10)],
       delay=45)
M_ACH = 'Il manque le coefficient de $x^2$ : utilise le point donné pour le trouver.'
v = {'a': 2, 'r': -1, 's': 3, 't': 1, 'y': -8}
ecrire('O10b-fonction-par-un-point', "Trouver la fonction qui s'annule en deux nombres et passe par un point",
       'Racines et un point donnés → a(x − r)(x − s).', '1SPE-252',
       [variation("Une fonction $f$ du second degré s'annule en ${{r}}$ et en ${{s}}$, et sa courbe passe par $A({{t}}\\,;{{y}})$.\n\n"
                  'Sa forme factorisée est $f(x)=?$.',
                  [X, var('a', '2..3;±'), var('r', '-4..3'), var('s', '-3..4'), var('t', '-5..5'),
                   var('y', 'eval:a*(t-r)*(t-s)')],
                  [case(F2, [err('(x{{eval:-r;+}})(x{{eval:-s;+}})', 'Coefficient non cherché', M_ACH),
                             err(F2S, 'Signes des racines', M_SIGNES)], FACT)],
                  ['$f(x)=a' + P2 + '$, avec $a$ à trouver.',
                   '$f({{t}})={{y}}$ : $a\\times{{eval:t-r;()}}\\times{{eval:t-s;()}}={{y}}$, donc $a={{a}}$.',
                   'Donc $f(x)=' + F2 + '$.'],
                  "Écris $f(x)=a(x-x_1)(x-x_2)$, puis remplace $x$ par l'abscisse du point.",
                  CRS + ['t != r', 't != s'])],
       [spec('2(x+1)(x−3)', 0, '2(x+1)(x-3)', 'correct', v), spec('coefficient non cherché', 0, '(x+1)(x-3)', 'incorrect', v, M_ACH),
        spec('signes', 0, '2(x-1)(x+3)', 'incorrect', v, M_SIGNES), spec('développée', 0, '2x^2-4x-6', 'bad_form', v)],
       level=3, delay=120)
v = {'a': 2, 'r': -1, 's': 3}
ecrire('O10c-fonction-coefficient-donne', "Trouver la fonction qui s'annule en deux nombres, coefficient donné",
       'Racines et a donnés → a(x − r)(x − s).', '1SPE-252',
       [variation("Une fonction $f$ du second degré s'annule en ${{r}}$ et en ${{s}}$, et son coefficient de $x^2$ est ${{a}}$.\n\n"
                  'Sa forme factorisée est $f(x)=?$.', [X, var('a', '2..3;±')] + V10,
                  [case(F2, [err('(x{{eval:-r;+}})(x{{eval:-s;+}})', 'Coefficient oublié', M_A),
                             err(F2S, 'Signes des racines', M_SIGNES)], FACT)],
                  ['$f(x)=a(x-x_1)(x-x_2)$ avec $a={{a}}$ : $f(x)=' + F2 + '$.'], HF, CRS)],
       [spec('2(x+1)(x−3)', 0, '2(x+1)(x-3)', 'correct', v), spec('coefficient oublié', 0, '(x+1)(x-3)', 'incorrect', v, M_A),
        spec('signes', 0, '2(x-1)(x+3)', 'incorrect', v, M_SIGNES)])
M_0 = ["C'est l'image de $0$ : divise-la par le produit des deux parenthèses en $0$.",
       'Attention aux signes en remplaçant $x$ par $0$.']
v = {'a': 2, 'r': -2, 's': 3}
ecrire('O10d-coefficient-par-image-de-zero', "Trouver le coefficient grâce à l'image de 0", 'a(x − r)(x − s) avec f(0) donné → a.', '1SPE-252',
       [variation('La fonction $f(x)=a' + P2 + '$ vérifie $f(0)={{eval:a*r*s}}$. Donc $a=?$.', [var('a', '1..3;±')] + V10,
                  [case('{{a}}', [err('{{eval:a*r*s}}', 'Image de 0 recopiée', M_0[0]), err('{{eval:-a}}', 'Signe', M_0[1])])],
                  ['$f(0)=a\\times{{eval:-r;()}}\\times{{eval:-s;()}}={{eval:r*s}}a$.', '${{eval:r*s}}a={{eval:a*r*s}}$, donc $a={{a}}$.'],
                  "Remplace $x$ par $0$ dans l'expression de $f$.", CRS + ['abs(r*s) != 1'])],
       [spec('a = 2', 0, '2', 'correct', v), spec('image recopiée', 0, '-12', 'incorrect', v, M_0[0]),
        spec('signe', 0, '-2', 'incorrect', v, M_0[1])])

# --- Objectif 11 ------------------------------------------------------------------------------
M_S = ['Attention au signe : la somme des racines est $-\\dfrac{b}{a}$.', "C'est le produit des racines, pas leur somme.",
       'Pense à diviser par le coefficient de $x^2$.']
M_P = ['Attention au signe : le produit des racines est $\\dfrac{c}{a}$.', "C'est la somme des racines, pas leur produit.", M_S[2]]
v1 = {'a': 1, 'b': -5, 'c': 3}
v2 = {'a': 2, 'b': -7, 'c': 3}


def relation(nom, titre, somme, unitaire, point, reponses):
    juste, signe, autre, nu = (('{{eval:-b/a}}', '{{eval:b/a}}', '{{eval:c/a}}', '{{eval:-b}}') if somme else
                               ('{{eval:c/a}}', '{{eval:-c/a}}', '{{eval:-b/a}}', '{{c}}'))
    m = M_S if somme else M_P
    erreurs = [err(signe, 'Signe', m[0]), err(autre, 'Somme et produit confondus', m[1])]
    if not unitaire:
        erreurs.append(err(nu, 'Division oubliée', m[2]))
    vals = v1 if unitaire else v2
    mot, formule = ('somme', '-\\dfrac{b}{a}') if somme else ('produit', '\\dfrac{c}{a}')
    ecrire(nom, titre, ('x² seul.' if unitaire else 'Coefficient devant x² : fractions.'), point,
           [variation('Les deux racines de $P(x)={{eval:a*x^2+b*x+c}}$ ont pour ' + mot + ' $?$.',
                      [X, var('a', '1' if unitaire else '2..5;±'), var('b', '1..9;±'), var('c', '1..9;±')],
                      [dict(case(juste, erreurs), acceptDecimal=True)],
                      ['Quand il y a deux racines, leur ' + mot + ' est $' + formule + '=' + juste + '$.'],
                      'Il y a une formule avec les coefficients : pas besoin de calculer les racines.', ['b^2-4*a*c > 0'])],
           [spec(d, 0, r, 'correct' if i == 0 else 'incorrect', vals, None if i == 0 else m[i - 1])
            for i, (d, r) in enumerate(zip(['juste', 'signe', 'confusion', 'division oubliée'], reponses))],
           noeud=SP, delay=40)


relation('O11a-somme-des-racines', 'Donner la somme des racines, coefficient devant x²', True, False, '1SPE-245',
         ['\\frac{7}{2}', '-\\frac{7}{2}', '\\frac{3}{2}', '7'])
relation('O11b-produit-des-racines', 'Donner le produit des racines, coefficient devant x²', False, False, '1SPE-383',
         ['\\frac{3}{2}', '-\\frac{3}{2}', '\\frac{7}{2}', '3'])
relation('O11c-somme-unitaire', 'Donner la somme des racines, x² seul', True, True, '1SPE-245', ['5', '-5', '3'])
relation('O11d-produit-unitaire', 'Donner le produit des racines, x² seul', False, True, '1SPE-383', ['3', '-3', '5'])
