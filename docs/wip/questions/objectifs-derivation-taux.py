"""Écrit les modèles neufs des objectifs « Taux de variation et nombre dérivé » (1 à 6) de la dérivation, 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-derivation-progress.md.
Les titres « cas 1 » à « cas 3 » ne disent pas le cas : le titre ne doit pas aider.

Usage : python3 docs/wip/questions/objectifs-derivation-taux.py scripts/questions/1spe-objectifs-derivation-taux
"""
import sys

from objectifs_derivation_commun import (DERIV, ETAT, WARN, V, X, case, choix, courbe, dec, err, etapes, groupe, reprendre, var)

TAUX, ND = DERIV + 'taux de variation', DERIV + 'nombre dérivé'
modele = groupe(sys.argv[1], TAUX)

# --- Objectif 1 -------------------------------------------------------------------------------
LE_TAUX = 'Le taux de variation de $f$ entre ${{a}}$ et ${{b}}$ est égal à $?$.'
M_DIV = "Tu as calculé la différence des images : il reste à diviser par la différence des abscisses."
M_SGN = "Garde le même ordre en haut et en bas du quotient."
M_REN = "Le quotient est renversé : les images sont au numérateur, les abscisses au dénominateur."
H1 = 'Calcule les deux images, puis compare leur écart à celui des abscisses.'


def erreurs_taux(t, delta, inverse):
    return [err(delta, 'Pas de division', M_DIV), err(t, 'Ordre', M_SGN), err(inverse, 'Quotient renversé', M_REN)]


modele('O1a-taux-second-degre', 'Calculer un taux de variation : cas 1', 'Fonction du second degré, quotient à écrire.', '1SPE-268',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:m*x^2+n*x+c}}$.\n\n' + LE_TAUX,
          [X, var('m', '1..3;±'), var('n', '1..5;±'), var('c', '1..6;±'), var('a', '-3..2'), var('d', '2..3'), var('b', 'eval:a+d'),
           var('fa', 'eval:m*a^2+n*a+c'), var('fb', 'eval:m*b^2+n*b+c'), var('t', 'eval:m*(a+b)+n')],
          [dec(case('{{t}}', erreurs_taux('{{eval:-t}}', '{{eval:d*t}}', '{{eval:1/t}}')))],
          ['On calcule les deux images : $f({{a}})={{fa}}$ et $f({{b}})={{fb}}$.',
           '$$\\dfrac{f({{b}})-f({{a}})}{ {{b}}{{eval:-a;+}} }=\\dfrac{ {{fb}}{{eval:-fa;+}} }{ {{d}} }=\\dfrac{ {{eval:fb-fa}} }{ {{d}} }={{t}}$$'],
          H1, {'m': 1, 'n': 2, 'c': 3, 'a': 1, 'd': 2, 'b': 3, 'fa': 6, 'fb': 18, 't': 6}, ['6'], {0: ['12', '-6', '\\frac{1}{6}']},
          ['a != 0', 'fa != 0', 't != 0', 'abs(t) != 1'])], level=2, delay=90)
modele('O1b-taux-inverse', 'Calculer un taux de variation : cas 2', 'Fonction inverse, quotient à écrire.', '1SPE-268',
       [V('Soit $f$ la fonction définie sur $]0\\,;+\\infty[$ par $f(x)=\\dfrac{1}{x}$.\n\n' + LE_TAUX,
          [var('a', '2..5'), var('d', '2..4'), var('b', 'eval:a+d')],
          [dec(case('{{eval:-1/(a*b)}}', erreurs_taux('{{eval:1/(a*b)}}', '{{eval:-d/(a*b)}}', '{{eval:-a*b}}')))],
          ['$f({{b}})-f({{a}})=\\dfrac{1}{ {{b}} }-\\dfrac{1}{ {{a}} }=\\dfrac{ {{a}}-{{b}} }{ {{eval:a*b}} }=\\dfrac{ {{eval:a-b}} }{ {{eval:a*b}} }$.',
           'On divise par ${{b}}-{{a}}={{d}}$ : le taux est $\\dfrac{ {{eval:a-b}} }{ {{eval:a*b}}\\times{{d}} }=-\\dfrac{1}{ {{eval:a*b}} }$.'],
          H1, {'a': 2, 'd': 3, 'b': 5}, ['-\\frac{1}{10}'], {0: ['-\\frac{3}{10}', '\\frac{1}{10}', '-10']})], level=2, delay=120)
modele('O1c-taux-racine', 'Calculer un taux de variation : cas 3', 'Fonction racine carrée, quotient à écrire.', '1SPE-268',
       [V('Soit $f$ la fonction définie sur $[0\\,;+\\infty[$ par $f(x)=\\sqrt{x}$.\n\n' + LE_TAUX,
          [var('r', '1..4'), var('d', '1..3'), var('s', 'eval:r+d'), var('a', 'eval:r^2'), var('b', 'eval:s^2')],
          [dec(case('{{eval:1/(r+s)}}', erreurs_taux('{{eval:-1/(r+s)}}', '{{d}}', '{{eval:r+s}}')))],
          ['$f({{a}})=\\sqrt{ {{a}} }={{r}}$ et $f({{b}})=\\sqrt{ {{b}} }={{s}}$.',
           'Le taux est $\\dfrac{ {{s}}-{{r}} }{ {{b}}-{{a}} }=\\dfrac{ {{d}} }{ {{eval:b-a}} }$, soit $\\dfrac{1}{ {{eval:r+s}} }$.'],
          H1, {'r': 1, 'd': 2, 's': 3, 'a': 1, 'b': 9}, ['\\frac{1}{4}'], {0: ['2', '-\\frac{1}{4}', '4']})], level=2, delay=90)

# --- Objectif 2 -------------------------------------------------------------------------------
SEC = 'La sécante $(AB)$ a pour coefficient directeur $?$.'
modele('O2a-secante-calcul', "Trouver la pente d'une sécante par le calcul", 'Deux points donnés par leurs abscisses.', '1SPE-397',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:x^3+n*x}}$, de courbe $\\mathcal{C}_f$. $A$ et $B$ sont les points '
          'de $\\mathcal{C}_f$ d\'abscisses ${{a}}$ et ${{b}}$.\n\n' + SEC,
          [X, var('n', '1..4;±'), var('a', '-2..1'), var('d', '2..3'), var('b', 'eval:a+d'), var('fa', 'eval:a^3+n*a'),
           var('fb', 'eval:b^3+n*b'), var('t', 'eval:a^2+a*b+b^2+n')],
          [dec(case('{{t}}', erreurs_taux('{{eval:-t}}', '{{eval:d*t}}', '{{eval:1/t}}')))],
          ['$A({{a}}\\,;{{fa}})$ et $B({{b}}\\,;{{fb}})$ : on calcule les ordonnées avec $f$.',
           '$$\\dfrac{y_B-y_A}{x_B-x_A}=\\dfrac{ {{fb}}{{eval:-fa;+}} }{ {{b}}{{eval:-a;+}} }=\\dfrac{ {{eval:fb-fa}} }{ {{d}} }={{t}}$$'],
          'Trouve les ordonnées de $A$ et de $B$ avec la fonction.', {'n': 1, 'a': 1, 'd': 2, 'b': 3, 'fa': 2, 'fb': 30, 't': 14},
          ['14'], {0: ['28', '-14', '\\frac{1}{14}']}, ['a != 0', 'fa != 0', 't != 0', 'abs(t) != 1', 'abs(fb) <= 40'])],
       level=2, delay=90)
M_VH = "Le coefficient directeur est l'écart des ordonnées divisé par l'écart des abscisses."
M_DESC = "Regarde le sens de la droite : si elle descend, son coefficient directeur est négatif."
M_AV = "Il reste à diviser par l'écart des abscisses."
modele('O2b-secante-graphique', "Lire la pente d'une sécante", 'Sécante non tracée, pente en fraction.', '1SPE-388',
       [V(courbe(['f(x) = ({{q}})/4*(x-({{a}}))*(x-({{b}}))+({{r}})/{{d}}*(x-({{a}}))+({{ya}})   bleu'],
                 "Courbe d'une fonction et deux points A et B de la courbe, sur des nœuds de la grille.",
                 'A({{a}} ; {{ya}}), B({{b}} ; {{yb}})') + '\n\n' + SEC,
          [var('a', '-4..-1'), var('d', '2..4'), var('b', 'eval:a+d'), var('r', '1..3;±'), var('ya', '-3..3'), var('yb', 'eval:ya+r'),
           var('q', '1|-1')],
          [dec(case('{{eval:r/d}}', [err('{{eval:d/r}}', 'Quotient renversé', M_VH), err('{{eval:-r/d}}', 'Signe', M_DESC),
                                     err('{{r}}', 'Pas de division', M_AV)]))],
          ['$A({{a}}\\,;{{ya}})$ et $B({{b}}\\,;{{yb}})$.',
           '$$\\dfrac{y_B-y_A}{x_B-x_A}=\\dfrac{ {{yb}}{{eval:-ya;+}} }{ {{b}}{{eval:-a;+}} }={{eval:r/d}}$$'],
          'Lis les coordonnées de $A$ et de $B$.', {'a': -1, 'd': 3, 'b': 2, 'r': 2, 'ya': 1, 'yb': 3, 'q': 1},
          ['\\frac{2}{3}'], {0: ['\\frac{3}{2}', '-\\frac{2}{3}', '2']}, ['gcd(abs(r),d) = 1', 'abs(yb) <= 4', 'ya != 0'])],
       level=2, delay=60)

# --- Objectif 3 -------------------------------------------------------------------------------
PUIS = ('Pour $h\\neq0$%s, le taux de variation de $f$ entre ${{a}}$ et ${{a}}+h$ est égal, sous forme simplifiée, à $?$.\n\n'
        "Donc $f'({{a}})=?$.")
modele('O3a-nombre-derive-taux-trinome', 'Trouver un nombre dérivé par le taux de variation : cas 1', 'Fonction du second degré.', '1SPE-260',
       [etapes(reprendre(ETAT + '46913a48.json', 2, enonce='Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:al*x^2+b*x+c}}$.\n\n' + PUIS % '',
                  indice='Développe $f({{a}}+h)$, retire $f({{a}})$, puis divise par $h$.',
                  conditions=['al*a^2+b*a+c != 2*al*a+b', 'abs(b) != 1']),
               ('$f({{a}}+h)-f({{a}})={{if:al==-1', '$f({{a}}+h)-f({{a}})$ est égal à ${{if:al==-1'))], noeud=ND, level=2, delay=150)
modele('O3b-nombre-derive-taux-inverse', 'Trouver un nombre dérivé par le taux de variation : cas 2', 'Fonction k/x.', '1SPE-260',
       [etapes(reprendre(ETAT + '904fb546.json', 1, enonce='Soit $f$ la fonction définie sur $]-\\infty\\,;0[\\cup]0\\,;+\\infty[$ par '
                  '$f(x)=\\dfrac{ {{k}} }{x}$.\n\n' + PUIS % ' assez petit',
                  indice='Mets $f({{a}}+h)-f({{a}})$ au même dénominateur, puis divise par $h$.'),
               ('}{ {{a}} }=\\dfrac', '}{ {{a}} }$.\n\nAu même dénominateur, on obtient $\\dfrac'),
               ('({{a}}+h)}=\\dfrac{-{{k}}h}', '({{a}}+h)}$, soit $\\dfrac{-{{k}}h}'))],
       noeud=ND, level=2, delay=180, options=WARN)

# --- Objectif 4 -------------------------------------------------------------------------------
LIRE = ("La courbe $\\mathcal{C}_f$ d'une fonction $f$ (trait plein) et sa tangente $T$ au point $A$ d'abscisse ${{a}}$ (en pointillés) "
        "sont tracées ci-dessous.\n\n%s\n\nPar lecture graphique, $f({{a}})=?$ et $f'({{a}})=?$.")
M_IMG = "C'est la pente de la tangente : l'image de ${{a}}$ est l'ordonnée du point $A$."
M_ABS = "C'est l'abscisse de $A$ : l'image est son ordonnée."
M_ORD = "C'est l'ordonnée du point $A$ : le nombre dérivé est la pente de la tangente."
M_ABS2 = "C'est l'abscisse du point $A$ : le nombre dérivé est la pente de la tangente."
H4 = "L'image se lit sur le point $A$, le nombre dérivé sur la tangente."
DT = "Courbe d'une fonction et sa tangente T, en pointillés, au point A."


def lecture(f, g, pente, avance, monte, variables, conditions, erreurs, vals, justes, fausses):
    bloc = ['f(x) = ' + f + '   bleu', 'g(x) = ' + g + '   rouge   pointillé']
    return V(LIRE % courbe(bloc, DT, 'A({{a}} ; f({{a}}))'), variables,
             [case('{{b}}', [err(pente, 'Pente donnée', M_IMG), err('{{a}}', 'Abscisse donnée', M_ABS)]), dec(case(pente, erreurs))],
             ["$A({{a}}\\,;{{b}})$ est sur la courbe : $f({{a}})={{b}}$.",
              courbe(bloc, "La même courbe et la tangente T, qui passe par les points A et B.",
                     'A({{a}} ; {{b}}), B({{eval:a+%d}} ; {{eval:b+%s}})' % (avance, monte)),
              "De $A$ à $B$, on avance de $%d$ et l'ordonnée varie de ${{eval:%s}}$ : $f'({{a}})=%s$." % (avance, monte, pente)],
             H4, vals, justes, fausses, ['a != b'] + conditions)


F, G = '+({{%s}})*(x-({{a}}))+({{b}})', '({{%s}})*(x-({{a}}))+({{b}})'
E_ENT = [err('{{b}}', 'Ordonnée de A', M_ORD), err('{{eval:-s}}', 'Signe', M_DESC), err('{{eval:1/s}}', 'Quotient renversé', M_VH)]
modele('O4a-lire-image-et-nombre-derive-entier', 'Lire f(a) et f′(a) : cas 1', 'Pente entière.', '1SPE-270',
       [lecture('({{k}})/2*(x-({{a}}))^2' + F % 's', G % 's', '{{s}}', 1, 's',
                [var('a', '-2..2'), var('b', '-2..2'), var('s', '2|3|-2|-3'), var('k', '1..2;±')], ['abs(s) != abs(b)', 'a != s', 'abs(b+s) <= 4'],
                E_ENT, {'a': 1, 'b': -1, 's': 2, 'k': 1}, ['-1', '2'], {0: ['2', '1'], 1: ['-1', '-2', '\\frac{1}{2}']}),
        lecture('({{k}})/4*(x-({{a}}))^3' + F % 's', G % 's', '{{s}}', 1, 's',
                [var('a', '-2..2'), var('b', '-2..2'), var('s', '2|-2'), var('k', '1|-1')], ['abs(s) != abs(b)', 'a != s', 'abs(b+s) <= 4'],
                E_ENT, {'a': 0, 'b': 1, 's': 2, 'k': 1}, ['1', '2'], {0: ['2', '0'], 1: ['1', '-2', '\\frac{1}{2}']})], noeud=ND, level=2)


def e_frac(n):
    return [err('{{eval:%d/t}}' % n, 'Quotient renversé', M_VH), err('{{t}}', 'Pas de division', M_AV), err('{{eval:-t/%d}}' % n, 'Signe', M_DESC)]


modele('O4b-lire-image-et-nombre-derive-fraction', 'Lire f(a) et f′(a) : cas 2', 'Pente en fraction : demis, tiers.', '1SPE-270',
       [lecture('({{k}})/2*(x-({{a}}))^2+({{t}})/2*(x-({{a}}))+({{b}})', '({{t}})/2*(x-({{a}}))+({{b}})', '{{eval:t/2}}', 2, 't',
                [var('a', '-3..2'), var('b', '-3..3'), var('t', '1|3|-1|-3'), var('k', '1..2;±')], ['abs(b+t) <= 4'], e_frac(2),
                {'a': 0, 'b': -1, 't': 3, 'k': -2}, ['-1', '\\frac{3}{2}'],
                {0: ['\\frac{3}{2}', '0'], 1: ['\\frac{2}{3}', '3', '-\\frac{3}{2}']}),
        lecture('({{k}})/6*(x-({{a}}))^2+({{t}})/3*(x-({{a}}))+({{b}})', '({{t}})/3*(x-({{a}}))+({{b}})', '{{eval:t/3}}', 3, 't',
                [var('a', '-4..1'), var('b', '-3..3'), var('t', '1|2|-1|-2'), var('k', '1..2;±')], ['abs(b+t) <= 4'], e_frac(3),
                {'a': -1, 'b': 0, 't': 2, 'k': 1}, ['0', '\\frac{2}{3}'],
                {0: ['\\frac{2}{3}', '-1'], 1: ['\\frac{3}{2}', '2', '-\\frac{2}{3}']})], noeud=ND, level=2)
bloc = ['f(x) = ({{k}})/2*(x-({{a}}))^2+({{b}})   bleu', 'g(x) = 0*x+({{b}})   rouge   pointillé']
modele('O4c-lire-image-et-nombre-derive-horizontale', 'Lire f(a) et f′(a) : cas 3', 'Tangente horizontale.', '1SPE-270',
       [V(LIRE % courbe(bloc, DT, 'A({{a}} ; f({{a}}))'), [var('a', '1..3;±'), var('b', '1..3;±'), var('k', '1..2;±')],
          [case('{{b}}', [err('0', 'Pente donnée', M_IMG), err('{{a}}', 'Abscisse donnée', M_ABS)]),
           case('0', [err('{{b}}', 'Ordonnée de A', M_ORD), err('{{a}}', 'Abscisse de A', M_ABS2)])],
          ['$A({{a}}\\,;{{b}})$ est sur la courbe : $f({{a}})={{b}}$.', "La tangente $T$ est horizontale : sa pente est nulle, $f'({{a}})=0$."],
          H4, {'a': 1, 'b': -2, 'k': 1}, ['-2', '0'], {0: ['0', '1'], 1: ['-2', '1']}, ['a != b'])], noeud=ND, level=1)

# --- Objectif 5 -------------------------------------------------------------------------------
M_VAL = "Ce serait la valeur de la fonction : le nombre dérivé dit à quelle vitesse elle varie."
M_TOT = "Le nombre dérivé décrit ce qui se passe à cet instant, pas l'évolution depuis le début."
M_ECH = "Tu as échangé les deux nombres : celui entre parenthèses est l'instant ou la quantité."
M_BAI = "Le nombre dérivé est négatif : la grandeur diminue."
M_MOY = "Ce serait un cout moyen : le nombre dérivé concerne l'objet suivant."


def sens(intro, egalite, options, erreurs, variables, vals, etape, conditions=()):
    return V('%s On a $%s$. Cela signifie que :\n\n%s' % (intro, egalite, choix(*options)), variables,
             [case('0', [err(str(i + 1), l, m) for i, (l, m) in enumerate(erreurs)])], [etape],
             'Le nombre dérivé est une vitesse de variation.', vals, ['0'], {0: ['1', '2', '3']}, list(conditions))


BAISSE = [('Valeur', M_VAL), ('Depuis le début', M_TOT), ('Sens', M_BAI)]
modele('O5-interpreter-un-nombre-derive', 'Interpréter un nombre dérivé en situation', 'Vitesse, cout marginal, grandeur qui monte ou qui baisse.', '1SPE-269',
       [sens("La position d'un mobile à l'instant $t$ (en secondes) est $f(t)$ (en mètres).", "f'({{u}})={{w}}",
             ["à l'instant ${{u}}$ s, la vitesse du mobile est de ${{w}}$ m/s", 'en ${{u}}$ s, le mobile a parcouru ${{w}}$ m',
              'entre $0$ et ${{u}}$ s, la vitesse moyenne du mobile est de ${{w}}$ m/s', "à l'instant ${{w}}$ s, la vitesse du mobile est de ${{u}}$ m/s"],
             [('Distance', M_VAL), ('Vitesse moyenne', M_TOT), ('Échange', M_ECH)], [var('u', '2..9'), var('w', '10..30')], {'u': 3, 'w': 12},
             "$f'({{u}})$ est la vitesse instantanée à l'instant ${{u}}$ s : ${{w}}$ m/s."),
        sens('Le cout de production de $q$ objets est $C(q)$, en euros.', "C'({{n}})={{k}}",
             ['produire un objet de plus, au-delà de ${{n}}$, coute environ ${{k}}~\\unit{€}$', 'produire ${{n}}$ objets coute ${{k}}~\\unit{€}$',
              'pour ${{n}}$ objets, chaque objet coute en moyenne ${{k}}~\\unit{€}$', 'produire ${{k}}$ objets coute ${{n}}~\\unit{€}$'],
             [('Cout total', M_VAL), ('Cout moyen', M_MOY), ('Échange', M_ECH)], [var('n', '100|200|500'), var('k', '3..12')], {'n': 200, 'k': 7},
             "$C'({{n}})$ est le cout marginal : l'objet suivant coute environ ${{k}}~\\unit{€}$."),
        sens("La température d'un café, en °C, est $T(t)$ au bout de $t$ minutes.", "T'({{u}})=-{{w}}",
             ['au bout de ${{u}}$ min, la température baisse d\'environ ${{w}}$ °C par minute', 'au bout de ${{u}}$ min, la température est de $-{{w}}$ °C',
              'en ${{u}}$ min, la température a baissé de ${{w}}$ °C', 'au bout de ${{u}}$ min, la température augmente d\'environ ${{w}}$ °C par minute'],
             BAISSE, [var('u', '5..12'), var('w', '2..4')], {'u': 10, 'w': 3},
             "$T'({{u}})$ est la vitesse d'évolution de la température à cet instant ; elle est négative : la température baisse d'environ ${{w}}$ °C par minute."),
        sens("Le volume d'eau d'une cuve qui se vide, en litres, est $V(t)$ au bout de $t$ minutes.", "V'({{u}})=-{{w}}",
             ['au bout de ${{u}}$ min, la cuve perd environ ${{w}}$ L par minute', 'au bout de ${{u}}$ min, il reste ${{w}}$ L dans la cuve',
              'en ${{u}}$ min, la cuve a perdu ${{w}}$ L', 'au bout de ${{u}}$ min, la cuve gagne environ ${{w}}$ L par minute'],
             BAISSE, [var('u', '5..20'), var('w', '25..60')], {'u': 10, 'w': 40},
             "$V'({{u}})$ est la vitesse d'évolution du volume à cet instant ; elle est négative : la cuve perd environ ${{w}}$ L par minute."),
        sens("La température d'un four, en °C, est $T(t)$ au bout de $t$ minutes.", "T'({{u}})={{w}}",
             ['au bout de ${{u}}$ min, la température augmente d\'environ ${{w}}$ °C par minute', 'au bout de ${{u}}$ min, la température est de ${{w}}$ °C',
              'en ${{u}}$ min, la température a augmenté de ${{w}}$ °C', 'la température augmente de ${{w}}$ °C toutes les ${{u}}$ min'],
             [('Valeur', M_VAL), ('Depuis le début', M_TOT), ('Durée', 'La vitesse est donnée par minute.')],
             [var('u', '10..20'), var('w', '2..9')], {'u': 12, 'w': 8},
             "$T'({{u}})$ est la vitesse d'évolution de la température à cet instant : environ ${{w}}$ °C de plus par minute.")],
       noeud=ND, level=2, delay=60)

# --- Objectif 6 -------------------------------------------------------------------------------
DB = DERIV + 'dérivabilité en un point'
M_TH = "En ce nombre, la courbe a une tangente horizontale : $f$ y est dérivable."
modele('O6a-non-derivable-sur-une-courbe', "Trouver où une fonction n'est pas dérivable", 'Une pointe et deux sommets arrondis.', '1SPE-267',
       [V(courbe(['f(x) = ({{w}})*(2*abs(x-({{a}}))-1/2*(x-({{a}}))^2)+({{b}})   bleu'],
                 "Courbe d'une fonction, avec deux sommets arrondis et une pointe.", xy=(6, 6))
          + "\n\nLa fonction $f$ représentée ci-dessus est dérivable partout, sauf en $x=?$.",
          [var('a', '-3..3'), var('b', '-2..2'), var('w', '1|-1')],
          [case('{{a}}', [err('{{eval:a-2}}', 'Tangente horizontale à gauche', M_TH), err('{{eval:a+2}}', 'Tangente horizontale à droite', M_TH),
                          err('{{b}}', 'Ordonnée', "C'est une ordonnée : le nombre cherché est une abscisse.")])],
          ["Au point d'abscisse ${{a}}$, la courbe a une pointe : la pente à gauche et la pente à droite sont différentes, il n'y a pas de tangente.",
           "Aux deux sommets arrondis, la tangente est horizontale : $f$ y est dérivable."],
          "En ce point, la courbe n'a pas de tangente.", {'a': 1, 'b': 0, 'w': 1}, ['1'], {0: ['-1', '3', '0']}, ['a != b', 'abs(a-b) != 2'])],
       noeud=DB, level=1, delay=45)
KABS = '{{k}}\\lvert x{{eval:-a;+}}\\rvert{{b;+}}'
M_HNEG = 'Quand $h < 0$, $\\lvert h\\rvert=-h$.'
modele('O6b-derivabilite-par-le-taux', 'Étudier la dérivabilité avec la valeur absolue', 'k|x − a| + b : taux à droite, taux à gauche, conclusion.', '1SPE-267',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)=' + KABS + '$.\n\nLe taux de variation de $f$ entre ${{a}}$ et ${{a}}+h$ est égal à '
          '$?$ si $h>0$, et à $?$ si $h<0$.\n\nDonc $f$ :\n\n' + choix("n'est pas dérivable en ${{a}}$", 'est dérivable en ${{a}}$', melanger=False),
          [var('k', '2..5;±'), var('a', '1..5;±'), var('b', '1..6;±')],
          [case('{{k}}', [err('{{eval:-k}}', 'Signe', 'Quand $h > 0$, $\\lvert h\\rvert=h$.'), err('{{k}}h', 'Pas de division', 'Il reste à diviser par $h$.')]),
           case('{{eval:-k}}', [err('{{k}}', 'Même taux des deux côtés', M_HNEG), err('{{eval:-k}}h', 'Pas de division', 'Il reste à diviser par $h$.')]),
           case('0', [err('1', 'Conclusion', "Le taux n'a pas la même limite à droite et à gauche : il n'a pas de limite en $0$.")])],
          ['$f({{a}}+h)-f({{a}})={{k}}\\lvert h\\rvert$ : le taux est $\\dfrac{ {{k}}\\lvert h\\rvert }{h}$.',
           'Si $h>0$, il vaut ${{k}}$ ; si $h<0$, il vaut ${{eval:-k}}$.',
           "Quand $h$ tend vers $0$, le taux n'a pas de limite : $f$ n'est pas dérivable en ${{a}}$."],
          'Remplace $x$ par ${{a}}+h$ dans la valeur absolue.', {'k': 3, 'a': 2, 'b': 1}, ['3', '-3', '0'],
          {0: ['-3', '3h'], 1: ['3', '-3h'], 2: ['1']})], noeud=DB, level=2, delay=90)
