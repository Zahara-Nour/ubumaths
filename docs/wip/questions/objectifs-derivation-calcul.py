"""Écrit les modèles neufs des objectifs « Calculer une dérivée » (12 à 18) de la dérivation, 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-derivation-progress.md.
Les modèles publiés d'où viennent les variations servent à la Préparation de Terminale : ils restent tels quels.
Objectif 17 : les quatre mêmes formules proposées dans les quatre modèles.

Usage : python3 docs/wip/questions/objectifs-derivation-calcul.py scripts/questions/1spe-objectifs-derivation-calcul
"""
import sys

from objectifs_derivation_commun import DERIV, ETAT, WARN, V, X, case, choix, dec, err, etapes, groupe, reprendre, var

OP, FD, ND = DERIV + 'opérations sur les dérivées', DERIV + 'fonctions dérivées', DERIV + 'nombre dérivé'
modele = groupe(sys.argv[1], OP)
FP = "\n\n$f'(x)=?$"

# --- Objectif 12 ------------------------------------------------------------------------------
M_EXP = "L'exposant baisse de $1$ quand on dérive."
modele('O12a-deriver-kxn', 'Dériver une puissance : cas 1', 'kxⁿ, n entier positif.', '1SPE-266',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{k}}x^{ {{n}} }$.' + FP, [var('k', '2..9;±'), var('n', '3..6')],
          [case('{{eval:k*n}}x^{ {{eval:n-1}} }', [err('{{eval:k*n}}x^{ {{n}} }', 'Exposant gardé', M_EXP),
                                                   err('{{k}}x^{ {{eval:n-1}} }', 'Facteur n oublié', "L'ancien exposant descend en facteur."),
                                                   err('{{n}}x^{ {{eval:n-1}} }', 'Coefficient oublié', 'Le coefficient reste en facteur.')])],
          ["$f'(x)={{k}}\\times{{n}}x^{ {{eval:n-1}} }={{eval:k*n}}x^{ {{eval:n-1}} }$."], "Que deviennent l'exposant et le coefficient ?",
          {'k': 4, 'n': 5}, ['20x^4'], {0: ['20x^5', '4x^4', '5x^4']}, ['k != n'])], noeud=FD, level=1, delay=30, options=WARN)
modele('O12b-deriver-k-sur-xn', 'Dériver une puissance : cas 2', 'k/xⁿ.', '1SPE-266',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}^*$ par $f(x)=\\dfrac{ {{k}} }{x^{ {{n}} }}$.\n\nÉcrite avec un quotient, sa dérivée est $f\'(x)=?$.',
          [var('k', '2..5'), var('n', '2..4')],
          [case('-\\dfrac{ {{eval:k*n}} }{x^{ {{eval:n+1}} }}',
                [err('-\\dfrac{ {{eval:k*n}} }{x^{ {{eval:n-1}} }}', 'Exposant n − 1', "L'exposant est négatif : en lui retirant $1$, il s'éloigne de $0$."),
                 err('\\dfrac{ {{eval:k*n}} }{x^{ {{eval:n+1}} }}', 'Signe oublié', "L'exposant est négatif : il descend devant avec son signe."),
                 err('\\dfrac{ {{k}} }{ {{n}}x^{ {{eval:n-1}} }}', 'Dénominateur dérivé seul', "On ne dérive pas seulement le dénominateur : écris $f(x)$ avec un exposant négatif.")])],
          ["$f(x)={{k}}x^{-{{n}}}$, donc $f'(x)={{k}}\\times(-{{n}})x^{-{{n}}-1}=-{{eval:k*n}}x^{-{{eval:n+1}}}$.",
           "Donc $f'(x)=-\\dfrac{ {{eval:k*n}} }{x^{ {{eval:n+1}} }}$."], 'Écris $f(x)$ avec un exposant négatif.',
          {'k': 3, 'n': 2}, ['-\\frac{6}{x^3}'], {0: ['-\\frac{6}{x}', '\\frac{6}{x^3}', '\\frac{3}{2x}']})], noeud=FD, level=2, delay=60)

# --- Objectif 13 ------------------------------------------------------------------------------
modele('O13a-deriver-degre-trois', 'Dériver une somme : cas 1', 'Polynôme de degré 3.', '1SPE-265',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:a*x^3+b*x^2+c*x+d}}$.' + FP,
          [X, var('a', '1..5;±'), var('b', '1..6;±'), var('c', '1..9;±'), var('d', '1..9;±')],
          [case('{{eval:3*a*x^2+2*b*x+c}}', [err('{{eval:3*a*x^2+2*b*x+c+d}}', 'Constante gardée', "La dérivée d'une constante est nulle."),
                                             err('{{eval:a*x^2+b*x+c}}', 'Exposants non descendus', "L'ancien exposant descend en facteur."),
                                             err('{{eval:3*a*x^3+2*b*x^2+c*x}}', 'Exposants gardés', M_EXP)])],
          ['On dérive terme à terme, et la dérivée de la constante est nulle.', "$f'(x)={{eval:3*a*x^2+2*b*x+c}}$."], 'Dérive chaque terme, puis ajoute.',
          {'a': 2, 'b': -3, 'c': 4, 'd': -1}, ['6x^2-6x+4'], {0: ['6x^2-6x+3', '2x^2-3x+4', '6x^3-6x^2+4x']}, ['c + d != 0'])],
       level=1, delay=45, options=WARN)
AF = '{{c}}x^2+{{a}}\\sqrt{x}-\\dfrac{ {{b}} }{x}'
modele('O13b-deriver-somme-inverse-racine', 'Dériver une somme : cas 2', 'Avec 1/x et √x.', '1SPE-265',
       [V('Soit $f$ la fonction définie sur $]0\\,;+\\infty[$ par $f(x)=' + AF + '$.' + FP, [var('c', '2..6;±'), var('a', '3|5|7'), var('b', '2..9')],
          [case('{{eval:2*c}}x+\\frac{ {{a}} }{2\\sqrt{x}}+\\frac{ {{b}} }{x^2}',
                [err('{{eval:2*c}}x+\\frac{ {{a}} }{2\\sqrt{x}}-\\frac{ {{b}} }{x^2}', 'Signe de la dérivée de 1/x', 'La dérivée de $\\dfrac{1}{x}$ est négative : regarde le signe.'),
                 err('{{eval:2*c}}x+\\frac{ {{a}} }{\\sqrt{x}}+\\frac{ {{b}} }{x^2}', '2 oublié', 'Dans la dérivée de $\\sqrt{x}$, il manque le $2$ au dénominateur.'),
                 err('{{eval:2*c}}x+\\frac{ {{a}} }{2\\sqrt{x}}+\\frac{ {{b}} }{x}', 'Carré oublié', 'Dans la dérivée de $\\dfrac{1}{x}$, le dénominateur est un carré.')])],
          ['$(x^2)\'=2x$, $\\left(\\sqrt{x}\\right)\'=\\dfrac{1}{2\\sqrt{x}}$ et $\\left(\\dfrac{1}{x}\\right)\'=-\\dfrac{1}{x^2}$.',
           "$f'(x)={{eval:2*c}}x+\\dfrac{ {{a}} }{2\\sqrt{x}}+\\dfrac{ {{b}} }{x^2}$."], 'Dérive chaque terme ; les coefficients restent en facteur.',
          {'c': 2, 'a': 3, 'b': 2}, ['4x+\\frac{3}{2\\sqrt{x}}+\\frac{2}{x^2}'],
          {0: ['4x+\\frac{3}{2\\sqrt{x}}-\\frac{2}{x^2}', '4x+\\frac{3}{\\sqrt{x}}+\\frac{2}{x^2}', '4x+\\frac{3}{2\\sqrt{x}}+\\frac{2}{x}']})],
       level=2, delay=60, options=WARN)

# --- Objectif 14 ------------------------------------------------------------------------------
M_UV = ["La dérivée d'un produit n'est pas le produit des dérivées : $(uv)'=u'v+uv'$.", "Il manque le terme $uv'$ : $(uv)'=u'v+uv'$.",
        "Il manque le terme $u'v$ : $(uv)'=u'v+uv'$."]
UV = "$f$ est un produit $uv$, avec $u(x)=%s$ et $v(x)=%s$ : $(uv)'=u'v+uv'$."
AFF = '{{eval:a*x+b}}'


def e_uv(a, b, c):
    return [err(a, 'Produit des dérivées', M_UV[0]), err(b, "uv′ oublié", M_UV[1]), err(c, "u′v oublié", M_UV[2])]


modele('O14a-deriver-produit-polynomes', 'Dériver un produit : cas 1', 'Affine × second degré.', '1SPE-394',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)=(' + AFF + ')(x^2{{c;+}})$.\n\nSous forme développée et réduite, $f\'(x)=?$.',
          [X, var('a', '2..5;±'), var('b', '1..7;±'), var('c', '1..6;±')],
          [case('{{eval:3*a*x^2+2*b*x+a*c}}', e_uv('{{eval:2*a}}x', '{{eval:a*x^2+a*c}}', '{{eval:2*a*x^2+2*b*x}}'))],
          [UV % (AFF, 'x^2{{c;+}}'), "$f'(x)={{a}}(x^2{{c;+}})+(" + AFF + ')\\times2x$.', "Donc $f'(x)={{eval:3*a*x^2+2*b*x+a*c}}$."],
          'Nomme les deux facteurs $u$ et $v$, puis dérive chacun.', {'a': 2, 'b': 3, 'c': -1}, ['6x^2+6x-2'],
          {0: ['4x', '2x^2-2', '4x^2+6x']})], level=2, delay=120, options=WARN)
modele('O14b-deriver-produit-racine', 'Dériver un produit : cas 2', 'Affine × √x.', '1SPE-394',
       [V('Soit $f$ la fonction définie sur $]0\\,;+\\infty[$ par $f(x)=(' + AFF + ')\\sqrt{x}$.\n\nÉcrite avec un seul quotient, sa dérivée est $f\'(x)=?$.',
          [X, var('a', '2..4;±'), var('b', '1|3|5|7|-1|-3|-5|-7')],
          [case('\\frac{ {{eval:3*a*x+b}} }{2\\sqrt{x}}', e_uv('\\frac{ {{a}} }{2\\sqrt{x}}', '{{a}}\\sqrt{x}', '\\frac{ ' + AFF + ' }{2\\sqrt{x}}'))],
          [UV % (AFF, '\\sqrt{x}'), "$f'(x)={{a}}\\sqrt{x}+\\dfrac{ " + AFF + ' }{2\\sqrt{x}}$.',
           "Au même dénominateur, avec $\\sqrt{x}\\times2\\sqrt{x}=2x$ : $f'(x)=\\dfrac{ {{eval:2*a*x}}+(" + AFF + ') }{2\\sqrt{x}}=\\dfrac{ {{eval:3*a*x+b}} }{2\\sqrt{x}}$.'],
          'Nomme les deux facteurs $u$ et $v$ ; mets au même dénominateur à la fin.', {'a': 2, 'b': 3}, ['\\frac{6x+3}{2\\sqrt{x}}'],
          {0: ['\\frac{2}{2\\sqrt{x}}', '2\\sqrt{x}', '\\frac{2x+3}{2\\sqrt{x}}']})], level=3, delay=150, options=WARN)

# --- Objectif 15 ------------------------------------------------------------------------------
M_V = "Il manque $v'$ au numérateur : $\\left(\\dfrac{k}{v}\\right)'=-\\dfrac{kv'}{v^2}$."
M_MOINS = "N'oublie pas le signe $-$ : $\\left(\\dfrac{k}{v}\\right)'=-\\dfrac{kv'}{v^2}$."
M_CAR = 'Le dénominateur de la dérivée est $v^2$ : il manque le carré.'
KV = '$f(x)=\\dfrac{k}{v(x)}$ avec $k={{k}}$ et $v(x)=%s$ : $v\'(x)=%s$.'
H15 = "Seul le dénominateur dépend de $x$ : dérive-le d'abord."
modele('O15-deriver-un-inverse', "Dériver l'inverse d'une fonction : k/v", 'Dénominateur affine ou du second degré.', '1SPE-395',
       [V('Soit $f$ la fonction définie pour $x\\neq{{eval:-b/a}}$ par $f(x)=\\dfrac{ {{k}} }{' + AFF + '}$.' + FP,
          [X, var('k', '2..9'), var('a', '2..5'), var('b', '1..9;±')],
          [case('-\\frac{ {{eval:k*a}} }{(' + AFF + ')^2}', [err('-\\frac{ {{k}} }{(' + AFF + ')^2}', "v′ oublié", M_V),
                                                            err('\\frac{ {{eval:k*a}} }{(' + AFF + ')^2}', 'Signe oublié', M_MOINS),
                                                            err('-\\frac{ {{eval:k*a}} }{' + AFF + '}', 'Carré oublié', M_CAR)])],
          [KV % (AFF, '{{a}}'), "$f'(x)=-\\dfrac{ {{k}}\\times{{a}} }{(" + AFF + ')^2}=-\\dfrac{ {{eval:k*a}} }{(' + AFF + ')^2}$.'],
          H15, {'k': 5, 'a': 2, 'b': 1}, ['-\\frac{10}{(2x+1)^2}'], {0: ['-\\frac{5}{(2x+1)^2}', '\\frac{10}{(2x+1)^2}', '-\\frac{10}{2x+1}']},
          ['gcd(a,abs(b)) = 1']),
        V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)=\\dfrac{ {{k}} }{ {{a}}x^2+{{c}} }$.' + FP, [var('k', '2..6'), var('a', '2..5'), var('c', '1..9')],
          [case('-\\frac{ {{eval:2*a*k}}x}{({{a}}x^2+{{c}})^2}', [err('-\\frac{ {{k}} }{({{a}}x^2+{{c}})^2}', "v′ oublié", M_V),
                                                                 err('\\frac{ {{eval:2*a*k}}x}{({{a}}x^2+{{c}})^2}', 'Signe oublié', M_MOINS),
                                                                 err('-\\frac{ {{eval:2*a*k}}x}{ {{a}}x^2+{{c}} }', 'Carré oublié', M_CAR)])],
          [KV % ('{{a}}x^2+{{c}}', '{{eval:2*a}}x'), "$f'(x)=-\\dfrac{ {{k}}\\times{{eval:2*a}}x}{({{a}}x^2+{{c}})^2}=-\\dfrac{ {{eval:2*a*k}}x}{({{a}}x^2+{{c}})^2}$."],
          H15, {'k': 3, 'a': 2, 'c': 5}, ['-\\frac{12x}{(2x^2+5)^2}'],
          {0: ['-\\frac{3}{(2x^2+5)^2}', '\\frac{12x}{(2x^2+5)^2}', '-\\frac{12x}{2x^2+5}']})], level=2, delay=90, options=WARN)

# --- Objectif 16 ------------------------------------------------------------------------------
Q = "$\\left(\\dfrac{u}{v}\\right)'=\\dfrac{u'v-uv'}{v^2}$"
M_QS = "Au numérateur, c'est $u'v-uv'$, dans cet ordre."
M_QQ = "La dérivée d'un quotient n'est pas le quotient des dérivées : " + Q + '.'
H16 = 'Nomme le numérateur $u$ et le dénominateur $v$, puis dérive chacun.'
AFC = '{{eval:c*x+d}}'


def affine(plus, signe, cond, vals, juste, fausses):
    att = '%s\\frac{ {{eval:%s}} }{(%s)^2}'
    autre = '' if signe else '-'
    return V('Soit $f$ la fonction définie pour $x\\neq{{eval:-d/c}}$ par $f(x)=\\dfrac{' + AFF + '}{' + AFC + '}$.' + FP,
             [X, var('a', '1..5;±'), var('b', '1..9;±'), var('c', '2..4'), var('d', '1..9;±')],
             [case(att % (signe, plus, AFC), [err(att % (autre, plus, AFC), 'Ordre des termes', M_QS),
                                              err('%s\\frac{ {{eval:%s}} }{%s}' % (signe, plus, AFC), 'Carré oublié', M_CAR),
                                              err('\\frac{ {{a}} }{ {{c}} }', 'Quotient des dérivées', M_QQ)])],
             [Q + ', avec $u(x)=' + AFF + '$ et $v(x)=' + AFC + '$.',
              "$f'(x)=\\dfrac{ {{a}}(" + AFC + ')-{{c}}(' + AFF + ') }{(' + AFC + ')^2}=' + (att % (signe, plus, AFC)).replace('\\frac', '\\dfrac') + '$.'],
             H16, vals, [juste], {0: fausses}, [cond, 'gcd(c,abs(d)) = 1'])


modele('O16a-deriver-quotient-affines', 'Dériver un quotient : cas 1', 'Affine sur affine.', '1SPE-396',
       [affine('a*d-b*c', '', 'a*d-b*c > 0', {'a': 3, 'b': 1, 'c': 2, 'd': 5}, '\\frac{13}{(2x+5)^2}',
               ['-\\frac{13}{(2x+5)^2}', '\\frac{13}{2x+5}', '\\frac{3}{2}']),
        affine('b*c-a*d', '-', 'a*d-b*c < 0', {'a': 1, 'b': 4, 'c': 2, 'd': 3}, '-\\frac{5}{(2x+3)^2}',
               ['\\frac{5}{(2x+3)^2}', '-\\frac{5}{2x+3}', '\\frac{1}{2}'])], level=2, delay=120, options=WARN)
COUPE16 = {2: [('{(x{{eval:b;+}})^2}=\\frac{2x^2', "{(x{{eval:b;+}})^2}$$\n\n$$f'(x)=\\frac{2x^2")], 4: [],
           5: [('{(x^2+{{c}})^2}=\\textcolor', "{(x^2+{{c}})^2}$$\n\n$$f'(x)=\\textcolor")]}
modele('O16b-deriver-quotient-second-degre', 'Dériver un quotient : cas 2', 'Avec du second degré.', '1SPE-396',
       [etapes(reprendre(ETAT + 'f1440b52.json', i, indice=H16, remplacer=[("Calcule $f'(x)$.\n\n", '')]), *COUPE16[i]) for i in (2, 4, 5)],
       level=3, delay=180, options=WARN)

# --- Objectif 17 ------------------------------------------------------------------------------
FORMULES = ["la dérivée d'une somme, avec $(ku)'=ku'$", "la formule du produit $(uv)'$",
            "la formule du quotient $\\left(\\dfrac{u}{v}\\right)'$", "la formule de l'inverse $\\left(\\dfrac{1}{v}\\right)'$, multipliée par un réel"]
NOMS = ['Somme', 'Produit', 'Quotient', 'Inverse']
M_PAS = {0: "$f(x)$ n'est pas une somme de fonctions de référence multipliées par des réels.", 1: "$f(x)$ n'est pas un produit de deux expressions qui dépendent de $x$.",
         2: "La formule du quotient sert quand le numérateur et le dénominateur dépendent de $x$.",
         3: "La formule de l'inverse sert quand le numérateur est un nombre et que le dénominateur dépend de $x$ sans être une fonction de référence."}


def formule(bonne, f, variables, vals, etape, conditions=()):
    return V('Pour dériver la fonction $f(x)=' + f + '$, la formule la plus adaptée est :\n\n' + choix(*FORMULES), variables,
             [case(str(bonne), [err(str(i), NOMS[i], M_PAS[i]) for i in range(4) if i != bonne])], [etape],
             'Où est $x$ : au numérateur, au dénominateur, dans un ou deux facteurs ?', vals, [str(bonne)],
             {0: [str(i) for i in range(4) if i != bonne]}, list(conditions))


def quelle(lettre, cas, description, morceaux):
    modele('O17%s-formule-%s' % (lettre, ['somme', 'produit', 'quotient', 'inverse'][cas - 1]), 'Quelle formule pour dériver : cas %d' % cas,
           description, '1SPE-274', morceaux, level=1, delay=30)


AB = [var('a', '2..6'), var('b', '2..9')]
quelle('a', 1, "Somme, dont un dénominateur qui est un nombre.",
       [formule(0, '\\dfrac{ {{a}}x+{{b}} }{ {{k}} }', AB + [var('k', '2..7')], {'a': 2, 'b': 3, 'k': 5},
                'Le dénominateur est un nombre : $f(x)=\\dfrac{1}{ {{k}} }({{a}}x+{{b}})$, une somme multipliée par un réel.', ['gcd(a,k) = 1']),
        formule(0, '{{a}}x^3-\\dfrac{ {{b}} }{x}', AB, {'a': 3, 'b': 5}, '$f(x)$ est la somme de ${{a}}x^3$ et de $-{{b}}\\times\\dfrac{1}{x}$ : on dérive chaque terme.'),
        formule(0, '{{a}}\\sqrt{x}+{{b}}x^2', AB, {'a': 3, 'b': 5}, '$f(x)$ est la somme de ${{a}}\\sqrt{x}$ et de ${{b}}x^2$ : on dérive chaque terme.')])
DEUX = 'Les deux facteurs dépendent de $x$ : $f(x)=u(x)v(x)$ avec $u(x)=%s$ et $v(x)=%s$.'
quelle('b', 2, 'Produit de deux expressions qui dépendent de x.',
       [formule(1, '({{a}}x+{{b}})\\sqrt{x}', AB, {'a': 3, 'b': 5}, DEUX % ('{{a}}x+{{b}}', '\\sqrt{x}')),
        formule(1, '(x^2+{{b}})\\sqrt{x}', AB, {'a': 3, 'b': 5}, DEUX % ('x^2+{{b}}', '\\sqrt{x}')),
        formule(1, '\\sqrt{x}({{b}}-{{a}}x^3)', AB, {'a': 3, 'b': 5}, DEUX % ('\\sqrt{x}', '{{b}}-{{a}}x^3'))])
NUM = 'Le numérateur et le dénominateur dépendent de $x$ : $f(x)=\\dfrac{u(x)}{v(x)}$ avec $u(x)=%s$ et $v(x)=%s$.'
quelle('c', 3, 'Quotient de deux expressions qui dépendent de x.',
       [formule(2, '\\dfrac{ {{a}}x+{{b}} }{x+{{c}} }', AB + [var('c', '1..9')], {'a': 2, 'b': 3, 'c': 5}, NUM % ('{{a}}x+{{b}}', 'x+{{c}}'), ['b != a*c']),
        formule(2, '\\dfrac{x^2+{{b}} }{ {{a}}x+1}', AB, {'a': 2, 'b': 3}, NUM % ('x^2+{{b}}', '{{a}}x+1')),
        formule(2, '\\dfrac{\\sqrt{x} }{x^2+{{b}} }', AB, {'a': 2, 'b': 3}, NUM % ('\\sqrt{x}', 'x^2+{{b}}'))])
INV = 'Le numérateur est un nombre : $f(x)={{b}}\\times\\dfrac{1}{v(x)}$ avec $v(x)=%s$.'
quelle('d', 4, "Un nombre divisé par une expression qui dépend de x.",
       [formule(3, '\\dfrac{ {{b}} }{ {{a}}x+1}', AB, {'a': 2, 'b': 3}, INV % '{{a}}x+1'),
        formule(3, '\\dfrac{ {{b}} }{x^2+{{a}} }', AB, {'a': 2, 'b': 3}, INV % 'x^2+{{a}}'),
        formule(3, '\\dfrac{ {{b}} }{\\sqrt{x}+{{a}} }', AB, {'a': 2, 'b': 3}, INV % '\\sqrt{x}+{{a}}')])

# --- Objectif 18 ------------------------------------------------------------------------------
M_FA = "C'est l'image de ${{a}}$ par $f$ : dérive d'abord."
NDA = "\n\n$f'({{a}})=?$"
H18 = "Dérive $f$, puis remplace $x$ dans $f'(x)$."
modele('O18a-nombre-derive-polynome', "Calculer un nombre dérivé avec la fonction dérivée : cas 1", 'Second degré.', '1SPE-265',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:m*x^2+n*x+c}}$.' + NDA,
          [X, var('m', '1..5;±'), var('n', '1..9;±'), var('c', '1..9;±'), var('a', '1..4;±')],
          [case('{{eval:2*m*a+n}}', [err('{{eval:m*a^2+n*a+c}}', 'Image', M_FA), err('{{eval:m*a+n}}', '2 oublié', 'La dérivée de $x^2$ est $2x$ : il manque le $2$.'),
                                     err('{{eval:2*m*a}}', 'Terme en x oublié', "Le terme en $x$ a pour dérivée son coefficient : ne l'oublie pas.")])],
          ["$f'(x)={{eval:2*m*x+n}}$.", "$f'({{a}})={{eval:2*m}}\\times{{a;()}}{{n;+}}={{eval:2*m*a+n}}$."], H18,
          {'m': 2, 'n': -3, 'c': 5, 'a': 2}, ['5'], {0: ['7', '1', '8']}, ['2*m*a+n != m*a^2+n*a+c', 'm*a^2+n*a+c != m*a+n', 'm*a^2+n*a+c != 2*m*a'])],
       level=1, delay=45, options=WARN)
modele('O18b-nombre-derive-inverse-racine', "Calculer un nombre dérivé avec la fonction dérivée : cas 2", 'Avec 1/x ou √x.', '1SPE-265',
       [V('Soit $f$ la fonction définie sur $]0\\,;+\\infty[$ par $f(x)={{m}}x+\\dfrac{ {{k}} }{x}$.' + NDA,
          [var('m', '2..6;±'), var('a', '2..4'), var('j', '1..4'), var('k', 'eval:j*a^2')],
          [case('{{eval:m-j}}', [err('{{eval:m+j}}', 'Signe', 'La dérivée de $\\dfrac{1}{x}$ est négative : regarde le signe.'),
                                 err('{{eval:m-j*a}}', 'Carré oublié', 'Dans la dérivée de $\\dfrac{1}{x}$, le dénominateur est un carré.'),
                                 err('{{eval:m*a+j*a}}', 'Image', M_FA)])],
          ["$f'(x)={{m}}-\\dfrac{ {{k}} }{x^2}$.", "$f'({{a}})={{m}}-\\dfrac{ {{k}} }{ {{eval:a^2}} }={{eval:m-j}}$."], H18,
          {'m': 5, 'a': 2, 'j': 3, 'k': 12}, ['2'], {0: ['8', '-1', '16']}, ['m != j', 'm*a+j*a != m-j', 'm*a+j*a != m-j*a', 'm*a+j*a != m+j']),
        V('Soit $f$ la fonction définie sur $]0\\,;+\\infty[$ par $f(x)={{m}}x+{{k}}\\sqrt{x}$.' + NDA,
          [var('m', '2..6;±'), var('r', '2..4'), var('a', 'eval:r^2'), var('j', '1..3'), var('k', 'eval:2*r*j')],
          [case('{{eval:m+j}}', [err('{{eval:m+2*j}}', '2 oublié', 'Dans la dérivée de $\\sqrt{x}$, il manque le $2$ au dénominateur.'),
                                 err('{{eval:m+k}}', 'Racine non dérivée', 'La dérivée de $\\sqrt{x}$ dépend de $x$ : ce n\'est pas $1$.'),
                                 err('{{eval:m*a+k*r}}', 'Image', M_FA)])],
          ["$f'(x)={{m}}+\\dfrac{ {{k}} }{2\\sqrt{x}}$.", "$f'({{a}})={{m}}+\\dfrac{ {{k}} }{2\\times{{r}}}={{eval:m+j}}$."], H18,
          {'m': 5, 'r': 2, 'a': 4, 'j': 3, 'k': 12}, ['8'], {0: ['11', '17', '44']}, ['m != -j', 'm*a+k*r != m+j', 'm*a+k*r != m+2*j', 'm*a+k*r != m+k'])],
       level=2, delay=90)
modele('O18c-vitesse-ou-cout-marginal', 'Calculer une vitesse instantanée ou un coût marginal', 'Fonction donnée, dérivée à trouver.', '1SPE-269',
       [V('Un mobile parcourt en $t$ secondes une distance de $d(t)={{eval:p*t^2+q*t}}$ mètres.\n\nÀ l\'instant $t={{u}}$, sa vitesse instantanée est égale à $?~\\unit{m/s}$.',
          [var('t', 't|t'), var('p', '1..5'), var('q', '1..10'), var('u', '2..6')],
          [case('{{eval:2*p*u+q}}', [err('{{eval:p*u^2+q*u}}', 'Distance', "C'est la distance parcourue : la vitesse instantanée est un nombre dérivé."),
                                     err('{{eval:p*u+q}}', 'Vitesse moyenne', "C'est la vitesse moyenne depuis le départ : la vitesse instantanée est un nombre dérivé."),
                                     err('{{eval:2*p*u}}', 'Terme en t oublié', "Le terme en $t$ a pour dérivée son coefficient : ne l'oublie pas.")])],
          ["La vitesse instantanée est $d'({{u}})$, avec $d'(t)={{eval:2*p*t+q}}$.", "$d'({{u}})={{eval:2*p*u+q}}$."], "Une vitesse instantanée est un nombre dérivé.",
          {'p': 5, 'q': 2, 'u': 3}, ['32'], {0: ['51', '17', '30']}, ['p*u^2+q*u != 2*p*u+q']),
        V('Le coût de fabrication de $q$ objets est $C(q)={{eval:k*q^2+b*q+c}}$, en euros.\n\nPour ${{n}}$ objets, le coût marginal $C\'({{n}})$ est égal à $?~\\unit{€}$.',
          [var('q', 'q|q'), var('k', '1..3'), var('b', '5..20'), var('c', '100..500'), var('n', '5..30')],
          [case('{{eval:2*k*n+b}}', [err('{{eval:k*n^2+b*n+c}}', 'Coût total', "C'est le coût total : le coût marginal est un nombre dérivé."),
                                     err('{{eval:k*n+b}}', '2 oublié', 'La dérivée de $q^2$ est $2q$ : il manque le $2$.'),
                                     err('{{eval:2*k*n}}', 'Terme en q oublié', "Le terme en $q$ a pour dérivée son coefficient : ne l'oublie pas.")])],
          ["$C'(q)={{eval:2*k*q+b}}$.", "$C'({{n}})={{eval:2*k*n+b}}$ : l'objet suivant coûte environ ${{eval:2*k*n+b}}~\\unit{€}$."], "Dérive $C$, puis remplace $q$.",
          {'k': 1, 'b': 10, 'c': 200, 'n': 20}, ['50'], {0: ['800', '30', '40']})], noeud=ND, level=2, delay=60)
