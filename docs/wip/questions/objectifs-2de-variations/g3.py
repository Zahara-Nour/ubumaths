"""Écrit les 11 modèles neufs du groupe « Fonctions affines : expression et droite » (objectifs 11 à 15).

Usage : python3 docs/wip/questions/objectifs-2de-variations/g3.py scripts/questions/2de-objectifs-variations-affine
"""
import sys

from socle import *  # noqa: F403

modele = groupe2(sys.argv[1], COEF)
M_ = 'le coefficient directeur $m$ est le nombre qui multiplie $x$.'
P_ = 'l\'ordonnée à l\'origine $p$ est le terme sans $x$.'

# --- Objectif 11 : m et p dans l'expression ----------------------------------------------------------------------------
FA = 'La fonction affine $f$ est définie par $f(x)=%s$. Elle s\'écrit aussi $f(x)=mx+p$, avec $m=?$ et $p=?$.'
H11 = 'Repère le nombre qui multiplie $x$, avec son signe, puis le terme sans $x$.'
ECHM, ECHP = 'Tu as donné $p$ : ' + M_, 'Tu as donné $m$ : ' + P_
modele('O11a-m-et-p', 'Trouver m et p dans l\'expression d\'une fonction affine : cas 1', 'Expression réduite, termes dans le désordre ou absents.', '2-474', [
    variation(FA % '{{p}}-{{k}}x', [var('p', '2..9;±'), var('k', '2..7'), var('m', 'eval:-k')],
              [case('{{m}}', [err('{{k}}', 'Signe oublié', 'Le signe placé devant $x$ fait partie de $m$.'), err('{{p}}', 'm et p échangés', ECHM)]), case('{{p}}', [err('{{m}}', 'm et p échangés', ECHP)])],
              ['On écrit le terme en $x$ en premier : $f(x)=-{{k}}x{{p;+}}$.', '$m={{m}}$ et $p={{p}}$.'], H11, ['p + k != 0', 'p != k']),
    variation(FA % '{{p}}-x', [var('p', '2..9;±')],
              [case('-1', [err('1', 'Signe oublié', 'Le signe placé devant $x$ fait partie de $m$.'), err('0', 'Coefficient invisible', 'Le terme en $x$ est là : quel nombre multiplie $x$ ?')]), case('{{p}}', [err('-1', 'm et p échangés', ECHP)])],
              ['$-x$, c\'est $-1\\times x$ : $f(x)=-1x{{p;+}}$.', '$m=-1$ et $p={{p}}$.'], H11),
    variation(FA % '{{m}}x', [var('m', '2..9;±')],
              [case('{{m}}', [err('0', 'm et p échangés', ECHM)]), case('0', [err('{{m}}', 'm et p échangés', ECHP), err('1', 'Terme absent', 'Il n\'y a pas de terme sans $x$ : quel nombre peut-on ajouter sans rien changer ?')])],
              ['Le nombre qui multiplie $x$ est ${{m}}$. Il n\'y a pas de terme sans $x$ : $p$ est nul.', '$m={{m}}$ et $p=0$.'], H11),
    variation(FA % '{{p}}', [var('p', '2..9;±')],
              [case('0', [err('{{p}}', 'm et p échangés', ECHM), err('1', 'Terme absent', 'Il n\'y a pas de terme en $x$ : par quel nombre $x$ est-il multiplié ?')]), case('{{p}}', [err('0', 'm et p échangés', ECHP)])],
              ['Il n\'y a pas de terme en $x$ : $m$ est nul.', '$m=0$ et $p={{p}}$. La fonction $f$ est constante.'], H11)],
       [{'p': 5, 'k': 3}, {'p': 4}, {'m': -3}, {'p': 7}], delay=30)
H11B = 'Transforme d\'abord l\'expression pour l\'écrire sous la forme $mx+p$.'
modele('O11b-m-et-p', 'Trouver m et p dans l\'expression d\'une fonction affine : cas 2', 'Expression à transformer d\'abord.', '2-474', [
    variation(FA % '{{a}}(x{{b;+}}){{c;+}}', [var('a', '2..6;±'), var('b', '1..6;±'), var('c', '1..9;±'), var('p', 'eval:a*b+c')],
              [case('{{a}}', [err('{{eval:a+c}}', 'Termes ajoutés', 'Développe : $x$ est multiplié seulement par le nombre placé devant la parenthèse.')]), case('{{p}}', [err('{{eval:b+c}}', 'Parenthèse mal développée', 'Le nombre placé devant la parenthèse multiplie aussi le deuxième terme.'), err('{{c}}', 'Terme oublié', 'En développant, un autre terme sans $x$ apparaît.')])],
              ['On développe : $f(x)={{a}}x{{eval:a*b;+}}{{c;+}}={{a}}x{{p;+}}$.', '$m={{a}}$ et $p={{p}}$.'], H11B, ['p != 0', 'b+c != 0', 'b+c != p']),
    variation(FA % '\\dfrac{ {{a}}x{{b;+}} }{ {{d}} }', [var('a', '2..9;±'), var('d', '2..5'), var('q', '1..5;±'), var('b', 'eval:q*d')],
              [case('{{eval:a/d}}', [err('{{a}}', 'Division oubliée', 'Tout le numérateur est divisé : le terme en $x$ aussi.')]), case('{{q}}', [err('{{b}}', 'Division oubliée', 'Tout le numérateur est divisé : le terme sans $x$ aussi.')])],
              ['On divise chaque terme : $f(x)=\\dfrac{ {{a}} }{ {{d}} }x{{b;+}}\\div {{d}}$.', '$m=\\dfrac{ {{a}} }{ {{d}} }$ et $p={{q}}$.'], H11B, ['gcd(abs(a),d) == 1']),
    variation(FA % '{{a}}x{{b;+}}-({{c}}x{{d;+}})', [var('a', '2..9'), var('b', '1..9;±'), var('c', '2..9'), var('d', '1..9;±'), var('m', 'eval:a-c'), var('p', 'eval:b-d')],
              [case('{{m}}', [err('{{eval:a+c}}', 'Termes ajoutés', 'Il y a un signe « moins » devant la parenthèse.')]), case('{{p}}', [err('{{eval:b+d}}', 'Signe dans la parenthèse', 'Le signe « moins » change le signe de tous les termes de la parenthèse.')])],
              ['On supprime la parenthèse en changeant les signes : $f(x)={{a}}x{{b;+}}-{{c}}x{{eval:-d;+}}$.', '$f(x)={{m}}x{{p;+}}$, donc $m={{m}}$ et $p={{p}}$.'], H11B, ['abs(a-c) > 1', 'b != d'])],
       [{'a': 3, 'b': -2, 'c': 4}, {'a': 5, 'd': 3, 'q': -2}, {'a': 7, 'b': 4, 'c': 2, 'd': -3}], delay=60, level=2)

# --- Objectif 12 : l'expression avec la droite -----------------------------------------------------------------------------
DR = 'La droite $\\mathcal{D}$ ci-dessous représente une fonction affine $f$.\n\n'
FIN12 = '\n\nL\'expression de $f$ est $f(x)=?$.'
H12 = 'L\'ordonnée du point où la droite coupe l\'axe vertical donne $p$. Pour $m$, pars d\'un point bien placé : de combien monte ou descend la droite quand tu avances ?'
MONTE = 'Regarde le sens de la droite : si elle monte, $m$ est positif ; si elle descend, $m$ est négatif.'
ECH12 = 'Tu as échangé $m$ et $p$ : le nombre lu sur l\'axe vertical est le terme sans $x$.'


def droite(corps, x, y, grille='1 ; 1'):
    return DR + courbe(x, y, f'f(x) = {corps}   bleu   nom=\\mathcal{{D}}', 'Droite D représentant une fonction affine f.', grille=grille) + FIN12


def frac(s, a, b):
    return f'{"-" if s < 0 else ""}\\frac{{ {a} }}{{ {b} }}'


modele('O12a-expression-droite', 'Trouver l\'expression d\'une fonction affine avec sa droite : cas 1', 'Coefficient directeur entier.', '2-474', [
    variation(droite('({{m}})*x+({{p}})', '-5 ; 5', '-6 ; 6'), [var('m', '2..3;±'), var('p', '-4..4!0')],
              [case('{{m}}x{{p;+}}', [err('{{eval:-m}}x{{p;+}}', 'Signe de m', MONTE), err('{{p}}x{{m;+}}', 'm et p échangés', ECH12)])],
              ['La droite coupe l\'axe vertical au point $(0\\,;{{p}})$ : $p={{p}}$.', 'Quand $x$ augmente de $1$, $f(x)$ {{if:m>0|augmente|diminue}} de ${{eval:abs(m)}}$ : $m={{m}}$.', '$f(x)={{m}}x{{p;+}}$'], H12, ['abs(m) != abs(p)', 'abs(p) != 1'])],
       [{'m': -2, 'p': 3}], delay=60)


def m_fraction(s):
    S, T = ('', 'augmente') if s > 0 else ('-', 'diminue')
    mf = frac(s, '{{a}}', '{{b}}')
    return variation(droite(S + '{{a}}/{{b}}*x+({{p}})', '-5 ; 5', '-6 ; 6'), [var('a', '1..5'), var('b', '2..4'), var('p', '-3..3!0')],
                     [case(mf + 'x{{p;+}}', [err(frac(s, '{{b}}', '{{a}}') + 'x{{p;+}}', 'Quotient renversé', '$m$ est la variation de $f(x)$ divisée par celle de $x$, pas l\'inverse.'), err(frac(-s, '{{a}}', '{{b}}') + 'x{{p;+}}', 'Signe de m', MONTE)])],
                     ['La droite coupe l\'axe vertical au point $(0\\,;{{p}})$ : $p={{p}}$.', f'Quand $x$ augmente de ${{{{b}}}}$, $f(x)$ {T} de ${{{{a}}}}$ : $m={S}\\dfrac{{ {{{{a}}}} }}{{ {{{{b}}}} }}$.', f'$f(x)={S}\\dfrac{{ {{{{a}}}} }}{{ {{{{b}}}} }}x{{{{p;+}}}}$'], H12,
                     ['gcd(a,b) == 1', f'abs(p{"+" if s > 0 else "-"}a) <= 5'])


modele('O12b-expression-droite', 'Trouver l\'expression d\'une fonction affine avec sa droite : cas 2', 'Coefficient directeur en fraction.', '2-474', [m_fraction(1), m_fraction(-1)], [{'a': 2, 'b': 3, 'p': 1}, {'a': 3, 'b': 4, 'p': 2}], delay=90, level=2)
CAR = 'Tu as compté les carreaux : lis les nombres écrits sur les axes.'
modele('O12c-expression-droite', 'Trouver l\'expression d\'une fonction affine avec sa droite : cas 3', 'Axes qui ne sont pas gradués de 1 en 1.', '2-474', [
    variation(droite('({{m}})*x+({{p}})', '-5 ; 5', '-60 ; 60', '1 ; 10'), [var('k', '1..2;±'), var('q', '-4..4!0'), var('m', 'eval:10*k'), var('p', 'eval:10*q')],
              [case('{{m}}x{{p;+}}', [err('{{k}}x{{p;+}}', 'Carreaux comptés', CAR), err('{{eval:-m}}x{{p;+}}', 'Signe de m', MONTE)])],
              ['La droite coupe l\'axe vertical au point $(0\\,;{{p}})$ : $p={{p}}$.', 'Quand $x$ augmente de $1$, $f(x)$ {{if:m>0|augmente|diminue}} de ${{eval:abs(m)}}$ : $m={{m}}$.', '$f(x)={{m}}x{{p;+}}$'], H12),
    variation(droite('({{m}})*x+({{p}})', '-25 ; 25', '-60 ; 60', '5 ; 10'), [var('k', '1..2;±'), var('q', '-4..4!0'), var('m', 'eval:2*k'), var('p', 'eval:10*q')],
              [case('{{m}}x{{p;+}}', [err('{{k}}x{{p;+}}', 'Carreaux comptés', CAR), err('{{eval:10*k}}x{{p;+}}', 'Axe horizontal mal lu', 'Un carreau vers la droite, ce n\'est pas $1$ : lis les nombres écrits sur l\'axe horizontal.')])],
              ['La droite coupe l\'axe vertical au point $(0\\,;{{p}})$ : $p={{p}}$.', 'Quand $x$ augmente de $5$, $f(x)$ {{if:m>0|augmente|diminue}} de ${{eval:abs(10*k)}}$ : $m=\\dfrac{ {{eval:10*k}} }{5}={{m}}$.', '$f(x)={{m}}x{{p;+}}$'], H12)],
       [{'k': 2, 'q': 1}, {'k': -2, 'q': 3}], delay=90, level=2)

# --- Objectifs 13 et 14 : avec deux images ------------------------------------------------------------------------------------
DEUX = 'La fonction $f$ est affine, avec $f({{a}})={{y}}$ et $f({{b}})={{z}}$. '
H13 = 'Calcule la variation de $f(x)$ et la variation de $x$ entre les deux nombres. Que fais-tu de ces deux variations ?'
H14 = 'Trouve d\'abord $m$ avec les deux variations, puis $p$ en remplaçant $x$ par un des deux nombres.'
QUOT = '$m$ est la variation de $f(x)$ divisée par la variation de $x$.'
CALC13 = '$m=\\dfrac{f({{b}})-f({{a}})}{ {{b}}-{{a;()}} }=\\dfrac{ {{eval:z-y}} }{ {{h}} }'
ENT = [var('a', '-5..5!0'), var('h', '2..6'), var('b', 'eval:a+h'), var('m', '2..6;±'), var('p', '-9..9!0'), var('y', 'eval:m*a+p'), var('z', 'eval:m*b+p')]
modele('O13a-m-deux-images', 'Calculer m avec deux images : cas 1', 'Résultat entier.', '2-347', [
    variation(DEUX + 'Elle s\'écrit $f(x)=mx+p$, avec $m=?$.', ENT,
              [case('{{m}}', [err('{{eval:z-y}}', 'Variation de f(x) seule', 'C\'est la variation de $f(x)$ : il reste à la diviser par la variation de $x$.'), err('{{eval:-m}}', 'Signe', 'Soustrais dans le même ordre en haut et en bas.')])],
              [CALC13 + '={{m}}$'], H13, ['b != 0'])], [{'a': -2, 'h': 3, 'm': -4, 'p': 5}], delay=45)
FRA = [var('a', '-4..6!0'), var('h', '2..7'), var('b', 'eval:a+h'), var('n', '1..9;±'), var('y', '-9..9'), var('z', 'eval:y+n')]
modele('O13b-m-deux-images', 'Calculer m avec deux images : cas 2', 'Résultat en fraction.', '2-347', [
    variation(DEUX + 'Elle s\'écrit $f(x)=mx+p$, avec $m=?$.', FRA,
              [case('{{eval:n/h}}', [err('{{eval:h/n}}', 'Quotient renversé', QUOT + ' Ton quotient est renversé.'), err('{{eval:-n/h}}', 'Signe', 'Soustrais dans le même ordre en haut et en bas.')])],
              [CALC13 + '$'], H13, ['b != 0', 'gcd(abs(n),h) == 1'])], [{'a': 2, 'h': 5, 'n': 3, 'y': 4}], delay=60, level=2)
PIM = 'Tu as pris une des images données pour $p$ : $p$ est l\'image de $0$.'
modele('O14a-expression-deux-images', 'Trouver l\'expression d\'une fonction affine avec deux images : cas 1', 'Coefficient directeur entier.', '2-474', [
    variation(DEUX + 'Son expression est $f(x)=?$.', ENT,
              [case('{{m}}x{{p;+}}', [err('{{m}}x{{y;+}}', 'Image prise pour p', PIM), err('{{m}}x{{eval:y+m*a;+}}', 'Signe dans le calcul de p', 'Vérifie le calcul de $p$ : remplace $x$ par un des deux nombres dans ta réponse.')])],
              [CALC13 + '={{m}}$', '$f({{a}})={{y}}$ : ${{m}}\\times {{a;()}}+p={{y}}$, donc $p={{y}}{{eval:-m*a;+}}={{p}}$.', '$f(x)={{m}}x{{p;+}}$'], H14, ['b != 0', 'y != 0', 'y+m*a != 0'])], [{'a': -2, 'h': 3, 'm': -4, 'p': 5}], delay=90, level=2)


def expr_fraction(s):
    S = '' if s > 0 else '-'
    mf, md = frac(s, '{{n}}', '{{h}}'), f'{S}\\dfrac{{ {{{{n}}}} }}{{ {{{{h}}}} }}'
    return variation(DEUX + 'Son expression est $f(x)=?$.',
                     [var('h', '2..5'), var('j', '1..2;±'), var('a', 'eval:h*j'), var('g', '1..2'), var('b', 'eval:a+g*h'), var('n', '1..7'), var('p', '-6..6!0'), var('y', f'eval:{S}n*j+p'), var('z', f'eval:{S}n*(j+g)+p')],
                     [case(mf + 'x{{p;+}}', [err(frac(s, '{{h}}', '{{n}}') + 'x{{p;+}}', 'Quotient renversé', QUOT + ' Ton quotient est renversé.'), err(mf + 'x{{y;+}}', 'Image prise pour p', PIM)])],
                     [f'$m=\\dfrac{{f({{{{b}}}})-f({{{{a}}}})}}{{ {{{{b}}}}-{{{{a;()}}}} }}=\\dfrac{{ {{{{eval:z-y}}}} }}{{ {{{{eval:g*h}}}} }}{{{{if:g>1|={md}|}}}}$', f'$f({{{{a}}}})={{{{y}}}}$ : ${md}\\times {{{{a;()}}}}+p={{{{y}}}}$, donc $p={{{{y}}}}{{{{eval:p-y;+}}}}={{{{p}}}}$.', f'$f(x)={md}x{{{{p;+}}}}$'], H14,
                     ['b != 0', 'y != 0', 'gcd(n,h) == 1', 'n != 1'])


modele('O14b-expression-deux-images', 'Trouver l\'expression d\'une fonction affine avec deux images : cas 2', 'Coefficient directeur en fraction.', '2-474', [expr_fraction(1), expr_fraction(-1)],
       [{'h': 3, 'j': 1, 'g': 2, 'n': 2, 'p': 4}, {'h': 4, 'j': -2, 'g': 1, 'n': 3, 'p': -1}], delay=120, level=3)

# --- Objectif 15 : de combien f(x) varie ------------------------------------------------------------------------------------------
H15 = 'De combien varie $f(x)$ quand $x$ augmente de $1$ ? Et ensuite ?'
modele('O15a-variation', 'Calculer de combien f(x) varie : cas 1', 'Avec la formule.', '2-347', [
    variation('La fonction $f$ est définie par $f(x)={{m}}x{{p;+}}$.\n\nQuand $x$ augmente de ${{h}}$, $f(x)$ varie de $?$. (Écris un nombre négatif si $f(x)$ diminue.)', [var('m', '2..9;±'), var('p', '1..9;±'), var('h', '2..9')],
              [case('{{eval:m*h}}', [err('{{eval:m*h+p}}', 'Image calculée', 'C\'est l\'image d\'un nombre : on demande une variation, une différence de deux images.'), err('{{m}}', 'Variation pour 1', 'C\'est la variation quand $x$ augmente de $1$.'), err('{{eval:-m*h}}', 'Signe', 'Regarde le signe de $m$ : $f(x)$ augmente-t-il ou diminue-t-il ?')])],
              ['Quand $x$ augmente de $1$, $f(x)$ varie de ${{m}}$.', 'Quand $x$ augmente de ${{h}}$, $f(x)$ varie de ${{m}}\\times {{h}}={{eval:m*h}}$.'], H15, ['m*h+p != m', 'm*h+p != -m*h'])],
       [{'m': -3, 'p': 5, 'h': 4}], delay=30)


def concret(texte, vs, fin, juste, erreurs, etapes, conditions=None):
    return variation(texte + '\n\n' + fin, vs, [case(juste, erreurs)], etapes, 'Le terme sans $x$ change-t-il quand $x$ augmente ? De combien varie le résultat pour une unité de plus ?', conditions)


FIXE = 'Le terme sans $x$ ne change pas : il ne compte pas dans la variation.'
UN = 'C\'est la variation pour une seule unité de plus.'
modele('O15b-variation', 'Calculer de combien f(x) varie : cas 2', 'Dans une situation concrète.', '2-347', [
    concret('Le prix d\'une course de taxi de $x$ kilomètres est, en euros, $f(x)={{m}}x{{p;+}}$.', [var('m', '2..4'), var('p', '3..8'), var('h', '3..9')], 'Si la course fait ${{h}}$ kilomètres de plus, on paie $?~\\unit{€}$ de plus.', '{{eval:m*h}}',
            [err('{{eval:m*h+p}}', 'Prix total calculé', FIXE), err('{{m}}', 'Une seule unité', UN)], ['Chaque kilomètre de plus coûte ${{m}}~\\unit{€}$.', 'Pour ${{h}}$ kilomètres de plus : ${{m}}\\times {{h}}={{eval:m*h}}~\\unit{€}$.']),
    concret('Une bougie brûle. Sa hauteur, en centimètres, au bout de $x$ heures est $f(x)={{p}}-{{m}}x$.', [var('m', '2..3'), var('p', '24..30'), var('h', '2..5')], 'En ${{h}}$ heures, la bougie perd $?$ cm.', '{{eval:m*h}}',
            [err('{{eval:p-m*h}}', 'Hauteur restante', 'C\'est la hauteur qui reste : on demande ce que la bougie perd.'), err('{{m}}', 'Une seule unité', UN)], ['En une heure, la bougie perd ${{m}}$ cm.', 'En ${{h}}$ heures : ${{m}}\\times {{h}}={{eval:m*h}}$ cm.'], ['p != 2*m*h']),
    concret('En montagne, la température à $x$ kilomètres d\'altitude est, en degrés, $f(x)={{p}}-6x$.', [var('p', '15..25'), var('h', '2..4')], 'Quand on monte de ${{h}}$ kilomètres, la température baisse de $?$ degrés.', '{{eval:6*h}}',
            [err('{{eval:p-6*h}}', 'Température calculée', 'C\'est une température : on demande de combien elle baisse.'), err('6', 'Une seule unité', UN)], ['Pour un kilomètre de plus, la température baisse de $6$ degrés.', 'Pour ${{h}}$ kilomètres : $6\\times {{h}}={{eval:6*h}}$ degrés.'], ['p != 12*h', 'p-6*h != 6'])],
       [{'m': 2, 'p': 5, 'h': 6}, {'m': 2, 'p': 25, 'h': 3}, {'p': 20, 'h': 3}], delay=45)
