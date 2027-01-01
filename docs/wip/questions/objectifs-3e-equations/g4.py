"""Groupe « Inéquations » (objectifs 11 à 14) : 7 modèles neufs.

Usage : python3 docs/wip/questions/objectifs-3e-equations/g4.py scripts/questions/3e-objectifs-equations-inequations
"""
import sys

from commun import (CONTRAIRE, CONTRAIRE_BORD, INEQ, MEME, MEME_BORD, STRICTE, case, err, ev, groupe, selon, spec, var, variation)

modele = groupe(sys.argv[1], INEQ)
P = '3-014'
TELS = 'Les solutions sont les nombres $x$ tels que $?$'
BORNE = selon('s', 'L\'inégalité est stricte : la borne n\'est pas une solution.', 'L\'inégalité est large : la borne est une solution.', 'L\'inégalité est stricte : la borne n\'est pas une solution.', 'L\'inégalité est large : la borne est une solution.')

# --- Objectif 11 : résoudre --------------------------------------------------------------------------------------
T11 = 'Résoudre une inéquation du type ax ⩾ b : cas %d (3e)'
H11 = 'Divise les deux membres par le nombre qui multiplie $x$. Ce nombre est-il positif ou négatif ?'


def inequation(positif, entiere):
    a, sens, bord, faux = ('{{a}}', MEME, MEME_BORD, CONTRAIRE) if positif else ('-{{a}}', CONTRAIRE, CONTRAIRE_BORD, MEME)
    d = 'a' if positif else '-a'
    k = '(b)/(%s)' % d
    message = 'On divise par un nombre positif : le sens de l\'inégalité ne change pas.' if positif else 'On divise par un nombre négatif : le sens de l\'inégalité change.'
    # Fraction : jamais un décimal exact, que le juge refuserait dans une inégalité.
    vs = [var('a', '2..9' if entiere else '3|6|7|9')] + ([var('k', '2..9;±'), var('b', 'eval:%s*k' % d.replace('-a', '-1*a'))] if entiere else [var('b', '1..20;±')]) + [var('s', '0..3')]
    return variation('Résous cette inéquation.\n\n$$%sx%s{{b}}$$\n\n%s' % (a, MEME, TELS), vs,
                     [case('x' + sens + ev(k), [err('x' + faux + ev(k), 'Sens de l\'inégalité', message), err('x' + bord + ev(k), *STRICTE), err('x' + sens + ev('-(b)/(%s)' % d), 'Signe de la borne', 'Vérifie le signe du quotient : remplace $x$ par la borne, les deux membres doivent être égaux.')], acceptDecimal=True)],
                     ['On divise les deux membres par $%s$ qui est un nombre %s : le sens de l\'inégalité %s.' % (a, 'positif' if positif else 'négatif', 'ne change pas' if positif else 'change'),
                      *(['$x%s%s$' % (sens, '\\dfrac{ {{b}} }{ %s }' % a)] if entiere or not positif else []), '$x%s%s$' % (sens, ev(k)), BORNE], H11, [] if entiere else ['gcd(a,abs(b)) == 1'])


modele('O11a-sens-garde', T11 % 1, 'Nombre positif devant x : le sens ne change pas.', P, [inequation(True, True), inequation(True, False)],
       [[{'a': 3, 'k': -4, 's': 3}, {'a': 3, 'k': 4, 's': 0}], {'a': 7, 'b': -3, 's': 1}], delay=45)
modele('O11b-sens-change', T11 % 2, 'Nombre négatif devant x : le sens change.', P, [inequation(False, True), inequation(False, False)],
       [[{'a': 2, 'k': -3, 's': 0}, {'a': 2, 'k': 3, 's': 3}], {'a': 7, 'b': 3, 's': 2}], delay=45)

# --- Objectif 12 : représenter -----------------------------------------------------------------------------------
INTERVALLE = selon('s', ']-inf, {{k}}[', ']-inf, {{k}}]', ']{{k}}, +inf[', '[{{k}}, +inf[')
H12 = 'La borne est-elle une solution ? Si oui, le crochet est tourné vers les solutions ; sinon, il leur tourne le dos.'


def droite(geste):
    return '```line\nstart: {{g}}\nend: %s\nstep: 1\narrows: true\n%s: %s\n```' % (ev('g+10'), geste, INTERVALLE)


def representer(formule, lecture):
    return variation('Représente sur la droite graduée les nombres $x$ tels que $%s$\n\n%s' % (formule, droite('representer')), [var('k', '1..9;±'), var('s', '0..3'), var('m', '3..7'), var('g', 'eval:k-m')], [],
                     [lecture, selon('s', *(['La borne ${{k}}$ n\'est pas une solution : le crochet tourne le dos aux solutions.', 'La borne ${{k}}$ est une solution : le crochet est tourné vers les solutions.'] * 2)), droite('segments')], H12)


def s12(vi):
    def un(k, s, juste, faux):
        jeu = {'k': k, 's': s, 'm': 5, 'g': k - 5}
        return [spec('juste', vi, [juste], 'correct', jeu)] + [spec(n, vi, [f], 'incorrect', jeu) for n, f in faux]
    return (un(3, 0, ']-∞ ; 3[', [('mauvais crochet', ']-∞ ; 3]'), ('mauvais côté', ']3 ; +∞[')])
            + un(-2, 3, '[-2 ; +∞[', [('mauvais crochet', ']-2 ; +∞['), ('mauvais côté', ']-∞ ; -2]')]))


COTE = selon('s', 'strictement plus petits que', 'plus petits que ou égaux à', 'strictement plus grands que', 'plus grands que ou égaux à')
modele('O12a-representer', 'Représenter les solutions d\'une inéquation déjà résolue (3e)', 'Borne entière ; x à gauche ou à droite du symbole.', P,
       [representer('x%s{{k}}' % MEME, 'Ce sont les nombres %s ${{k}}$' % COTE), representer('{{k}}%sx' % CONTRAIRE, 'On lit aussi $x%s{{k}}$ : ce sont les nombres %s ${{k}}$' % (MEME, COTE))],
       [{'k': 3, 's': 0, 'm': 5}] * 2, s12(0) + s12(1), delay=45)

# --- Objectif 13 : graphiquement ---------------------------------------------------------------------------------
T13 = 'Résoudre graphiquement une inéquation du type ax ⩾ b : cas %d (3e)'
H13 = 'Cherche le point de la droite qui a pour ordonnée le nombre de droite, puis regarde de quel côté sont les points qui conviennent.'


def graphique(monte, horizontale):
    a, sens, bord, faux, m = ('{{a}}', MEME, MEME_BORD, CONTRAIRE, 'a') if monte else ('-{{a}}', CONTRAIRE, CONTRAIRE_BORD, MEME, '-a')
    b = ev('%s*z' % m.replace('-a', '-1*a'))
    bloc = '```courbe\nx: -5 ; 5\ny: -10 ; 10\ngrille: 1 ; 1\nf(x) = (%s)*x   bleu   nom=\\mathcal{D}\n%staille: moyenne\ndescription: %s\n```'
    trace = 'g(x) = %s   rouge   pointillé   nom=\\mathcal{H}\n' % b
    d2 = 'Droite D qui passe par l\'origine et droite horizontale H.'
    return variation('La droite $\\mathcal{D}$ a pour équation $y=%sx$%s\n\n%s\n\nRésous graphiquement cette inéquation.\n\n$$%sx%s%s$$\n\n%s'
                     % (a, ' et la droite $\\mathcal{H}$ a pour équation $y=%s$' % b if horizontale else '', bloc % (a, trace if horizontale else '', d2 if horizontale else 'Droite D qui passe par l\'origine.'), a, MEME, b, TELS),
                     [var('a', '2|3'), var('z', '1..3;±'), var('s', '0..3')],
                     [case('x' + sens + '{{z}}', [err('x' + faux + '{{z}}', 'Sens de l\'inégalité', 'La droite %s : regarde de quel côté du point d\'intersection sont les points qui conviennent.' % ('monte' if monte else 'descend')),
                                                   err('x' + sens + b, 'Ordonnée lue', 'Les solutions sont des abscisses : lis la borne sur l\'axe horizontal.'), err('x' + bord + '{{z}}', *STRICTE)])],
                     ['Le point de $\\mathcal{D}$ d\'ordonnée $%s$ a pour abscisse ${{z}}$' % b, bloc % (a, trace, d2),
                      'On cherche les points de $\\mathcal{D}$ situés %s. La droite %s : ils sont à %s du point d\'intersection.' % (selon('s', 'sous la droite horizontale', 'sous la droite horizontale ou sur elle', 'au-dessus de la droite horizontale', 'au-dessus de la droite horizontale ou sur elle'),
                                                                                                          'monte' if monte else 'descend', selon('s', *(['gauche', 'gauche', 'droite', 'droite'] if monte else ['droite', 'droite', 'gauche', 'gauche']))),
                      'Les solutions sont les nombres $x$ tels que $x%s{{z}}$' % sens], H13)


modele('O13a-droite-qui-monte', T13 % 1, 'Droite qui monte.', '3-057', [graphique(True, True), graphique(True, False)], [{'a': 2, 'z': 3, 's': 3}, {'a': 3, 'z': -2, 's': 0}], delay=60)
modele('O13b-droite-qui-descend', T13 % 2, 'Droite qui descend.', '3-057', [graphique(False, True), graphique(False, False)], [{'a': 2, 'z': -2, 's': 0}, {'a': 3, 'z': 2, 's': 3}], delay=60)

# --- Objectif 14 : problèmes -------------------------------------------------------------------------------------
T14 = 'Résoudre un problème à l\'aide d\'une inéquation : cas %d (3e)'
H14 = 'Appelle $x$ le nombre cherché et traduis « au plus » ou « au moins » par une inéquation. La réponse est un nombre entier.'


def probleme(enonce, quoi, total, unite, plus):
    bas, haut = ev('floor(t/p)'), ev('floor(t/p)+1')
    bon, faux = (bas, haut) if plus else (haut, bas)
    signe = '\\leqslant ' if plus else '\\geqslant '
    q = ev('round(10*t/p)/10', 'd')
    return variation(enonce, [var('p', unite), var('t', total), var('r', 'eval:mod(t,p)')],
                     [case(bon, [err(faux, 'Arrondi du mauvais côté', 'Avec ce nombre, on dépasse la limite.' if plus else 'Avec ce nombre, il en manque encore.'), err(q, 'Quotient décimal', 'On compte des objets : la réponse est un nombre entier.'),
                                 err(ev('t-p'), 'Soustraction', 'La même quantité est comptée plusieurs fois : il faut diviser, pas soustraire.')])],
                     ['On note $x$ le nombre de %s : ${{p}}x%s{{t}}$' % (quoi, signe), '$x%s\\dfrac{ {{t}} }{ {{p}} }$ avec $\\dfrac{ {{t}} }{ {{p}} }\\approx%s$' % (signe, q),
                      'Le plus %s nombre entier qui convient est $%s$' % ('grand' if plus else 'petit', bon)], H14, ['10*r > p', '10*r < 9*p'])


modele('O14a-au-plus', T14 % 1, 'Le plus grand entier qui convient.', P,
       [probleme('Une étagère supporte une masse de ${{t}}$ kilogrammes au plus. On y pose des cartons de ${{p}}$ kilogrammes chacun.\n\nOn peut poser au plus $?$ cartons.', 'cartons', '80..200', '7..15', True),
        probleme('On découpe des bracelets de ${{p}}$ centimètres dans un ruban de ${{t}}$ centimètres.\n\nOn peut découper au plus $?$ bracelets.', 'bracelets', '150..400', '16..24', True)],
       [{'p': 12, 't': 100}, {'p': 18, 't': 250}], delay=75)
modele('O14b-au-moins', T14 % 2, 'Le plus petit entier qui convient.', P,
       [probleme('Un collège transporte ${{t}}$ élèves dans des cars de ${{p}}$ places.\n\nIl faut au moins $?$ cars.', 'cars', '200..600', '45..60', False),
        probleme('On veut verser au moins ${{t}}$ litres d\'eau dans un bassin avec un seau de ${{p}}$ litres.\n\nIl faut verser au moins $?$ seaux pleins.', 'seaux', '80..250', '8..15', False)],
       [{'p': 52, 't': 340}, {'p': 12, 't': 100}], delay=75)
