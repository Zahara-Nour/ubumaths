"""Groupe « Images et antécédents » : O1a, O2a, O2b, O4a, O4b.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions/g1.py scripts/questions/3e-objectifs-fonctions-images
"""
import sys

from base3 import *  # noqa: F403

modele = groupe(sys.argv[1], IMAGES3, N3)

# --- O1a : de l'égalité aux mots ---------------------------------------------------------------------------
V1 = [var('a', '-9..9'), var('b', '-9..9')]
H1 = 'Dans $f(3)=7$, le nombre entre parenthèses est le nombre de départ ; après le signe égal, on lit son image.'
ANTE = case('{{a}}', [err('{{b}}', 'Image et antécédent échangés', 'Ce nombre est le résultat, donc l\'image : ici, on attend l\'antécédent.')])
IMA = case('{{b}}', [err('{{a}}', 'Image et antécédent échangés', 'Ce nombre est entre les parenthèses, c\'est l\'antécédent : ici, on attend l\'image.')])
modele('O1a-image-antecedent-phrase', 'Compléter une phrase avec image et antécédent', 'À partir d\'une égalité comme f(3) = 7.', '3-040',
       [variation('On sait que $%s({{a}})={{b}}$.\n\n%s' % (nom, phrase), V1, cases,
                  ['${{a}}$ est entre les parenthèses : c\'est l\'antécédent. ${{b}}$ est le résultat : c\'est l\'image.', fin], H1, differents('a', 'b'))
        for nom, phrase, cases, fin in [
            ('f', 'L\'image de $?$ par $f$ est $?$.', [ANTE, IMA], 'L\'image de ${{a}}$ par $f$ est ${{b}}$.'),
            ('g', 'Un antécédent de $?$ par $g$ est $?$.', [IMA, ANTE], 'Un antécédent de ${{b}}$ par $g$ est ${{a}}$.'),
            ('h', '$?$ est l\'image de $?$ par $h$.', [IMA, ANTE], '${{b}}$ est l\'image de ${{a}}$ par $h$.'),
            ('f', '$?$ est un antécédent de $?$ par $f$.', [ANTE, IMA], '${{a}}$ est un antécédent de ${{b}}$ par $f$.')]],
       [{'a': -2, 'b': 5}] * 4, delay=30)

# --- O2a : formule du premier degré, nombre négatif ---------------------------------------------------------
H2 = 'Remplace $x$ par $({{n}})$, avec les parenthèses ; calcule le produit d\'abord.'
AB = [var('a', '2..9;±'), var('b', '1..9;±'), var('n', '-6..-2')]
SIGNE = err('{{eval:-a*n+b}}', 'Signe du produit', 'Vérifie le signe du produit : ${{a}}$ est multiplié par un nombre négatif.')
CONST = err('{{eval:a*n}}', 'Terme constant oublié', 'Ton produit est juste ; il reste à ajouter ${{b}}$.')
modele('O2a-image-premier-degre', 'Calculer une image : formule du premier degré', 'Image d\'un nombre négatif.', '3-040',
       [variation(DEF3 % '{{a}}x{{b;+}}' + '\n\n$f({{n}})=?$', AB, [case('{{eval:a*n+b}}', [SIGNE, CONST, err('{{eval:a*(n+b)}}', 'Priorités', 'La multiplication passe avant l\'addition : calcule le produit d\'abord.')])],
                  ['On remplace $x$ par ${{n}}$ : $f({{n}})={{a}}\\times({{n}}){{b;+}}$.', '$f({{n}})={{eval:a*n}}{{b;+}}={{eval:a*n+b}}$.'], H2, differents('a*n+b', '-a*n+b', 'a*n', 'a*(n+b)')),
        variation(DEF3 % '{{b}}{{a;+}}x' + '\n\n$f({{n}})=?$', AB, [case('{{eval:a*n+b}}', [SIGNE, CONST, err('{{eval:(a+b)*n}}', 'Priorités', 'La multiplication passe avant l\'addition : seul ${{a}}$ est multiplié par $x$.')])],
                  ['On remplace $x$ par ${{n}}$ : $f({{n}})={{b}}{{a;+}}\\times({{n}})$.', '$f({{n}})={{b}}{{eval:a*n;+}}={{eval:a*n+b}}$.'], H2, differents('a*n+b', '-a*n+b', 'a*n', '(a+b)*n'))],
       [{'a': 3, 'b': -5, 'n': -2}, {'a': -4, 'b': 7, 'n': -3}], delay=45)

# --- O2b : produit de deux parenthèses ----------------------------------------------------------------------
H2B = 'Remplace $x$ par $({{n}})$ dans chaque parenthèse, calcule chacune, puis multiplie.'
SOMME = 'Les deux parenthèses se multiplient : fais leur produit, pas leur somme.'
modele('O2b-image-parentheses', 'Calculer une image : formule avec deux parenthèses', 'Produit de deux parenthèses.', '3-040',
       [variation(DEF3 % '({{a}}x{{b;+}})(x{{c;+}})' + '\n\n$f({{n}})=?$', [var('a', '2..4'), var('b', '1..6;±'), var('c', '1..6;±'), var('n', '-4..-1')],
                  [case('{{eval:(a*n+b)*(n+c)}}', [err('{{eval:(a*n+b)+(n+c)}}', 'Somme au lieu du produit', SOMME),
                                                    err('{{eval:(-a*n+b)*(n+c)}}', 'Signe du produit', 'Recalcule la première parenthèse : ${{a}}$ est multiplié par un nombre négatif.'),
                                                    err('{{eval:a*n*n+b*c}}', 'Produits oubliés', 'Il manque des produits. Calcule plutôt chaque parenthèse, puis multiplie.')])],
                  ['On remplace $x$ par ${{n}}$ : $f({{n}})=\\left({{a}}\\times({{n}}){{b;+}}\\right)\\left({{n}}{{c;+}}\\right)$.', 'La première parenthèse vaut ${{eval:a*n+b}}$, la seconde vaut ${{eval:n+c}}$.', '$f({{n}})={{eval:a*n+b;()}}\\times{{eval:n+c;()}}={{eval:(a*n+b)*(n+c)}}$.'],
                  H2B, ['a*n+b != 0', 'n+c != 0'] + differents('(a*n+b)*(n+c)', '(a*n+b)+(n+c)', '(-a*n+b)*(n+c)', 'a*n*n+b*c')),
        variation(DEF3 % '(x{{b;+}})({{c}}-x)' + '\n\n$f({{n}})=?$', [var('b', '1..6;±'), var('c', '1..9'), var('n', '-5..-1')],
                  [case('{{eval:(n+b)*(c-n)}}', [err('{{eval:(n+b)+(c-n)}}', 'Somme au lieu du produit', SOMME),
                                                  err('{{eval:(n+b)*(c+n)}}', 'Soustraire un négatif', 'Dans la seconde parenthèse, on soustrait un nombre négatif : cela revient à ajouter son opposé.')])],
                  ['On remplace $x$ par ${{n}}$ : $f({{n}})=\\left({{n}}{{b;+}}\\right)\\left({{c}}-({{n}})\\right)$.', 'La première parenthèse vaut ${{eval:n+b}}$, la seconde vaut ${{eval:c-n}}$.', '$f({{n}})={{eval:n+b;()}}\\times{{eval:c-n;()}}={{eval:(n+b)*(c-n)}}$.'],
                  H2B, ['n+b != 0'] + differents('(n+b)*(c-n)', '(n+b)+(c-n)', '(n+b)*(c+n)'))],
       [{'a': 2, 'b': -1, 'c': 3, 'n': -2}, {'b': 4, 'c': 3, 'n': -2}], delay=60)

# --- O4a, O4b : image ou antécédent dans une situation, mêmes choix partout -----------------------------------
H4 = 'Le nombre ${{k}}$ remplace-t-il la lettre entre les parenthèses, ou est-il le résultat ?'
RESULTAT = ('Résultat pris pour le départ', '${{k}}$ est ici le résultat : il ne remplace pas la lettre entre les parenthèses.')
DEPART = ('Départ pris pour le résultat', '${{k}}$ est ici le nombre de départ : il remplace la lettre entre les parenthèses.')
ZERO = 'Le nombre donné par la question est ${{k}}$ : c\'est lui qu\'il faut utiliser.'


def situation(contexte, nom, lettre, cherche, juste, variables, etape, conditions=None):
    options = [f'calculer ${nom}({{{{k}}}})$', f'résoudre ${nom}({lettre})={{{{k}}}}$', f'calculer ${nom}(0)$', f'résoudre ${nom}({lettre})=0$']
    fin = f'On calcule ${nom}({{{{k}}}})$ : c\'est une image.' if juste == 0 else f'On résout ${nom}({lettre})={{{{k}}}}$ : c\'est un antécédent.'
    return qcm(f'{contexte}\n\n{cherche} Il faut :', options, juste, {1 - juste: DEPART if juste == 0 else RESULTAT, 2: ('Zéro', ZERO), 3: ('Zéro', ZERO)},
               variables, [etape, fin], H4, conditions)


TAXI = 'Le prix d\'une course en taxi de $d$ kilomètres est $P(d)={{a}}d+{{b}}$, en euros.'
CUVE = 'Une cuve se vide. Au bout de $t$ minutes, elle contient $V(t)={{v}}-{{r}}t$ litres d\'eau.'
CINE = 'Pour $n$ places de cinéma réservées en ligne, on paie $C(n)={{a}}n+{{b}}$ euros.'
F4 = 'La fonction $f$ est définie par $f(x)={{a}}x+{{b}}$.'
VT = [var('a', '2..4'), var('b', '3..8')]
VC = [var('r', '2..9'), var('m', '20..40'), var('v', 'eval:r*m')]
VP = [var('a', '7..12'), var('b', '1..4')]
modele('O4a-situation-image', 'Image ou antécédent dans une situation : cas 1', 'Choisir le calcul qui répond à la question.', '3-040',
       [situation(TAXI, 'P', 'd', 'On cherche le prix d\'une course de ${{k}}$ km.', 0, VT + [var('k', '9..20')], 'On connaît la distance, ${{k}}$ km : c\'est la valeur de $d$.'),
        situation(CUVE, 'V', 't', 'On cherche le volume d\'eau au bout de ${{k}}$ minutes.', 0, VC + [var('k', '3..15')], 'On connaît la durée, ${{k}}$ minutes : c\'est la valeur de $t$.'),
        situation(CINE, 'C', 'n', 'On cherche le prix à payer pour ${{k}}$ places.', 0, VP + [var('k', '3..9')], 'On connaît le nombre de places, ${{k}}$ : c\'est la valeur de $n$.'),
        situation(F4, 'f', 'x', 'On cherche le nombre dont ${{k}}$ est un antécédent par $f$.', 0, VT + [var('k', '2..9')], '${{k}}$ est l\'antécédent : c\'est la valeur de $x$, et on cherche son image.')],
       [{'a': 2, 'b': 5, 'k': 12}, {'r': 4, 'm': 25, 'k': 10}, {'a': 9, 'b': 2, 'k': 4}, {'a': 3, 'b': 4, 'k': 5}], delay=40)
modele('O4b-situation-antecedent', 'Image ou antécédent dans une situation : cas 2', 'Choisir le calcul qui répond à la question.', '3-040',
       [situation(TAXI, 'P', 'd', 'On cherche la longueur d\'une course qui coûte ${{k}}$ €.', 1, VT + [var('u', '5..15'), var('k', 'eval:a*u+b')], 'On connaît le prix, ${{k}}$ € : c\'est le résultat $P(d)$.'),
        situation(CUVE, 'V', 't', 'On cherche au bout de combien de temps il reste ${{k}}$ litres d\'eau.', 1, VC + [var('u', '3..15'), var('k', 'eval:v-r*u')], 'On connaît le volume, ${{k}}$ litres : c\'est le résultat $V(t)$.'),
        situation(CINE, 'C', 'n', 'On cherche le nombre de places réservées par un groupe qui a payé ${{k}}$ €.', 1, VP + [var('u', '3..9'), var('k', 'eval:a*u+b')], 'On connaît le prix, ${{k}}$ € : c\'est le résultat $C(n)$.'),
        situation(F4, 'f', 'x', 'On cherche le nombre dont l\'image par $f$ est ${{k}}$.', 1, VT + [var('u', '2..9'), var('k', 'eval:a*u+b')], '${{k}}$ est l\'image : c\'est le résultat $f(x)$, et on cherche $x$.')],
       [{'a': 2, 'b': 5, 'u': 10}, {'r': 4, 'm': 25, 'u': 10}, {'a': 9, 'b': 2, 'u': 4}, {'a': 3, 'b': 4, 'u': 5}], delay=40)
