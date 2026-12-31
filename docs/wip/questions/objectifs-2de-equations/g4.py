"""Écrit les 14 modèles neufs du groupe « Inégalités et inéquations » (objectifs 15 à 20).

Usage : python3 docs/wip/questions/objectifs-2de-equations/g4.py scripts/questions/2de-objectifs-equations-inegalites
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], INEQ, N)

# --- 15. Sens d'une inégalité après une multiplication ------------------------------------------------------------------
H15 = 'Par quel nombre a-t-on multiplié ou divisé les deux membres ? Est-il positif ou négatif ?'
NEGATIF = 'On a multiplié ou divisé par un nombre négatif : le sens de l\'inégalité devait changer.'
POSITIF = 'On a multiplié ou divisé par un nombre positif : le sens de l\'inégalité ne devait pas changer.'
Q15 = 'On sait que $%s$. Coche les inégalités qu\'on peut en déduire.'
FIN15 = ['Multiplier ou diviser par un nombre positif ne change pas le sens ; par un nombre négatif, le sens change.']


def deduire(s):
    a, b = SIGNES[s], SIGNES[retourne(s)]
    return cocher(Q15 % f'x{a}{{{{a}}}}', [f'${{{{k}}}}x{a}{{{{eval:k*a}}}}$', f'$-{{{{m}}}}x{b}{{{{eval:-m*a}}}}$'],
                  [(f'$-{{{{h}}}}x{a}{{{{eval:-h*a}}}}$', 'Négatif, sens gardé', NEGATIF), (f'$-x{a}{{{{eval:-a}}}}$', 'Opposé, sens gardé', NEGATIF), (f'${{{{n}}}}x{b}{{{{eval:n*a}}}}$', 'Positif, sens changé', POSITIF)],
                  [var('a', '2..9;±'), var('k', '2..4'), var('n', '5..7'), var('m', '2..4'), var('h', '5..8')],
                  FIN15 + [f'Donc ${{{{k}}}}x{a}{{{{eval:k*a}}}}$ et $-{{{{m}}}}x{b}{{{{eval:-m*a}}}}$.'], H15)


modele('O15a-deduire-nombre', 'Trouver le sens d\'une inégalité après une multiplication : cas 1', 'On connaît une inégalité entre x et un nombre.', '2-424',
       [deduire(s) for s in range(4)], [{'a': 3, 'k': 2, 'n': 5, 'm': 2, 'h': 5}] * 4, noeud=REGLES, delay=75)


def deduire_lettres(s, plus):
    a, b = SIGNES[s], SIGNES[retourne(s)]
    c = '{{p;+}}' if plus else ''
    return cocher(Q15 % f'a{a}b', [f'$-{{{{m}}}}a{c}{b}-{{{{m}}}}b{c}$', f'$\\dfrac{{a}}{{ {{{{k}}}} }}{a}\\dfrac{{b}}{{ {{{{k}}}} }}$'],
                  [(f'$-{{{{h}}}}a{c}{a}-{{{{h}}}}b{c}$', 'Négatif, sens gardé', NEGATIF), (f'$-a{a}-b$', 'Opposé, sens gardé', NEGATIF), (f'${{{{n}}}}a{b}{{{{n}}}}b$', 'Positif, sens changé', POSITIF)],
                  [var('k', '2..9'), var('n', '2..9'), var('m', '2..4'), var('h', '5..8')] + ([var('p', '1..9;±')] if plus else []),
                  FIN15 + (['Ajouter ou retirer un même nombre ne change pas le sens.'] if plus else []) + [f'Donc $-{{{{m}}}}a{c}{b}-{{{{m}}}}b{c}$, et $\\dfrac{{a}}{{ {{{{k}}}} }}{a}\\dfrac{{b}}{{ {{{{k}}}} }}$.'], H15)


modele('O15b-deduire-lettres', 'Trouver le sens d\'une inégalité après une multiplication : cas 2', 'On connaît une inégalité entre deux lettres.', '2-424',
       [deduire_lettres(s, False) for s in (0, 3)] + [deduire_lettres(s, True) for s in (1, 2)], [{'k': 5, 'n': 2, 'm': 3, 'h': 5}] * 2 + [{'k': 5, 'n': 2, 'm': 3, 'h': 5, 'p': 1}] * 2, noeud=REGLES, delay=75)

# --- 16 et 17. Encadrer -------------------------------------------------------------------------------------------------
LE = '\\leqslant '
ECHANGE = 'La borne de gauche doit être la plus petite des deux.'


def encadrer(donnees, expression, bas, haut, erreurs_bas, erreurs_haut, variables, etapes, hint, conditions=None):
    return variation((f'On sait que :{donnees}On' if donnees[0] == '\n' else f'On sait que {donnees}. On') + f' en déduit l\'encadrement :\n\n$$?{LE}{expression}{LE}?$$', variables,
                     [case(bas, [err(*e) for e in erreurs_bas]), case(haut, [err(*e) for e in erreurs_haut])], etapes + [f'Donc ${bas}{LE}{expression}{LE}{haut}$.'], hint, conditions)


X = '${{p}}' + LE + 'x' + LE + '{{q}}$'
VX = [var('p', '-6..5'), var('t', '2..6'), var('q', 'eval:p+t'), var('b', '1..9;±')]
H16 = 'Multiplie d\'abord, puis ajoute ou retire. Le nombre qui multiplie est-il négatif ?'
RIEN = 'Il reste à ajouter ou à retirer le nombre seul, dans les deux bornes.'
modele('O16a-encadrer-affine', 'Encadrer une expression ax + b : cas 1', 'Le coefficient est positif.', '2-424',
       [encadrer(X, '{{m}}x{{b;+}}', '{{eval:m*p+b}}', '{{eval:m*q+b}}', [('{{eval:m*p}}', 'Nombre seul oublié', RIEN), ('{{eval:m*q+b}}', 'Bornes échangées', ECHANGE), ('{{eval:m*(p+b)}}', 'Ordre des opérations', 'Dans l\'expression, on multiplie d\'abord $x$, puis on ajoute ou on retire.')],
                 [('{{eval:m*q}}', 'Nombre seul oublié', RIEN), ('{{eval:m*p+b}}', 'Bornes échangées', ECHANGE)], VX + [var('m', '2..5')],
                 ['On multiplie par ${{m}}$, positif : ${{eval:m*p}}%s{{m}}x%s{{eval:m*q}}$.' % (LE, LE)], H16, ['b+m*t != 0', 'b != m*t', 'b+m*t-m*b != 0'])],
       [{'p': -2, 't': 5, 'b': 3, 'm': 2}], noeud=REGLES, delay=75)
modele('O16b-encadrer-affine', 'Encadrer une expression ax + b : cas 2', 'Le coefficient est négatif : les bornes s\'échangent.', '2-424',
       [encadrer(X, '-{{m}}x{{b;+}}', '{{eval:-m*q+b}}', '{{eval:-m*p+b}}', [('{{eval:-m*p+b}}', 'Bornes non échangées', 'On multiplie par un nombre négatif : le sens change, les bornes s\'échangent.'), ('{{eval:-m*q}}', 'Nombre seul oublié', RIEN)],
                 [('{{eval:-m*q+b}}', 'Bornes non échangées', 'On multiplie par un nombre négatif : le sens change, les bornes s\'échangent.'), ('{{eval:-m*p}}', 'Nombre seul oublié', RIEN)], VX + [var('m', '2..5')],
                 ['On multiplie par $-{{m}}$, négatif, donc le sens change : ${{eval:-m*q}}%s-{{m}}x%s{{eval:-m*p}}$.' % (LE, LE)], H16, ['b+m*t != 0', 'b != m*t']),
        encadrer(X, '{{b}}-x', '{{eval:b-q}}', '{{eval:b-p}}', [('{{eval:b-p}}', 'Bornes non échangées', 'On passe de $x$ à son opposé : le sens change, les bornes s\'échangent.'), ('{{eval:b+p}}', 'Signe de x', 'On retire $x$ : encadre d\'abord l\'opposé de $x$.')],
                 [('{{eval:b-q}}', 'Bornes non échangées', 'On passe de $x$ à son opposé : le sens change, les bornes s\'échangent.'), ('{{eval:b+q}}', 'Signe de x', 'On retire $x$ : encadre d\'abord l\'opposé de $x$.')], VX[:3] + [var('b', '2..9')],
                 ['On prend les opposés, le sens change : ${{eval:-q}}%s-x%s{{eval:-p}}$.' % (LE, LE), 'On ajoute ${{b}}$.'], H16, ['p != 0', 'q != 0', 'p+q != 0'])],
       [{'p': -2, 't': 5, 'b': 3, 'm': 2}, {'p': -2, 't': 5, 'b': 4}], noeud=REGLES, delay=75)
AB = '\n\n$${{p}}%sa%s{{q}}$$\n\n$${{r}}%sb%s{{s}}$$\n\n' % ((LE,) * 4)
VAB = [var('p', '-6..6'), var('t', '1..5'), var('q', 'eval:p+t'), var('r', '-6..6'), var('u', '1..5'), var('s', 'eval:r+u')]
VD = [var('m', '11..60'), var('t', '2..9'), var('n', '11..60'), var('u', '2..9'), var('p', 'eval:m/10;d'), var('q', 'eval:(m+t)/10;d'), var('r', 'eval:n/10;d'), var('s', 'eval:(n+u)/10;d')]
ABD = '\n\n$${{p;d}}%sa%s{{q;d}}$$\n\n$${{r;d}}%sb%s{{s;d}}$$\n\n' % ((LE,) * 4)
CROISE = 'Pour une somme, on ajoute les deux petites bornes, puis les deux grandes.'
DIFF = 'On ne soustrait pas deux encadrements : encadre l\'opposé de $b$, puis ajoute.'
H17 = 'On sait ajouter deux inégalités de même sens. Une différence, c\'est ajouter l\'opposé.'


def somme(donnees, variables, conditions):
    return encadrer(donnees, 'a+b', ev('p+r', 'd'), ev('q+s', 'd'), [(ev('p+s', 'd'), 'Bornes croisées', CROISE), (ev('q+s', 'd'), 'Bornes échangées', ECHANGE)],
                    [(ev('q+r', 'd'), 'Bornes croisées', CROISE), (ev('p+r', 'd'), 'Bornes échangées', ECHANGE)], variables, ['On ajoute les deux encadrements, qui sont de même sens.'], H17, conditions)


def difference(donnees, variables, conditions):
    return encadrer(donnees, 'a-b', ev('p-s', 'd'), ev('q-r', 'd'), [(ev('p-r', 'd'), 'Encadrements soustraits', DIFF), (ev('p+r', 'd'), 'Somme', 'On cherche un encadrement de la différence, pas de la somme.')],
                    [(ev('q-s', 'd'), 'Encadrements soustraits', DIFF), (ev('q+s', 'd'), 'Somme', 'On cherche un encadrement de la différence, pas de la somme.')], variables,
                    ['On encadre $-b$ : $%s%s-b%s%s$.' % (ev('-s', 'd'), LE, LE, ev('-r', 'd')), 'On ajoute l\'encadrement de $a$.'], H17, conditions)


modele('O17a-encadrer-somme', 'Encadrer une somme ou une différence : cas 1', 'a + b.', '2-263',
       [somme(AB, VAB, None), somme(ABD, VD, None)], [{'p': 2, 't': 3, 'r': -1, 'u': 4}, {'m': 12, 't': 3, 'n': 25, 'u': 4}], noeud=REGLES, delay=75)
modele('O17b-encadrer-difference', 'Encadrer une somme ou une différence : cas 2', 'a − b.', '2-263',
       [difference(AB, VAB, ['r+s != 0', 'r != 0', 's != 0']), difference(ABD, VD, None)], [{'p': 2, 't': 3, 'r': -1, 'u': 4}, {'m': 32, 't': 3, 'n': 25, 'u': 4}], noeud=REGLES, delay=90)

# --- 18. x + 5 < 2 ou −3x ⩾ 6 -------------------------------------------------------------------------------------------
H18 = 'Par quel nombre divises-tu ou multiplies-tu pour isoler $x$ ? Est-il positif ou négatif ?'
QINV = 'Tu as inversé la division : c\'est le membre de droite qu\'on divise.'


def tous(faire):
    return [faire(s) for s in range(4)]


modele('O18a-coefficient-negatif', 'Résoudre une inéquation ax < b : cas 1', 'Le coefficient est négatif.', '2-431',
       tous(lambda s: inequation('{{a}}x', s, '{{b}}', '{{eval:b/a}}', True, 'divise par ${{a}}$', [var('a', '-9..-2'), var('b', '2..20;±')], [], H18, [('{{eval:-b/a}}', 'Signe de la borne', 'Vérifie le signe de ta borne : divise par le nombre qui multiplie $x$, signe compris.')]))
       + [inequation('-x', s, '{{b}}', '{{eval:-b}}', True, 'multiplie par $-1$', [var('b', '2..15;±')], [], H18, [('{{b}}', 'Signe de la borne', 'Tu as donné la valeur de $-x$ : on cherche celle de $x$.')]) for s in (0, 3)],
       [{'a': -3, 'b': 6}] * 4 + [{'b': 7}] * 2, consigne=RESOUS, delay=60)
modele('O18b-coefficient-positif', 'Résoudre une inéquation ax < b : cas 2', 'Le coefficient est positif et le second membre négatif.', '2-431',
       tous(lambda s: inequation('{{a}}x', s, '{{b}}', '{{eval:b/a}}', False, 'divise par ${{a}}$', [var('a', '2..9'), var('b', '-20..-2')], [], H18, [('{{eval:a/b}}', 'Quotient inversé', QINV)], ['a != -b']))
       + tous(lambda s: inequation('\\dfrac{x}{ {{p}} }', s, '{{b}}', '{{eval:p*b}}', False, 'multiplie par ${{p}}$', [var('p', '2..9'), var('b', '-9..-2')], [], H18, [('{{eval:b/p}}', 'Division', '$x$ est divisé par ${{p}}$ : l\'opération inverse est la multiplication.')])),
       [{'a': 3, 'b': -7}] * 4 + [{'p': 4, 'b': -2}] * 4, consigne=RESOUS, delay=60)

# --- 19. 2x − 1 ⩽ 5x + 8 ------------------------------------------------------------------------------------------------
H19 = 'Regroupe les termes en $x$ d\'un côté et les nombres de l\'autre. Garde le sens pour la dernière étape.'
DEPLACE = 'Un nombre qui change de membre change de signe : vérifie celui que tu as déplacé.'
modele('O19a-ax-b-c', 'Résoudre une inéquation ax + b < cx + d : cas 1', 'Des x dans un seul membre.', '2-266',
       [inequation('{{a}}x{{b;+}}', s, '{{d}}', '{{eval:(d-b)/a}}', neg, 'divise par ${{a}}$', [var('a', '-9..-2' if neg else '2..9'), var('b', '1..9;±'), var('d', '-9..12')], [f'On regroupe : ${{{{a}}}}x{SIGNES[s]}{{{{eval:d-b}}}}$.'], H19,
                   [('{{eval:(d+b)/a}}', 'Nombre déplacé', DEPLACE)], ['d != b'], True) for neg in (True, False) for s in range(4)],
       [{'a': -3, 'b': 5, 'd': 11}] * 4 + [{'a': 3, 'b': 5, 'd': 11}] * 4, noeud=INEQ_B, consigne=RESOUS, delay=75)


def deux_membres(s, neg):
    return inequation('{{a}}x{{b;+}}', s, '{{c}}x{{d;+}}', '{{eval:(d-b)/(a-c)}}', neg, 'divise par ${{eval:a-c}}$', [var('c', '2..9;±'), var('t', '2..7'), var('a', 'eval:c%st' % ('-' if neg else '+')), var('b', '1..9;±'), var('d', '1..9;±')],
                      [f'On regroupe : ${{{{eval:a-c}}}}x{SIGNES[s]}{{{{eval:d-b}}}}$.'], H19, [('{{eval:(d+b)/(a-c)}}', 'Nombre déplacé', DEPLACE)], ['a != 0', 'd != b'], True)


modele('O19b-ax-b-cx-d', 'Résoudre une inéquation ax + b < cx + d : cas 2', 'Des x dans les deux membres.', '2-280',
       [deux_membres(s, neg) for neg in (True, False) for s in range(4)], [{'c': 5, 't': 3, 'b': -1, 'd': 8}] * 8, consigne=RESOUS, delay=90)


def eliminee(s, vraie):
    """b s d vraie ou fausse, quel que soit x."""
    plus = (s in (0, 1)) == vraie
    signe = SIGNES[s]
    faux = 'Les $x$ s\'éliminent : regarde si l\'inégalité entre nombres qui reste est vraie ou fausse.'
    juste, autre = (REELS, VIDE) if vraie else (VIDE, REELS)
    return variation('$$%s$$\n\n$S=?$' % f'{{{{a}}}}x{{{{b;+}}}}{signe}{{{{a}}}}x{{{{d;+}}}}' + SI_VIDE, [var('a', '2..9;±'), var('b', '1..9;±'), var('t', '1..9'), var('d', 'eval:b%st' % ('+' if plus else '-'))],
                     [ens(juste, [err(autre, 'Tous les réels ou aucun', faux), err('\\{ 0 \\}', 'Zéro', faux)])],
                     [f'On retire ${{{{a}}}}x$ des deux membres : ${{{{b}}}}{signe}{{{{d}}}}$.', 'Cette inégalité est ' + ('vraie, quel que soit $x$ : tous les réels sont solutions.' if vraie else 'fausse, quel que soit $x$ : il n\'y a pas de solution.'), f'$S={juste}$.'], H19, ['d != 0'])


modele('O19c-x-eliminent', 'Résoudre une inéquation ax + b < cx + d : cas 3', 'Les x s\'éliminent : aucune solution ou tous les réels.', '2-280',
       [eliminee(s, v) for s in range(4) for v in (True, False)], [{'a': 3, 'b': 4, 't': 2}] * 8, consigne=RESOUS, delay=75)

# --- 20. Parenthèses ou fractions ---------------------------------------------------------------------------------------
H20 = 'Écris d\'abord une inéquation sans parenthèses ni fraction, puis regroupe les $x$.'
DISTR = 'Le nombre devant la parenthèse multiplie chacun des deux termes de la parenthèse.'
MOINS = 'Un signe moins devant une parenthèse change le signe de chacun de ses termes.'


def parentheses(s, neg):
    return inequation('{{k}}(x{{b;+}})', s, '{{c}}x{{d;+}}', '{{eval:(d-k*b)/(k-c)}}', neg, 'divise par ${{eval:k-c}}$', [var('k', '2..5'), var('t', '2..5'), var('c', 'eval:k%st' % ('+' if neg else '-')), var('b', '1..6;±'), var('d', '1..9;±')],
                      [f'On développe : ${{{{k}}}}x{{{{eval:k*b;+}}}}{SIGNES[s]}{{{{c}}}}x{{{{d;+}}}}$.', f'On regroupe : ${{{{eval:k-c}}}}x{SIGNES[s]}{{{{eval:d-k*b}}}}$.'], H20,
                      [('{{eval:(d-b)/(k-c)}}', 'Distribution incomplète', DISTR), ('{{eval:(d+k*b)/(k-c)}}', 'Nombre déplacé', DEPLACE)], ['c != 0', 'd != k*b', 'd+k*b-d+b != 0'])


modele('O20a-parentheses', 'Résoudre une inéquation avec parenthèses ou fractions : cas 1', 'Un nombre en facteur devant une parenthèse.', '2-280',
       [parentheses(s, neg) for neg in (True, False) for s in range(4)], [{'k': 3, 't': 2, 'b': -2, 'd': 1}] * 4 + [{'k': 5, 't': 3, 'b': -2, 'd': 1}] * 4, consigne=RESOUS, delay=100)


def moins(s, neg):
    return inequation('{{k}}-({{a}}x{{b;+}})', s, '{{c}}x{{d;+}}', '{{eval:(k-b-d)/(a+c)}}', neg, 'divise par ${{eval:-a-c}}$', [var('k', '2..9'), var('t', '2..7'), var('c', '2..6;±'), var('a', 'eval:%st-c' % ('' if neg else '-')), var('b', '1..9;±'), var('d', '1..9;±')],
                      [f'On enlève la parenthèse : ${{{{k}}}}{{{{eval:-a;+}}}}x{{{{eval:-b;+}}}}{SIGNES[s]}{{{{c}}}}x{{{{d;+}}}}$.', f'On regroupe : ${{{{eval:-a-c}}}}x{SIGNES[s]}{{{{eval:d-k+b}}}}$.'], H20,
                      [('{{eval:(k+b-d)/(a+c)}}', 'Second terme de la parenthèse', MOINS)], ['a != 0', 'k-b-d != 0'])


modele('O20b-moins-parenthese', 'Résoudre une inéquation avec parenthèses ou fractions : cas 2', 'Un signe moins devant une parenthèse.', '2-280',
       [moins(s, neg) for neg in (True, False) for s in range(4)], [{'k': 7, 't': 5, 'c': 3, 'b': -3, 'd': 5}] * 8, consigne=RESOUS, delay=100)
PAS_MULT = 'Pour supprimer le dénominateur, on multiplie tout le membre de droite par ce dénominateur.'


def quotient(s, neg):
    haut = '{{b}}-{{a}}x' if neg else '{{a}}x{{b;+}}'
    a = '-a' if neg else 'a'
    return inequation('\\dfrac{ %s }{ {{c}} }' % haut, s, '{{d}}', '{{eval:(c*d-b)/(%s)}}' % a, neg, 'divise par ${{eval:%s}}$' % a, [var('a', '2..6'), var('b', '1..9' if neg else '1..9;±'), var('c', '2..6'), var('d', '1..6;±')],
                      [f'On multiplie les deux membres par ${{{{c}}}}$, positif : ${haut}{SIGNES[s]}{{{{eval:c*d}}}}$.', f'On regroupe : ${{{{eval:{a}}}}}x{SIGNES[s]}{{{{eval:c*d-b}}}}$.'], H20,
                      [('{{eval:(c*d+b)/(%s)}}' % a, 'Nombre déplacé', DEPLACE), ('{{eval:(d-b)/(%s)}}' % a, 'Multiplication oubliée', PAS_MULT)], ['c*d != b', 'c*d+b-d+b != 0'])


modele('O20c-un-quotient', 'Résoudre une inéquation avec parenthèses ou fractions : cas 3', 'Un quotient dans le membre de gauche.', '2-280',
       [quotient(s, neg) for neg in (True, False) for s in range(4)], [{'a': 2, 'b': 3, 'c': 4, 'd': 1}] * 8, consigne=RESOUS, delay=100)
