"""Groupe « Conditions composées dans un programme » (objectifs 15 à 17) : 6 modèles neufs.

Usage : python3 docs/wip/questions/objectifs-3e-equations/g5.py scripts/questions/3e-objectifs-equations-conditions
"""
import sys

from commun import ALGO, CONDITION, case, cocher, distinctes, err, ev, groupe, spec, var, variation

modele = groupe(sys.argv[1], CONDITION)
P = '3-048'
ET = 'Avec « et », la condition est vraie seulement si les deux parties sont vraies.'
OU = 'Avec « ou », la condition est vraie dès qu\'une des deux parties est vraie.'

# --- Objectif 15 : condition vraie ou fausse ---------------------------------------------------------------------
T15 = 'Cocher les nombres qui rendent vraie une condition composée : cas %d'
H15 = 'Pour chaque nombre, teste d\'abord les deux parties de la condition séparément.'
UNE = ('Une seule partie vraie', 'Pour ce nombre, une seule des deux parties est vraie : avec « et », il faut les deux.')
AUCUNE = ('Aucune partie vraie', 'Pour ce nombre, les deux parties sont fausses.')
BORD = ('Borne', 'L\'inégalité est stricte : ce nombre n\'est pas plus grand ni plus petit que lui-même.')


def coche(condition, options, erreurs, variables, etapes, conditions=()):
    return cocher('Coche les valeurs de $x$ pour lesquelles cette condition est vraie.\n\n**%s**' % condition, ['$%s$' % ev(o) for o in options], erreurs, variables, etapes, H15, distinctes(*options) + list(conditions))


modele('O15a-et', T15 % 1, 'Condition avec « et » : intervalle, multiple et inégalité.', P,
       [coche('$x>{{p}}$ et $x<{{q}}$', ['p+1', 'q-h', 'p-h', 'q+h', 'q'], [UNE, UNE, ('Borne', BORD[1])], [var('p', '2..20'), var('l', '6..9'), var('q', 'eval:p+l'), var('h', '1..3')],
              [ET, 'Il faut un nombre à la fois plus grand que ${{p}}$ et plus petit que ${{q}}$', '$%s$ et $%s$ conviennent.' % (ev('p+1'), ev('q-h'))]),
        coche('$x$ est un multiple de ${{m}}$ et $x>{{p}}$', ['p+m', 'p+3*m', 'p-m', 'p+m+1', 'p'], [UNE, UNE, UNE], [var('m', '3..6'), var('k', '3..6'), var('p', 'eval:m*k')],
              [ET, '$%s$ n\'est pas un multiple de ${{m}}$' % ev('p+m+1'), '$%s$ et ${{p}}$ ne sont pas plus grands que ${{p}}$' % ev('p-m'), '$%s$ et $%s$ conviennent.' % (ev('p+m'), ev('p+3*m'))])],
       [{'p': 3, 'l': 7, 'h': 2}, {'m': 4, 'k': 5}], options=ALGO, delay=60)
modele('O15b-ou', T15 % 2, 'Condition avec « ou » : extérieur d\'un intervalle, multiple ou inégalité.', P,
       [coche('$x<{{p}}$ ou $x>{{q}}$', ['p-h', 'q+h', 'p+1', 'q-h', 'q'], [AUCUNE, AUCUNE, ('Borne', BORD[1])], [var('p', '4..20'), var('l', '6..9'), var('q', 'eval:p+l'), var('h', '1..3')],
              [OU, '$%s$ est plus petit que ${{p}}$ et $%s$ est plus grand que ${{q}}$ : ils conviennent.' % (ev('p-h'), ev('q+h')), 'Les trois autres nombres ne conviennent pas : ils vont de ${{p}}$ à ${{q}}$'])]
       + [coche('$x$ est un multiple de ${{m}}$ ou $x<{{p}}$', ['p-m', autre, 'p+1', 'p+m+1', 'p+2*m-1'], [AUCUNE] * 3, [var('m', '3..6'), var('k', '3..6'), var('p', 'eval:m*k')],
                [OU, '$%s$ rend vraies les deux parties : il convient.' % ev('p-m'), fin, 'Les trois autres nombres sont plus grands que ${{p}}$ et ne sont pas des multiples de ${{m}}$'])
          for autre, fin in (('p+2*m', '$%s$ est un multiple de ${{m}}$ : il convient.' % ev('p+2*m')), ('p-1', '$%s$ est plus petit que ${{p}}$ : il convient.' % ev('p-1')))],
       [{'p': 5, 'l': 7, 'h': 2}, {'m': 4, 'k': 5}, {'m': 3, 'k': 4}], options=ALGO, delay=60)

# --- Objectif 16 : résultat d'un programme -----------------------------------------------------------------------
T16 = 'Trouver le résultat d\'un programme avec une condition composée : cas %d'
H16 = 'Remplace chaque variable par sa valeur et teste les deux parties de la condition. Quelles instructions sont alors exécutées ?'
AUTRE = ('Mauvaises instructions', 'Ce ne sont pas ces instructions qui sont exécutées : teste à nouveau les deux parties de la condition.')
DEUX = ('Toutes les instructions', 'Un seul des deux groupes d\'instructions est exécuté, jamais les deux.')
DEPART = ('Valeur de départ', 'C\'est la valeur de départ : la variable change ensuite dans le programme.')
MUL, ADD = 'mettre [x v] à ((x) * ({{a}}))', 'ajouter ({{b}}) à [x v]'


def resultat(depart, condition, vrai, variables, etapes, conditions=()):
    """Si la condition est vraie, x est multiplié par a ; sinon, x augmente de b."""
    bon, faux = ('n*a', 'n+b') if vrai else ('n+b', 'n*a')
    prog = '```scratch\n%s\nsi <%s> alors\n%s\nsinon\n%s\nfin\ndire (x)\n```' % ('\n'.join(depart), condition, MUL, ADD)
    fin = ('La condition est vraie : $x$ devient ${{n}}\\times{{a}}=%s$' if vrai else 'La condition est fausse : $x$ devient ${{n}}+{{b}}=%s$') % ev(bon)
    return variation('Voici un programme.\n\n%s\n\nÀ la fin, le programme dit $?$' % prog, variables + [var('a', '2..5'), var('b', '6..20')],
                     [case(ev(bon), [err(ev(faux), *AUTRE), err(ev('n*a+b'), *DEUX), err('{{n}}', *DEPART)])], etapes + [fin], H16, distinctes('n*a', 'n+b', 'n*a+b', 'n') + list(conditions))


X, XY = ['mettre [x v] à ({{n}})'], ['mettre [x v] à ({{n}})', 'mettre [y v] à ({{y}})']
BORNES = [var('p', '2..12'), var('l', '6..10'), var('q', 'eval:p+l')]
modele('O16a-et', T16 % 1, 'Condition avec « et ».', P,
       [resultat(X, '<(x) > [{{p}}]> et <(x) < [{{q}}]>', True, BORNES + [var('h', '1..5'), var('n', 'eval:p+h')], ['« $x>{{p}}$ » est vraie et « $x<{{q}}$ » est vraie.', ET]),
        resultat(X, '<(x) > [{{p}}]> et <(x) < [{{q}}]>', False, BORNES + [var('h', '0..5'), var('n', 'eval:q+h')], ['« $x>{{p}}$ » est vraie, mais « $x<{{q}}$ » est fausse.', ET]),
        resultat(XY, '<(x) > [{{p}}]> et <(y) > [{{q}}]>', False, BORNES + [var('h', '1..5'), var('n', 'eval:p-h'), var('j', '1..5'), var('y', 'eval:q+j')], ['« $x>{{p}}$ » est fausse, et « $y>{{q}}$ » est vraie.', ET], ['n > 1'])],
       [{'p': 4, 'l': 8, 'h': 3, 'a': 3, 'b': 10}, {'p': 4, 'l': 8, 'h': 2, 'a': 3, 'b': 10}, {'p': 9, 'l': 6, 'h': 2, 'j': 3, 'a': 3, 'b': 10}], options=ALGO, delay=60)
modele('O16b-ou', T16 % 2, 'Condition avec « ou ».', P,
       [resultat(X, '<(x) < [{{p}}]> ou <(x) > [{{q}}]>', True, BORNES + [var('h', '1..5'), var('n', 'eval:q+h')], ['« $x<{{p}}$ » est fausse, mais « $x>{{q}}$ » est vraie.', OU]),
        resultat(X, '<(x) < [{{p}}]> ou <(x) > [{{q}}]>', False, BORNES + [var('h', '0..5'), var('n', 'eval:p+h')], ['« $x<{{p}}$ » est fausse et « $x>{{q}}$ » est fausse.', OU]),
        resultat(XY, '<(x) > [{{p}}]> ou <(y) > [{{q}}]>', True, BORNES + [var('h', '1..5'), var('n', 'eval:p+h'), var('j', '1..5'), var('y', 'eval:q-j')], ['« $x>{{p}}$ » est vraie, et « $y>{{q}}$ » est fausse.', OU])],
       [{'p': 4, 'l': 8, 'h': 2, 'a': 3, 'b': 10}, {'p': 4, 'l': 8, 'h': 3, 'a': 3, 'b': 10}, {'p': 4, 'l': 8, 'h': 2, 'j': 3, 'a': 3, 'b': 10}], options=ALGO, delay=60)

# --- Objectif 17 : écrire un programme ---------------------------------------------------------------------------
T17 = 'Écrire un programme avec une condition composée : cas %d'
PROG = 'si %s %s %s alors [ afficher %s ] sinon [ afficher %s ]'
H17 = 'Écris d\'abord les deux parties de la condition. Doivent-elles être vraies toutes les deux, ou une seule suffit-elle ?'


def ecrire(enonce, prog, essais, variables, etapes, conditions=()):
    return variation(enonce + '\n\n```calcul\nniveau: 3e\nattendu: %s\nessais: %s\n```' % (prog, essais), variables, [], etapes, H17, list(conditions))


def sp(vi, jeu, cas):
    return [spec(n, vi, [p], 'correct' if ok else 'incorrect', jeu) for n, p, ok in cas]


RM = 'reste de nombre par %s = 0'
MULTIPLE = 'Multiple de ${{m}}$ : le reste de la division de **nombre** par ${{m}}$ est égal à $0$'
modele('O17a-et', T17 % 1, 'Condition avec « et ».', P,
       [ecrire('Écris un programme qui affiche $1$ si le nombre choisi est un multiple de ${{m}}$ **et** est strictement plus petit que ${{s}}$ et qui affiche $0$ sinon.', PROG % (RM % '{{m}}', 'et', 'nombre < {{s}}', 1, 0),
               '%s ; %s ; {{s}} ; %s ; %s' % (ev('s-m'), ev('s-1'), ev('s+m'), ev('s+1')), [var('m', '3|4|5|6'), var('k', '4..9'), var('s', 'eval:m*k')], [MULTIPLE, 'Les deux parties doivent être vraies en même temps : on les relie par **et**', 'Alors on affiche $1$, sinon on affiche $0$']),
        ecrire('Un cinéma propose un tarif réduit aux personnes qui ont **strictement plus** de ${{p}}$ ans et **strictement moins** de ${{q}}$ ans. Le nombre choisi est l\'âge d\'une personne.\n\nÉcris un programme qui affiche ${{r}}$ (le tarif réduit) ou ${{t}}$ (le tarif normal).', PROG % ('nombre > {{p}}', 'et', 'nombre < {{q}}', '{{r}}', '{{t}}'),
               '%s ; {{p}} ; %s ; %s ; {{q}} ; %s' % (ev('p-1'), ev('p+1'), ev('q-1'), ev('q+1')), [var('p', '11|12|13|14'), var('q', '18|21|25|26'), var('r', '4..6'), var('t', '8..11')], ['L\'âge doit être plus grand que ${{p}}$ et plus petit que ${{q}}$', 'Les deux parties doivent être vraies en même temps : on les relie par **et**', 'Alors on affiche ${{r}}$, sinon on affiche ${{t}}$'])],
       [{'m': 4, 'k': 7}, {'p': 12, 'q': 18, 'r': 5, 't': 9}],
       sp(0, {'m': 4, 'k': 7, 's': 28}, [('référence', PROG % (RM % 4, 'et', 'nombre < 28', 1, 0), True), ('parties échangées', PROG % ('nombre < 28', 'et', RM % 4, 1, 0), True), ('ou au lieu de et', PROG % (RM % 4, 'ou', 'nombre < 28', 1, 0), False), ('inégalité large', PROG % (RM % 4, 'et', 'nombre ≤ 28', 1, 0), False), ('affichages échangés', PROG % (RM % 4, 'et', 'nombre < 28', 0, 1), False)])
       + sp(1, {'p': 12, 'q': 18, 'r': 5, 't': 9}, [('référence', PROG % ('nombre > 12', 'et', 'nombre < 18', 5, 9), True), ('ou au lieu de et', PROG % ('nombre > 12', 'ou', 'nombre < 18', 5, 9), False), ('inégalités larges', PROG % ('nombre ≥ 12', 'et', 'nombre ≤ 18', 5, 9), False)]),
       level=2, options=ALGO, delay=240)
modele('O17b-ou', T17 % 2, 'Condition avec « ou ».', P,
       [ecrire('Écris un programme qui affiche $1$ si le nombre choisi est strictement plus petit que ${{p}}$ **ou** strictement plus grand que ${{q}}$ et qui affiche $0$ sinon.', PROG % ('nombre < {{p}}', 'ou', 'nombre > {{q}}', 1, 0),
               '%s ; {{p}} ; %s ; {{q}} ; %s' % (ev('p-1'), ev('p+1'), ev('q+1')), [var('p', '3..9'), var('l', '8..15'), var('q', 'eval:p+l')], ['Une seule des deux parties suffit : on les relie par **ou**', 'Avec **et**, la condition serait toujours fausse : aucun nombre n\'est à la fois plus petit que ${{p}}$ et plus grand que ${{q}}$', 'Alors on affiche $1$, sinon on affiche $0$']),
        ecrire('Un musée est à prix réduit pour les personnes qui ont **strictement moins** de ${{p}}$ ans **ou** **strictement plus** de ${{q}}$ ans. Le nombre choisi est l\'âge d\'une personne.\n\nÉcris un programme qui affiche ${{r}}$ (le prix réduit) ou ${{t}}$ (le prix normal).', PROG % ('nombre < {{p}}', 'ou', 'nombre > {{q}}', '{{r}}', '{{t}}'),
               '%s ; {{p}} ; 40 ; {{q}} ; %s' % (ev('p-1'), ev('q+1')), [var('p', '12|16|18'), var('q', '60|62|65'), var('r', '3..6'), var('t', '8..12')], ['L\'âge doit être plus petit que ${{p}}$ ou plus grand que ${{q}}$', 'Une seule des deux parties suffit : on les relie par **ou**', 'Alors on affiche ${{r}}$, sinon on affiche ${{t}}$'])],
       [{'p': 5, 'l': 15}, {'p': 12, 'q': 60, 'r': 4, 't': 9}],
       sp(0, {'p': 5, 'l': 15, 'q': 20}, [('référence', PROG % ('nombre < 5', 'ou', 'nombre > 20', 1, 0), True), ('condition contraire', PROG % ('nombre ≥ 5', 'et', 'nombre ≤ 20', 0, 1), True), ('et au lieu de ou', PROG % ('nombre < 5', 'et', 'nombre > 20', 1, 0), False), ('inégalités larges', PROG % ('nombre ≤ 5', 'ou', 'nombre ≥ 20', 1, 0), False)])
       + sp(1, {'p': 12, 'q': 60, 'r': 4, 't': 9}, [('référence', PROG % ('nombre < 12', 'ou', 'nombre > 60', 4, 9), True), ('et au lieu de ou', PROG % ('nombre < 12', 'et', 'nombre > 60', 4, 9), False), ('prix échangés', PROG % ('nombre < 12', 'ou', 'nombre > 60', 9, 4), False)]),
       level=2, options=ALGO, delay=240)
