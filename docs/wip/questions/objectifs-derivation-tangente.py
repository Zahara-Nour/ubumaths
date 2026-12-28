"""Écrit les modèles neufs des objectifs « Tangente » (7 à 11) de la dérivation, 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-derivation-progress.md.

Usage : python3 docs/wip/questions/objectifs-derivation-tangente.py scripts/questions/1spe-objectifs-derivation-tangente
"""
import sys

from objectifs_derivation_commun import DERIV, WARN, V, X, case, courbe, dec, err, groupe, var

TG, APP = DERIV + 'tangente', DERIV + 'approximation affine'
modele = groupe(sys.argv[1], TG)

# --- Objectif 7 -------------------------------------------------------------------------------
TRACE = ("Voici la courbe $\\mathcal{C}_f$ d'une fonction $f$ et son point $A$ d'abscisse ${{a}}$. On sait que $f'({{a}})=%s$.\n\n"
         'Trace la tangente à $\\mathcal{C}_f$ au point $A$.\n\n%s')
D1 = "Courbe d'une fonction et un point A de la courbe, dans un repère gradué de 1 en 1."
D2 = 'La même courbe et sa tangente au point A, en pointillés, qui passe aussi par le point B.'


def trace(pente, latex, ordonnee, avance, monte, variables, cond, vals, justes, faux):
    f = 'f(x) = {{k}}/2*(x-({{a}}))^2+(%s)*(x-({{a}}))+({{b}})   bleu   nom=C_f' % pente
    g = 'g(x) = (%s)*(x-({{a}}))+({{b}})' % pente
    return V(TRACE % (latex, courbe([f], D1, 'A({{a}} ; f({{a}}))', plus=['tracer: y = (%s)*x+%s' % (pente, ordonnee)])), variables, [],
             ["La tangente passe par $A({{a}}\\,;{{b}})$ et a pour coefficient directeur $f'({{a}})=" + latex + '$.',
              "Depuis $A$, on avance de $%d$ et l'ordonnée varie de ${{%s}}$ : on arrive en $B({{eval:a+%d}}\\,;{{eval:b+%s}})$." % (avance, monte, avance, monte),
              courbe([f, g + '   rouge   pointillé'], D2, 'A({{a}} ; {{b}}), B({{eval:a+%d}} ; {{eval:b+%s}})' % (avance, monte))],
             "Pars du point $A$ : le nombre dérivé dit de combien on monte ou on descend quand on avance de $1$.", vals, justes, None, cond, faux)


modele('O7a-tracer-tangente-entiere', 'Tracer la tangente en un point : cas 1', 'Pente entière.', '1SPE-271',
       [trace('{{s}}', '{{s}}', '({{eval:b-s*a}})', 1, 's', [var('a', '1..3;±'), var('b', '-3..3'), var('k', '1..2;±'), var('s', '2|3|-2|-3')], ['abs(b+s) <= 4'],
              {'a': 1, 'b': 2, 'k': 1, 's': 2}, ['1;2/2;4'],
              [('deux autres nœuds', ['0;0/-1;-2'], 'correct'), ('pente opposée', ['1;2/2;0'], 'incorrect'), ('pente inverse', ['1;2/3;3'], 'incorrect'),
               ('bonne pente, mauvais point', ['0;2/1;4'], 'incorrect')])], level=1, delay=60)
modele('O7b-tracer-tangente-fraction', 'Tracer la tangente en un point : cas 2', 'Pente en fraction.', '1SPE-271',
       [trace('{{t}}/2', '{{eval:t/2}}', '({{eval:2*b-t*a}})/2', 2, 't', [var('a', '1..3;±'), var('b', '-3..3'), var('k', '1..2;±'), var('t', '1|3|-1|-3')], ['abs(b+t) <= 4'],
              {'a': 2, 'b': 1, 'k': -1, 't': 1}, ['2;1/4;2'],
              [('deux autres nœuds', ['0;0/4;2'], 'correct'), ('pente opposée', ['2;1/4;0'], 'incorrect'), ('pente inverse', ['2;1/3;3'], 'incorrect')])],
       level=2, delay=75)

# --- Objectif 8 -------------------------------------------------------------------------------
LIRE = ("Voici la courbe $\\mathcal{C}_f$ d'une fonction $f$ (trait plein) et sa tangente $T$ au point $A$ (en pointillés).\n\n%s\n\n"
        "La tangente $T$ a pour équation $y=?$.")
M_ECH = "Tu as échangé les deux nombres : le coefficient directeur multiplie $x$."
M_DESC = "Regarde le sens de la droite : si elle descend, son coefficient directeur est négatif."
M_VH = "Le coefficient directeur est l'écart des ordonnées divisé par l'écart des abscisses."
M_ORD = "Le nombre ajouté se lit sur l'axe des ordonnées, pas au point $A$."


def lire(pente, latex, m, variables, cond, vals, juste, fausses):
    f = 'f(x) = {{k}}/2*(x-({{a}}))^2+(%s)*(x-({{a}}))+({{b}})   bleu' % pente
    g = 'g(x) = (%s)*x+({{p}})   rouge   pointillé' % pente
    return V(LIRE % courbe([f, g], "Courbe d'une fonction et sa tangente T, en pointillés, au point A.", 'A({{a}} ; f({{a}}))'), [X] + variables,
             [case('{{eval:%s*x+p}}' % m, [err('{{eval:p*x+%s}}' % m, 'Nombres échangés', M_ECH), err('{{eval:-(%s)*x+p}}' % m, 'Signe', M_DESC),
                                           err('{{eval:1/(%s)*x+p}}' % m, 'Quotient renversé', M_VH), err('{{eval:%s*x+b}}' % m, 'Ordonnée de A', M_ORD)])],
             ["$T$ coupe l'axe des ordonnées en $P(0\\,;{{p}})$ : son ordonnée à l'origine est ${{p}}$.",
              '$T$ passe aussi par $A({{a}}\\,;{{b}})$ : son coefficient directeur est $\\dfrac{ {{b}}{{eval:-p;+}} }{ {{a}} }=' + latex + '$.',
              'Donc $T$ a pour équation $y={{eval:%s*x+p}}$.' % m], "Lis l'ordonnée à l'origine, puis le coefficient directeur.",
             vals, [juste], {0: fausses}, ['abs(p) <= 4', 'p != 0'] + cond)


modele('O8a-lire-equation-tangente-entiere', "Lire l'équation d'une tangente : cas 1", 'Pente entière.', '1SPE-261',
       [lire('{{s}}', '{{s}}', 's', [var('a', '1..3;±'), var('b', '-3..3'), var('s', '2|3|-2|-3'), var('k', '1..2;±'), var('p', 'eval:b-s*a')], ['p != s'],
             {'a': 2, 'b': 3, 's': 2, 'k': 1, 'p': -1}, '2x-1', ['-x+2', '-2x-1', '\\frac{1}{2}x-1', '2x+3'])], level=2, delay=75, options=WARN)
modele('O8b-lire-equation-tangente-fraction', "Lire l'équation d'une tangente : cas 2", 'Pente en fraction.', '1SPE-261',
       [lire('{{t}}/2', '{{eval:t/2}}', '(t/2)', [var('a', '2|4|-2|-4'), var('b', '-3..3'), var('t', '1|3|-1|-3'), var('k', '1..2;±'), var('p', 'eval:b-t*a/2')], [],
             {'a': 2, 'b': 1, 't': 3, 'k': 1, 'p': -2}, '\\frac{3}{2}x-2', ['-2x+\\frac{3}{2}', '-\\frac{3}{2}x-2', '\\frac{2}{3}x-2', '\\frac{3}{2}x+1'])],
       level=2, delay=90, options=WARN)

# --- Objectif 9 -------------------------------------------------------------------------------
EQ = "\n\nLa tangente à $\\mathcal{C}_f$ au point d'abscisse ${{a}}$ a pour équation réduite $y=?$."
M_A = "Le terme en $x-a$ se développe : il manque un nombre."
M_SA = "Dans l'équation, on écrit $x-a$ : attention au signe."
M_FFP = "Tu as échangé $f(a)$ et $f'(a)$ : le nombre dérivé est la pente."
H9 = "Il faut l'image et le nombre dérivé en ${{a}}$."
modele('O9a-equation-tangente-polynome', "Trouver l'équation d'une tangente : cas 1", 'Second degré.', '1SPE-272',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:m*x^2+n*x+c}}$, de courbe $\\mathcal{C}_f$.' + EQ,
          [X, var('m', '1..3;±'), var('n', '1..6;±'), var('c', '1..9;±'), var('a', '1..3;±'), var('y', 'eval:m*a^2+n*a+c'), var('s', 'eval:2*m*a+n')],
          [case('{{eval:s*x+y-s*a}}', [err('{{eval:y*x+s-y*a}}', "f(a) et f′(a) échangés", M_FFP), err('{{eval:s*x+y+s*a}}', 'Signe de a', M_SA),
                                       err('{{eval:s*x+y}}', 'Produit non développé', M_A)])],
          ["$f({{a}})={{y}}$ et $f'(x)={{eval:2*m*x+n}}$, donc $f'({{a}})={{s}}$.", "$y=f'({{a}})(x{{eval:-a;+}})+f({{a}})$, donc $y={{s}}(x{{eval:-a;+}}){{y;+}}$, soit $y={{eval:s*x+y-s*a}}$."],
          H9, {'m': 2, 'n': -3, 'c': 4, 'a': 2, 'y': 6, 's': 5}, ['5x-4'], {0: ['6x-7', '5x+16', '5x+6']}, ['s != 0', 's != y', 'abs(s) != 1', 'y != 0'])],
       level=2, delay=120)
modele('O9b-equation-tangente-inverse', "Trouver l'équation d'une tangente : cas 2", 'Fonction k/x.', '1SPE-272',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}^*$ par $f(x)=\\dfrac{ {{k}} }{x}$, de courbe $\\mathcal{C}_f$.' + EQ,
          [X, var('k', '2..8'), var('a', '2|3|-2|-3')],
          [case('{{eval:(-k/a^2)*x+2*k/a}}', [err('{{eval:(k/a^2)*x}}', 'Signe de la dérivée', "La dérivée de $\\dfrac{1}{x}$ est négative : regarde le signe."),
                                             err('{{eval:(-k/a^2)*x+k/a}}', 'Produit non développé', M_A),
                                             err('{{eval:(-k/a^2)*x}}', 'Signe de a', M_SA)])],
          ["$f'(x)=-\\dfrac{ {{k}} }{x^2}$, donc $f({{a}})={{eval:k/a}}$ et $f'({{a}})={{eval:-k/a^2}}$.",
           '$y=f\'({{a}})(x{{eval:-a;+}})+f({{a}})$, soit $y={{eval:(-k/a^2)*x+2*k/a}}$.'], H9,
          {'k': 4, 'a': 2}, ['-x+4'], {0: ['x', '-x+2', '-x']})], level=3, delay=150, options=WARN)

# --- Objectif 10 ------------------------------------------------------------------------------
modele('O10a-tangente-parallele', 'Trouver où la tangente a une pente donnée : cas 1', 'Second degré, tangente parallèle à une droite.', '1SPE-272',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:m*x^2+n*x+c}}$, de courbe $\\mathcal{C}_f$, et $d$ la droite d\'équation $y={{eval:s*x+p}}$.\n\n'
          "La tangente à $\\mathcal{C}_f$ est parallèle à $d$ au point d'abscisse $?$.",
          [X, var('m', '1..3;±'), var('n', '1..6;±'), var('c', '1..5;±'), var('a', '1..4;±'), var('s', 'eval:2*m*a+n'), var('p', '1..9;±')],
          [dec(case('{{a}}', [err('{{eval:-n/(2*m)}}', 'Tangente horizontale', "Tu as cherché où la tangente est horizontale : ici sa pente est celle de $d$."),
                              err('{{eval:-a}}', 'Signe', "Vérifie en remplaçant dans $f'(x)$ : tu dois retrouver la pente de $d$."),
                              err('{{eval:s/(2*m)}}', 'Terme en x oublié', "Le terme en $x$ a pour dérivée son coefficient : ne l'oublie pas.")]))],
          ["Deux droites parallèles ont le même coefficient directeur : on cherche $x$ tel que $f'(x)={{s}}$.",
           "$f'(x)={{eval:2*m*x+n}}$, et ${{eval:2*m*x+n}}={{s}}$ pour $x={{a}}$."], "Deux droites parallèles ont le même coefficient directeur.",
          {'m': 1, 'n': 2, 'c': 3, 'a': 2, 's': 6, 'p': 1}, ['2'], {0: ['-1', '-2', '3']}, ['s != 0', '2*m*a != -n', 'n != 2*m*a', '2*m*a != -2*n'])], level=2, delay=90)
M_ORDRE = "Commence par la plus petite des deux abscisses."
M_SR = "Vérifie en remplaçant dans $f'(x)$ : tu dois trouver $0$."
modele('O10b-tangentes-horizontales', 'Trouver où la tangente a une pente donnée : cas 2', 'Degré 3, deux tangentes horizontales.', '1SPE-272',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:2*w*x^3-3*w*(r+t)*x^2+6*w*r*t*x+c}}$, de courbe $\\mathcal{C}_f$.\n\n'
          "La tangente à $\\mathcal{C}_f$ est horizontale en deux points, d'abscisses $?$ et $?$ (de la plus petite à la plus grande).",
          [X, var('w', '1|-1'), var('r', '-3..2'), var('d', '1..3'), var('t', 'eval:r+d'), var('c', '1..5;±')],
          [case('{{r}}', [err('{{t}}', 'Ordre', M_ORDRE), err('{{eval:-t}}', 'Signes', M_SR)]), case('{{t}}', [err('{{r}}', 'Ordre', M_ORDRE), err('{{eval:-r}}', 'Signes', M_SR)])],
          ["La tangente est horizontale quand $f'(x)=0$.",
           "$f'(x)={{eval:6*w*x^2-6*w*(r+t)*x+6*w*r*t}}$ : ce trinôme a pour racines ${{r}}$ et ${{t}}$."],
          "Quelle est la pente d'une droite horizontale ?", {'w': 1, 'r': 1, 'd': 2, 't': 3, 'c': 2}, ['1', '3'], {0: ['3', '-3'], 1: ['1', '-1']},
          ['r != 0', 't != 0', 'r + t != 0'])], level=2, delay=120)

# --- Objectif 11 ------------------------------------------------------------------------------
M_H = "Le nombre dérivé se multiplie par l'écart $h$ entre les deux nombres."
M_SG = "Regarde si le nombre est un peu plus grand ou un peu plus petit que le nombre de départ."
modele('O11a-valeur-approchee-donnees', 'Trouver une valeur approchée avec la tangente : cas 1', 'f(a) et f′(a) donnés.', '1SPE-273',
       [V("$f$ est une fonction dérivable sur $\\mathbb{R}$, avec $f({{a}})={{y}}$ et $f'({{a}})={{k}}$.\n\n"
          "À l'aide de la tangente au point d'abscisse ${{a}}$, on trouve $f({{eval:a+hh/10;d}})\\approx ?$.",
          [var('a', '1..5'), var('y', '1..9;±'), var('k', '2..6;±'), var('hh', '1..3;±')],
          [case('{{eval:y+k*hh/10;d}}', [err('{{eval:y-k*hh/10;d}}', 'Signe', M_SG), err('{{eval:y+k}}', 'Écart oublié', M_H),
                                         err('{{eval:k*hh/10;d}}', 'Image oubliée', 'On part de $f(a)$ : il faut ajouter cette image.')])],
          ["$f(a+h)\\approx f(a)+f'(a)h$, avec $a={{a}}$ et $h={{eval:hh/10;d}}$.",
           '$f({{eval:a+hh/10;d}})\\approx{{y}}{{k;+}}\\times({{eval:hh/10;d}})$, soit ${{eval:y+k*hh/10;d}}$.'], "Près de $A$, la courbe et sa tangente sont presque confondues.",
          {'a': 2, 'y': 5, 'k': -3, 'hh': 1}, ['4{,}7'], {0: ['5{,}3', '2', '-0{,}3']})], noeud=APP, level=1, delay=60)
APX = "À l'aide d'une tangente, on trouve la valeur approchée $%s\\approx ?$."
HX = 'Choisis une fonction et un nombre proche dont l\'image est facile.'
M_2 = "Il manque un facteur dans le nombre dérivé : reprends la dérivée."
modele('O11b-valeur-approchee-fonction-a-trouver', 'Trouver une valeur approchée avec la tangente : cas 2', 'Fonction et point à choisir : racine, inverse, carré.', '1SPE-273',
       [V(APX % '\\sqrt{ {{eval:r^2+hh/100;d}} }', [var('r', '2|4|5'), var('hh', '2|4|6|8|-2|-4|-6|-8')],
          [case('{{eval:r+hh/(200*r);d}}', [err('{{eval:r+hh/(100*r);d}}', '2 oublié', M_2), err('{{eval:r-hh/(200*r);d}}', 'Signe', M_SG)])],
          ["On prend $f(x)=\\sqrt{x}$, $a={{eval:r^2}}$ et $h={{eval:hh/100;d}}$ : $f(a)={{r}}$ et $f'(a)=\\dfrac{1}{2\\sqrt{a}}=\\dfrac{1}{ {{eval:2*r}} }$.",
           '$f(a)+f\'(a)h={{r}}+\\dfrac{ {{eval:hh/100;d}} }{ {{eval:2*r}} }={{eval:r+hh/(200*r);d}}$.'], HX,
          {'r': 2, 'hh': 2}, ['2{,}005'], {0: ['2{,}01', '1{,}995']}),
        V(APX % '\\dfrac{1}{ {{eval:a+hh/100;d}} }', [var('a', '1|2'), var('hh', '1..5;±')],
          [case('{{eval:1/a-hh/(100*a^2);d}}', [err('{{eval:1/a+hh/(100*a^2);d}}', 'Signe', "La dérivée de $\\dfrac{1}{x}$ est négative : regarde le signe.")])],
          ["On prend $f(x)=\\dfrac{1}{x}$, $a={{a}}$ et $h={{eval:hh/100;d}}$ : $f(a)={{eval:1/a}}$ et $f'(a)=-\\dfrac{1}{a^2}={{eval:-1/a^2}}$.",
           "$f(a)+f'(a)h={{eval:1/a-hh/(100*a^2);d}}$."], HX, {'a': 1, 'hh': -2}, ['1{,}02'], {0: ['0{,}98']}),
        V(APX % '{{eval:a+hh/1000;d}}^2', [var('a', '1..3'), var('hh', '1..9;±')],
          [case('{{eval:a^2+2*a*hh/1000;d}}', [err('{{eval:a^2+a*hh/1000;d}}', '2 oublié', M_2), err('{{eval:a^2-2*a*hh/1000;d}}', 'Signe', M_SG)])],
          ["On prend $f(x)=x^2$, $a={{a}}$ et $h={{eval:hh/1000;d}}$ : $f(a)={{eval:a^2}}$ et $f'(a)=2a={{eval:2*a}}$.",
           "$f(a)+f'(a)h={{eval:a^2}}+{{eval:2*a}}\\times({{eval:hh/1000;d}})={{eval:a^2+2*a*hh/1000;d}}$."], HX,
          {'a': 1, 'hh': 3}, ['1{,}006'], {0: ['1{,}003', '0{,}994']})], noeud=APP, level=2, delay=120)
