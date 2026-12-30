"""Écrit les 13 modèles neufs du groupe « Courbe, signe et variations » (objectifs 1 à 5).

Usage : python3 docs/wip/questions/objectifs-2de-reference/g1.py scripts/questions/2de-objectifs-reference-courbe
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], GEN + ' > signe', N)

# --- Objectif 1 : reconnaître la courbe ---------------------------------------------------------------------------------
FONCTIONS = ['x^2', AX, IX, RX, 'x^3']
NOMS = ['Carré', 'Valeur absolue', 'Inverse', 'Racine carrée', 'Cube']
TEST = ['Le carré de 2 est 4 : la courbe passe-t-elle par le point d\'abscisse 2 et d\'ordonnée 4 ?',
        'La valeur absolue de 2 est 2 : la courbe passe-t-elle par le point d\'abscisse 2 et d\'ordonnée 2 ?',
        'L\'inverse de 2 est 0,5 : la courbe passe-t-elle par le point d\'abscisse 2 et d\'ordonnée 0,5 ?',
        'La racine carrée de 4 est 2 : la courbe passe-t-elle par le point d\'abscisse 4 et d\'ordonnée 2 ?',
        'Le cube de 2 est 8 : la courbe passe-t-elle par le point d\'abscisse 2 et d\'ordonnée 8 ?']
DESSINS = [('x^2', '-{{w}} ; {{w}}', '-1 ; 10', 'C\'est une parabole : elle est symétrique par rapport à l\'axe des ordonnées et passe par les points d\'abscisses $-2$ et $2$, d\'ordonnée $4$.'),
           ('abs(x)', '-{{w}} ; {{w}}', '-1 ; 5', 'Elle est formée de deux demi-droites, en V. $-2$ et $2$ ont la même image, $2$.'),
           ('1/x', '-{{w}} ; {{w}}', '-4 ; 4', 'C\'est une hyperbole : deux branches, et aucun point d\'abscisse $0$. L\'image de $2$ est $0{,}5$.'),
           ('sqrt(x)', '-1 ; {{eval:w+5}}', '-1 ; 4', 'Elle n\'a aucun point d\'abscisse négative : une racine carrée n\'existe que pour un nombre positif ou nul. L\'image de $4$ est $2$.'),
           ('x^3', '-{{w}} ; {{w}}', '-9 ; 9', 'Elle est symétrique par rapport à l\'origine et n\'a que des points d\'ordonnée négative à gauche de $0$. L\'image de $2$ est $8$.')]


def reconnaitre(i):
    formule, x, y, etape = DESSINS[i]
    return qcm('La courbe ci-dessous représente une fonction de référence $f$.\n\n' + courbe(x, y, f'f(x) = {formule}   bleu   nom=C_f', 'Courbe d\'une fonction de référence.')
               + '\n\nPour tout $x$ où $f$ est définie, $f(x)$ est égal à :', [f'${f}$' for f in FONCTIONS], i, {j: (NOMS[j], TEST[j]) for j in range(5) if j != i},
               [var('w', '4|5')], [etape, f'La courbe est celle de la fonction {NOMS[i].lower()} : $f(x)={FONCTIONS[i]}$.'],
               'Choisis une abscisse simple, comme $2$ ou $4$, lis son image, puis compare avec chaque formule.')


COURBE = GEN + ' > appartenance à une courbe'
T1 = 'Reconnaître la courbe d\'une fonction de référence : cas '
modele('O1a-reconnaitre-courbe', T1 + '1', 'Carré, valeur absolue ou inverse.', '2-327', [reconnaitre(i) for i in (0, 1, 2)], [{'w': 4}] * 3, noeud=COURBE, delay=30)
modele('O1b-reconnaitre-courbe', T1 + '2', 'Racine carrée ou cube.', '2-327', [reconnaitre(i) for i in (3, 4)], [{'w': 4}] * 2, noeud=COURBE, delay=30)

# --- Objectif 2 : calculer une image ------------------------------------------------------------------------------------
T2 = 'Calculer une image par une fonction de référence : cas '


def note(nom, formule):
    return f'On note $f$ la fonction {nom} : $f(x)={formule}$.\n\n'


modele('O2a-image-carre-cube', T2 + '1', 'Carré ou cube d\'un nombre négatif.', '2-334',
       [variation(note('carré', 'x^2') + '$f(-{{a}})=?$', [var('a', '3..12')],
                  [case('{{eval:a^2}}', [err('{{eval:-a^2}}', 'Carré négatif', 'Un carré n\'est jamais négatif : le nombre est multiplié par lui-même, signe compris.'), err('{{eval:-2*a}}', 'Double', 'Tu as multiplié par 2 : le carré d\'un nombre, c\'est ce nombre multiplié par lui-même.')])],
                  ['$f(-{{a}})=(-{{a}})^2=(-{{a}})\\times (-{{a}})={{eval:a^2}}$'], 'Écris le carré comme un produit de deux nombres, avec des parenthèses.'),
        variation(note('cube', 'x^3') + '$f(-{{a}})=?$', [var('a', '2..5|10')],
                  [case('{{eval:-a^3}}', [err('{{eval:a^3}}', 'Signe oublié', 'Compte les facteurs négatifs : il y en a trois.'), err('{{eval:-3*a}}', 'Triple', 'Tu as multiplié par 3 : le cube d\'un nombre est un produit de trois facteurs égaux à ce nombre.')])],
                  ['$f(-{{a}})=(-{{a}})^3=(-{{a}})\\times (-{{a}})\\times (-{{a}})$', 'Trois facteurs négatifs : le produit est négatif. $f(-{{a}})=-{{eval:a^3}}$'], 'Écris le cube comme un produit de trois facteurs. Quel est son signe ?')],
       [{'a': 5}, {'a': 4}], noeud=CARRE + ' > définition et courbe', delay=30)

OPP = 'Tu as donné l\'opposé : l\'inverse d\'un nombre est celui qui, multiplié par ce nombre, donne 1.'
SIG = 'Un nombre et son inverse ont le même signe.'


def inverse_fraction(s):
    o = '' if s else '-'
    return variation(note('inverse', IX) + ('$f\\left(%s\\dfrac{ {{p}} }{ {{q}} }\\right)=?$' % s), [var('p', '2..9'), var('q', '2..9')],
                     [deci(s + '\\frac{ {{q}} }{ {{p}} }', [err(o + '\\frac{ {{p}} }{ {{q}} }', 'Opposé', OPP), err(o + '\\frac{ {{q}} }{ {{p}} }', 'Signe changé', SIG)])],
                     ['L\'inverse d\'une fraction s\'obtient en échangeant son numérateur et son dénominateur ; le signe ne change pas.', '$f\\left(%s\\dfrac{ {{p}} }{ {{q}} }\\right)=%s\\dfrac{ {{q}} }{ {{p}} }$' % (s, s)],
                     'Par quoi multiplier cette fraction pour obtenir $1$ ?', ['gcd(p,q) == 1'])


def inverse_decimal(s):
    o = '' if s else '-'
    return variation(note('inverse', IX) + '$f(%s{{d;d}})=?$' % s, [var('d', '0.1|0.2|0.25|0.5|0.4|2.5')],
                     [deci(s + '{{eval:1/d;d}}', [err(o + '{{d;d}}', 'Opposé', OPP), err(o + '{{eval:1/d;d}}', 'Signe changé', SIG)])],
                     ['$f(%s{{d;d}})=\\dfrac{1}{ %s{{d;d}} }=%s{{eval:1/d;d}}$, car ${{d;d}}\\times {{eval:1/d;d}}=1$.' % (s, s, s)], 'Par quoi multiplier ce nombre pour obtenir $1$ ?')


modele('O2b-image-inverse', T2 + '2', 'Inverse d\'une fraction ou d\'un décimal, négatifs compris.', '2-335',
       [inverse_fraction(''), inverse_fraction('-'), inverse_decimal(''), inverse_decimal('-')], [{'p': 3, 'q': 4}, {'p': 5, 'q': 2}, {'d': 0.2}, {'d': 0.5}], noeud=INV + ' > définition et courbe', delay=45)
MOITIE = err('{{eval:n^2/200;d}}', 'Moitié', 'Tu as divisé par 2 : la racine carrée est le nombre positif dont le carré est le nombre de départ.')
modele('O2c-image-racine', T2 + '3', 'Racine carrée d\'un décimal ou d\'une fraction.', None,
       [variation(note('racine carrée', RX) + '$f({{eval:n^2/100;d}})=?$', [var('n', '3..12!10')],
                  [deci('{{eval:n/10;d}}', [err('{{eval:n/100;d}}', 'Virgule mal placée', 'Vérifie : multiplie ta réponse par elle-même. Retrouves-tu le nombre de départ ?'), MOITIE])],
                  ['On cherche le nombre positif dont le carré est ${{eval:n^2/100;d}}$ : ${{eval:n/10;d}}\\times {{eval:n/10;d}}={{eval:n^2/100;d}}$.', '$f({{eval:n^2/100;d}})=\\sqrt{ {{eval:n^2/100;d}} }={{eval:n/10;d}}$'], 'Quel nombre positif, multiplié par lui-même, donne ce nombre ? Pense à un carré parfait.'),
        variation(note('racine carrée', RX) + '$f\\left(\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} }\\right)=?$', [var('p', '3|5|7|9|11'), var('q', '2|4|8|10')],
                  [deci('\\frac{ {{p}} }{ {{q}} }', [err('\\frac{ {{p}} }{ {{eval:q^2}} }', 'Dénominateur oublié', 'Prends aussi la racine carrée du dénominateur.'), err('\\frac{ {{eval:p^2}} }{ {{q}} }', 'Numérateur oublié', 'Prends aussi la racine carrée du numérateur.')])],
                  ['On cherche le nombre positif dont le carré est cette fraction : ${{p}}^2={{eval:p^2}}$ et ${{q}}^2={{eval:q^2}}$.', '$f\\left(\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} }\\right)=\\dfrac{ {{p}} }{ {{q}} }$'], 'De quel nombre le numérateur est-il le carré ? Et le dénominateur ?', ['gcd(p,q) == 1'])],
       [{'n': 7}, {'p': 3, 'q': 4}], noeud=RAC + ' > définition et courbe', delay=45)

# --- Objectif 3 : signe d'une expression ---------------------------------------------------------------------------------
CHOIX3 = ['strictement positif', 'positif ou nul', 'strictement négatif', 'négatif ou nul', 'de signe variable : il dépend de $x$']
NOM3 = ['Strictement positif', 'Positif ou nul', 'Strictement négatif', 'Négatif ou nul', 'Signe variable']


def signe(debut, expression, juste, messages, variables, etapes, hint):
    return qcm(f'{debut}, le nombre ${expression}$ est :', CHOIX3, juste, {i: (NOM3[i], messages[i]) for i in range(5) if i != juste}, variables, etapes, hint)


def sans_zero(expression, nom, juste, etape):
    contraire = 'Essaie avec x = 0, puis avec x = 1 : quel est le signe du résultat ?'
    m = {0: contraire, 1: contraire, 2: contraire, 3: contraire, 4: f'{nom} ne change pas de signe : regarde ce qu\'on fait ensuite.'}
    m[juste + 1] = 'Ce nombre peut-il être égal à 0 ? Essaie avec x = 0.'
    return signe('Pour tout réel $x$', expression, juste, m, [var('a', '2..9'), var('c', '1..9')], etape, 'Pour tout $x$, quel est le signe de $x^2$ ? de $\\lvert x\\rvert$ ? Que se passe-t-il pour $x=0$ ?')


T3 = 'Donner le signe d\'une expression : cas '
UC, UA = 'Un carré', 'Une valeur absolue'
modele('O3a-signe-jamais-nul', T3 + '1', 'Expression qui ne s\'annule pas.', '2-329',
       [sans_zero('x^2+{{c}}', UC, 0, ['Un carré est positif ou nul : $x^2\\geqslant 0$.', 'On ajoute ${{c}}$ : $x^2+{{c}}\\geqslant {{c}}$, et ${{c}}>0$. Le nombre est strictement positif.']),
        sans_zero('{{a}}%s+{{c}}' % AX, UA, 0, ['Une valeur absolue est positive ou nulle : ${{a}}\\lvert x\\rvert\\geqslant 0$.', 'On ajoute ${{c}}$ : le nombre est au moins égal à ${{c}}$, donc strictement positif.']),
        sans_zero('-{{a}}%s-{{c}}' % AX, UA, 2, ['Une valeur absolue est positive ou nulle, donc $-{{a}}\\lvert x\\rvert\\leqslant 0$.', 'On retranche ${{c}}$ : le nombre est au plus égal à $-{{c}}$, donc strictement négatif.']),
        sans_zero('-{{a}}x^2-{{c}}', UC, 2, ['Un carré est positif ou nul, donc $-{{a}}x^2\\leqslant 0$.', 'On retranche ${{c}}$ : le nombre est au plus égal à $-{{c}}$, donc strictement négatif.'])],
       [{'a': 3, 'c': 5}] * 4, delay=30)


def avec_zero(expression, nom, juste, etape, variables):
    jamais = f'{nom} n\'est jamais ' + ('négatif' if nom == UC else 'négative')
    m = {i: jamais + (' : quel est l\'effet du signe placé devant ?' if juste == 3 else '.') for i in range(5)}
    m[juste - 1] = 'Ce nombre est-il nul pour une valeur de x ? Cherche-la.'
    m[4] = 'Essaie avec un nombre positif, puis avec un nombre négatif : le signe change-t-il ?'
    return signe('Pour tout réel $x$', expression, juste, m, variables, etape, 'Quel est le signe d\'un carré, d\'une valeur absolue ? Le nombre peut-il être nul ?')


A3, B3 = [var('a', '2..9')], [var('b', '1..9')]
modele('O3b-signe-un-zero', T3 + '2', 'Expression nulle pour une seule valeur.', '2-329',
       [avec_zero('-{{a}}x^2', UC, 3, ['Un carré est positif ou nul. On le multiplie par $-{{a}}$, négatif : le résultat est négatif ou nul.', 'Il est nul pour $x=0$ : on ne peut pas dire « strictement ».'], A3),
        avec_zero('(x-{{b}})^2', UC, 1, ['Le carré d\'un nombre est toujours positif ou nul, même si $x-{{b}}$ est négatif.', 'Il est nul pour $x={{b}}$ : on ne peut pas dire « strictement ».'], B3),
        avec_zero('-(x+{{b}})^2', UC, 3, ['$(x+{{b}})^2$ est positif ou nul, donc son opposé est négatif ou nul.', 'Il est nul pour $x=-{{b}}$ : on ne peut pas dire « strictement ».'], B3),
        avec_zero('{{a}}%s' % AX, UA, 1, ['Une valeur absolue est positive ou nulle ; la multiplier par ${{a}}$, positif, ne change pas son signe.', 'Le nombre est nul pour $x=0$ : on ne peut pas dire « strictement ».'], A3),
        avec_zero('-{{a}}%s' % AX, UA, 3, ['Une valeur absolue est positive ou nulle. On la multiplie par $-{{a}}$, négatif : le résultat est négatif ou nul.', 'Il est nul pour $x=0$ : on ne peut pas dire « strictement ».'], A3)],
       [{'a': 3}, {'b': 2}, {'b': 2}, {'a': 3}, {'a': 3}], delay=30)


def avec_inverse(debut, moins, juste, etapes):
    m = {i: 'Un nombre et son inverse ont le même signe. Regarde ensuite le signe placé devant la fraction.' for i in range(4)}
    m[1 if juste in (0, 4) else 3] = 'Un quotient dont le numérateur n\'est pas nul n\'est jamais égal à 0.'
    m[4] = 'Ici, le signe de x est connu : celui de son inverse aussi.'
    if juste == 4:
        m = {i: 'Essaie avec un nombre positif, puis avec un nombre négatif : le signe change-t-il ?' for i in range(4)}
    return signe(debut, f'{moins}\\dfrac{{ {{{{a}}}} }}{{x}}', juste, m, A3, etapes, 'Un nombre et son inverse ont-ils le même signe ? Et si on ajoute un signe « moins » ?')


modele('O3c-signe-inverse', T3 + '3', 'Expression avec un inverse.', '2-329',
       [avec_inverse('Pour tout réel $x<0$', '-', 0, ['$x$ est négatif, donc $\\dfrac{ {{a}} }{x}$ est strictement négatif.', 'Son opposé est strictement positif.']),
        avec_inverse('Pour tout réel $x<0$', '', 2, ['Le numérateur est positif et le dénominateur est négatif : le quotient est strictement négatif.']),
        avec_inverse('Pour tout réel $x>0$', '-', 2, ['$x$ est positif, donc $\\dfrac{ {{a}} }{x}$ est strictement positif.', 'Son opposé est strictement négatif.']),
        avec_inverse('Pour tout réel $x$ non nul', '', 4, ['$\\dfrac{ {{a}} }{x}$ a le même signe que $x$ : il est positif si $x>0$, négatif si $x<0$.', 'Son signe dépend donc de $x$.'])],
       [{'a': 3}] * 4, delay=30)

# --- Objectif 4 : sens de variation sur un intervalle --------------------------------------------------------------------
SENS = ['croissante', 'décroissante', 'ni croissante, ni décroissante']
NOM4 = ['Croissante', 'Décroissante', 'Ni l\'une ni l\'autre']
POS, NEG, MIX = ('{{a}}', '{{eval:a+d}}'), ('{{eval:-a-d}}', '-{{a}}'), ('-{{a}}', '{{d}}')
V4 = [var('a', '1..6'), var('d', '2..6')]
H4 = 'Imagine la courbe : sur cet intervalle, monte-t-elle, descend-elle, ou change-t-elle de sens ?'


def varie(nom, bornes, juste, messages, etape):
    return qcm(f'Sur l\'intervalle ${itv(*bornes)}$, la fonction {nom} est :', SENS, juste, {i: (NOM4[i], messages[i]) for i in range(3) if i != juste}, V4, [etape], H4)


def en_v(nom, forme):
    vu = [f'La courbe est {forme} : de quel côté de 0 se trouve cet intervalle ?'] * 2 + ['Cet intervalle ne contient pas de nombres des deux signes : la courbe n\'y change pas de sens.']
    change = ['L\'intervalle contient 0 : que fait la courbe avant 0, puis après 0 ?'] * 3
    base = f'La fonction {nom} est décroissante sur $\\left]-\\infty\\,;0\\right]$ et croissante sur $\\left[0\\,;+\\infty\\right[$. '
    return [varie(nom, POS, 0, vu, base + 'L\'intervalle ne contient que des nombres positifs : elle y est croissante.'),
            varie(nom, NEG, 1, vu, base + 'L\'intervalle ne contient que des nombres négatifs : elle y est décroissante.'),
            varie(nom, MIX, 2, change, base + 'L\'intervalle contient $0$ : elle décroît, puis elle croît. Elle n\'y est ni croissante, ni décroissante.')]


T4 = 'Sens de variation d\'une fonction de référence sur un intervalle : cas '
modele('O4a-sens-carre-valeur-absolue', T4 + '1', 'Carré ou valeur absolue, intervalle contenant 0 compris.', '2-355',
       en_v('carré', 'une parabole') + en_v('valeur absolue', 'en V'), [{'a': 2, 'd': 3}] * 6, noeud=CARRE + ' > variations', delay=30)
MINV = ['Compare les inverses de 2 et de 4 : lequel est le plus grand ?', '', 'La fonction inverse garde le même sens tant que l\'intervalle ne contient que des nombres de même signe.']
MRAC = ['', 'Compare les racines carrées de 4 et de 9 : laquelle est la plus grande ?', 'La courbe de la fonction racine carrée monte toujours.']
MCUB = ['', 'Compare les cubes de −2 et de −1 : lequel est le plus grand ?', 'Contrairement au carré, le cube d\'un nombre négatif est négatif : la courbe ne change pas de sens en 0.']
E_CUB = 'La fonction cube est croissante sur $\\mathbb{R}$, donc sur cet intervalle.'
modele('O4b-sens-inverse-racine-cube', T4 + '2', 'Inverse, racine carrée ou cube.', '2-345',
       [varie('inverse', POS, 1, MINV, 'La fonction inverse est décroissante sur $\\left]0\\,;+\\infty\\right[$, qui contient cet intervalle.'),
        varie('inverse', NEG, 1, MINV, 'La fonction inverse est décroissante sur $\\left]-\\infty\\,;0\\right[$, qui contient cet intervalle.'),
        varie('racine carrée', POS, 0, MRAC, 'La fonction racine carrée est croissante sur $\\left[0\\,;+\\infty\\right[$, qui contient cet intervalle.'),
        varie('cube', NEG, 0, MCUB, E_CUB), varie('cube', MIX, 0, MCUB, E_CUB)], [{'a': 2, 'd': 3}] * 5, noeud=GEN + ' > variations', delay=30)

# --- Objectif 5 : minimum et maximum sur un intervalle -------------------------------------------------------------------
H5 = 'Dessine l\'allure de la courbe sur cet intervalle : où est son point le plus bas ? le plus haut ?'


def extremums(nom, bornes, mini, maxi, emin, emax, variables, etapes, conditions=None):
    return variation(f'Sur l\'intervalle ${itv(*bornes)}$, le minimum de la fonction {nom} est $?$ et son maximum est $?$.', variables, [deci(mini, emin), deci(maxi, emax)], etapes, H5, conditions)


ZERO = 'L\'intervalle contient 0, où la courbe est au plus bas : le minimum n\'est pas à une extrémité.'
LOIN = 'Compare les images des deux extrémités : le maximum est la plus grande des deux.'


def avec_0(nom, f, plus_loin):
    v = [var('b', '1..5'), var('d', '1..4'), var('p', 'eval:b+d')]
    grand, petit = f('p'), f('b')
    bornes = ('-{{p}}', '{{b}}') if plus_loin == 'gauche' else ('-{{b}}', '{{p}}')
    return extremums(nom, bornes, '0', grand, [err(petit, 'Minimum pris à une extrémité', ZERO), err('-' + grand, 'Image négative', f'{"Un carré" if nom == "carré" else "Une valeur absolue"} n\'est jamais strictement {"négatif" if nom == "carré" else "négative"}.')], [err(petit, 'Mauvaise extrémité', LOIN)],
                     v, [f'L\'intervalle contient $0$ : la fonction {nom} décroît jusqu\'en $0$, puis croît. Son minimum est $0$, atteint en $0$.', f'Aux extrémités, les images de ${bornes[0]}$ et de ${bornes[1]}$ sont ' + ('${}$ et ${}$'.format(*((grand, petit) if plus_loin == 'gauche' else (petit, grand)))) + f'. Le maximum est ${grand}$.'])


def carre(x):
    return '{{eval:%s^2}}' % x


def absolue(x):
    return '{{%s}}' % x


T5 = 'Minimum et maximum d\'une fonction de référence sur un intervalle : cas '
EXT = GEN + ' > extremums'
modele('O5a-extremums-avec-0', T5 + '1', 'Carré ou valeur absolue, intervalle contenant 0.', '2-346',
       [avec_0(n, f, c) for n, f in (('carré', carre), ('valeur absolue', absolue)) for c in ('gauche', 'droite')], [{'b': 2, 'd': 1}] * 4, noeud=EXT, delay=60)


def sans_0(nom, f, negatif):
    v = [var('a', '1..5'), var('d', '1..4'), var('b', 'eval:a+d')]
    bas, haut = f('a'), f('b')
    bornes = ('-{{b}}', '-{{a}}') if negatif else ('{{a}}', '{{b}}')
    sens = 'décroissante' if negatif else 'croissante'
    m = f'Sur cet intervalle, la fonction {nom} est {sens} : à quelle extrémité son image est-elle la plus '
    return extremums(nom, bornes, bas, haut, [err(haut, 'Minimum et maximum échangés', m + 'petite ?'), err('0', '0 au lieu de l\'extrémité', 'L\'intervalle ne contient pas 0 : le minimum est à une extrémité.')], [err(bas, 'Minimum et maximum échangés', m + 'grande ?')], v,
                     [f'L\'intervalle ne contient que des nombres {"négatifs" if negatif else "positifs"} : la fonction {nom} y est {sens}.', f'Son minimum est l\'image de ${bornes[1] if negatif else bornes[0]}$, c\'est-à-dire ${bas}$. Son maximum est l\'image de ${bornes[0] if negatif else bornes[1]}$, c\'est-à-dire ${haut}$.'])


modele('O5b-extremums-sans-0', T5 + '2', 'Carré ou valeur absolue, intervalle sans 0.', '2-346',
       [sans_0(n, f, c) for n, f in (('carré', carre), ('valeur absolue', absolue)) for c in (False, True)], [{'a': 2, 'd': 3}] * 4, noeud=EXT, delay=60)
DECR = 'La fonction inverse est décroissante sur cet intervalle : le plus grand nombre a la plus petite image.'
CROIT = 'Cette fonction est croissante sur cet intervalle : le plus petit nombre a la plus petite image.'
VI = [var('a', '2..5'), var('d', '1..4'), var('b', 'eval:a+d')]
modele('O5c-extremums-monotone', T5 + '3', 'Inverse, racine carrée ou cube.', '2-346',
       [extremums('inverse', ('{{a}}', '{{b}}'), '\\frac{1}{ {{b}} }', '\\frac{1}{ {{a}} }', [err('\\frac{1}{ {{a}} }', 'Sens de variation', DECR)], [err('\\frac{1}{ {{b}} }', 'Sens de variation', DECR)], VI,
                  ['La fonction inverse est décroissante sur $\\left]0\\,;+\\infty\\right[$ : son minimum est atteint à droite, son maximum à gauche.', 'Le minimum est $\\dfrac{1}{ {{b}} }$ et le maximum est $\\dfrac{1}{ {{a}} }$.']),
        extremums('inverse', ('-{{b}}', '-{{a}}'), '-\\frac{1}{ {{a}} }', '-\\frac{1}{ {{b}} }', [err('-\\frac{1}{ {{b}} }', 'Sens de variation', DECR)], [err('-\\frac{1}{ {{a}} }', 'Sens de variation', DECR)], VI,
                  ['La fonction inverse est décroissante sur $\\left]-\\infty\\,;0\\right[$ : son minimum est atteint à droite, son maximum à gauche.', 'Le minimum est $-\\dfrac{1}{ {{a}} }$ et le maximum est $-\\dfrac{1}{ {{b}} }$.']),
        extremums('racine carrée', ('{{eval:a^2}}', '{{eval:b^2}}'), '{{a}}', '{{b}}', [err('0', 'Minimum en 0', 'Le minimum est cherché sur cet intervalle : 0 n\'en fait pas partie.'), err('{{b}}', 'Minimum et maximum échangés', CROIT)], [err('{{a}}', 'Minimum et maximum échangés', CROIT)], VI,
                  ['La fonction racine carrée est croissante : son minimum est atteint à gauche, son maximum à droite.', 'Le minimum est $\\sqrt{ {{eval:a^2}} }={{a}}$ et le maximum est $\\sqrt{ {{eval:b^2}} }={{b}}$.']),
        extremums('cube', ('-{{a}}', '{{c}}'), '{{eval:-a^3}}', '{{eval:c^3}}', [err('0', 'Minimum en 0', 'Le cube d\'un nombre négatif est négatif : la courbe descend plus bas que 0.'), err('{{eval:a^3}}', 'Signe du cube', 'Le cube d\'un nombre négatif est négatif.')], [err('{{eval:a^3}}', 'Signe du cube', 'Le cube d\'un nombre négatif est négatif : le maximum est atteint à droite.')], [var('a', '2..5'), var('c', '1..4')],
                  ['La fonction cube est croissante : son minimum est atteint à gauche, son maximum à droite.', 'Le minimum est $(-{{a}})^3=-{{eval:a^3}}$ et le maximum est ${{c}}^3={{eval:c^3}}$.'], ['a != c'])],
       [{'a': 2, 'd': 3}, {'a': 2, 'd': 3}, {'a': 2, 'd': 3}, {'a': 3, 'c': 2}], noeud=EXT, delay=60)
