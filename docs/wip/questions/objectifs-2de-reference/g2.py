"""Écrit les 11 modèles neufs du groupe « Comparer et encadrer » (objectifs 6 à 9).

Usage : python3 docs/wip/questions/objectifs-2de-reference/g2.py scripts/questions/2de-objectifs-reference-comparer
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], GEN + ' > variations', N)

# --- Objectif 6 : comparer les images de deux nombres -------------------------------------------------------------------
NOTE = {'carré': 'x^2', 'valeur absolue': AX, 'inverse': IX, 'racine carrée': RX, 'cube': 'x^3'}
RANGS = ['<', '=', '>']
V6 = [var('p', '11..49'), var('d', '1..9'), var('q', 'eval:p+d')]
PASDIX = ['mod(p,10) != 0', 'mod(q,10) != 0']


def compare(nom, u, v, juste, messages, etapes, hint, variables=V6, conditions=PASDIX):
    options = [f'$f(u){r}f(v)$' for r in RANGS]
    noms = ['Rangé dans l\'autre sens', 'Images égales', 'Rangé dans l\'autre sens']
    egal = messages if isinstance(messages, str) else messages[1]
    sens = messages if isinstance(messages, str) else messages[0]
    if juste == 1:
        noms = ['Plus petite', '', 'Plus grande']
    return qcm(f'On note $f$ la fonction {nom} : $f(x)={NOTE[nom]}$. On pose $u={u}$ et $v={v}$.\n\nSans calculer les images, on peut dire que :', options, juste,
               {i: (noms[i], egal if i == 1 else sens) for i in range(3) if i != juste}, variables, etapes, hint, conditions)


P, Q, MP, MQ = '{{eval:p/10;d}}', '{{eval:q/10;d}}', '{{eval:-p/10;d}}', '{{eval:-q/10;d}}'
DIFF = 'Deux nombres différents de même signe n\'ont pas la même image.'
H6 = 'Sur la courbe, place les deux abscisses : de quel côté de $0$ sont-elles ? La fonction y monte-t-elle ou y descend-elle ?'


def positifs(nom, u, v, sens='croissante', borne='\\left[0\\,;+\\infty\\right['):
    garde = sens == 'croissante'
    petit = u == P
    juste = 0 if petit == garde else 2
    return compare(nom, u, v, juste, ('Sur les nombres positifs, cette fonction est ' + sens + ' : l\'ordre ' + ('est conservé.' if garde else 'change.'), DIFF),
                   [f'$u$ et $v$ sont positifs, et ${u}{"<" if petit else ">"}{v}$.', f'La fonction {nom} est {sens} sur ${borne}$ : elle {"conserve" if garde else "change"} l\'ordre. Donc $f(u){RANGS[juste]}f(v)$.'], H6)


def negatifs(nom, u, v, sens='décroissante', borne='\\left]-\\infty\\,;0\\right]'):
    garde = sens == 'croissante'
    petit = u == MQ
    juste = 0 if petit == garde else 2
    return compare(nom, u, v, juste, ('Sur les nombres négatifs, cette fonction est ' + sens + ' : l\'ordre ' + ('est conservé.' if garde else 'change.'), DIFF),
                   [f'$u$ et $v$ sont négatifs, et ${u}{"<" if petit else ">"}{v}$.', f'La fonction {nom} est {sens} sur ${borne}$ : elle {"conserve" if garde else "change"} l\'ordre. Donc $f(u){RANGS[juste]}f(v)$.'], H6)


T6 = 'Comparer deux images par une fonction de référence : cas '
modele('O6a-comparer-meme-signe', T6 + '1', 'Carré ou valeur absolue, deux nombres de même signe.', '2-356',
       [positifs('carré', P, Q), negatifs('carré', MQ, MP), positifs('valeur absolue', Q, P), negatifs('valeur absolue', MP, MQ)], [{'p': 24, 'd': 7}] * 4, delay=30)
LOIN = 'L\'un des nombres est négatif : compare leurs distances à 0, pas les nombres.'
H6B = 'Quel nombre positif a la même image que le nombre négatif ?'


def opposes(nom, u, v):
    """Un nombre négatif et un nombre positif : l'image suit la distance à 0."""
    neg, pos = (u, v) if u.startswith('{{eval:-') else (v, u)
    dist = P if neg == MP else Q
    du, dv = (dist, pos) if u == neg else (pos, dist)
    juste = 1 if dist == pos else (0 if du == P else 2)
    egal = 'Ces deux nombres ne sont pas opposés : ils ne sont pas à la même distance de 0.'
    message = 'Ces deux nombres sont opposés : que sait-on de leurs images ?' if juste == 1 else (LOIN, egal)
    variables, cond = (V6[:1], PASDIX[:1]) if juste == 1 else (V6, PASDIX)
    suite = f'Donc $f(u){RANGS[juste]}f(v)$.' if juste == 1 else f'Sur les nombres positifs, la fonction {nom} est croissante et ${du}{RANGS[juste]}{dv}$. Donc $f(u){RANGS[juste]}f(v)$.'
    return compare(nom, u, v, juste, message, [f'${neg}$ et ${dist}$ sont opposés : ils ont la même image.', suite], H6B, variables, cond)


modele('O6b-comparer-signes-contraires', T6 + '2', 'Carré ou valeur absolue, signes contraires.', '2-356',
       [opposes('carré', MQ, P), opposes('carré', MP, Q), opposes('carré', MP, P), opposes('valeur absolue', Q, MP), opposes('valeur absolue', MQ, P)],
       [{'p': 24, 'd': 7}] * 2 + [{'p': 24}] + [{'p': 24, 'd': 7}] * 2, delay=45)
SI = ('Un nombre et son inverse ont le même signe : lequel des deux inverses est négatif ?', 'Deux nombres différents n\'ont jamais le même inverse.')


def inverses(u, v):
    juste = 0 if u.startswith('{{eval:-') else 2
    return compare('inverse', u, v, juste, SI, [f'L\'inverse d\'un nombre négatif est négatif, celui d\'un nombre positif est positif.', f'Donc $f(u){RANGS[juste]}f(v)$ : pas besoin du sens de variation.'], 'Commence par le signe de chaque inverse.')


modele('O6c-comparer-inverse', T6 + '3', 'Inverse, même signe ou signes contraires.', '2-356',
       [positifs('inverse', P, Q, 'décroissante', '\\left]0\\,;+\\infty\\right['), negatifs('inverse', MQ, MP, 'décroissante', '\\left]-\\infty\\,;0\\right['), inverses(MQ, P), inverses(Q, MP)], [{'p': 24, 'd': 7}] * 4, delay=45)
DC = 'Deux nombres différents n\'ont jamais le même cube.'
CC = ['La fonction cube est croissante sur $\\mathbb{R}$, pour les nombres négatifs aussi : elle conserve l\'ordre.']
modele('O6d-comparer-racine-cube', T6 + '4', 'Racine carrée ou cube.', '2-356',
       [positifs('racine carrée', P, Q), positifs('racine carrée', Q, P),
        compare('cube', MQ, MP, 0, ('Contrairement au carré, le cube conserve l\'ordre, même pour des nombres négatifs.', DC), CC + ['$%s<%s$, donc $f(u)<f(v)$.' % (MQ, MP)], H6),
        compare('cube', P, MQ, 2, ('Contrairement au carré, le cube d\'un nombre négatif est négatif.', DC), CC + ['$%s>%s$, donc $f(u)>f(v)$.' % (P, MQ)], H6)], [{'p': 24, 'd': 7}] * 4, delay=30)

# --- Objectif 7 : ranger x, x², x³ et √x -----------------------------------------------------------------------------------
JUSTE, INVERSE, RACINE = ['3', '0', '1', '2'], ['2', '1', '0', '3'], [['3', '0', '2', '1'], ['0', '3', '1', '2']]


def ranger(donnee, variables, etapes, petit, conditions=None):
    ordre = ['x^3', 'x^2', 'x', RX] if petit else [RX, 'x', 'x^2', 'x^3']
    return variation(donnee + '\n\nSans calculer, range dans l\'ordre croissant.\n\n```ranger\nsigne: <\n' + ''.join(f'- ${o}$\n' for o in ordre) + '```', variables, [], etapes,
                     'Multiplier un nombre positif par $x$, est-ce que cela l\'agrandit ou le rapetisse, ici ?', conditions)


def specs7(jeux, petit):
    return [s for i, j in enumerate(jeux) for s in (spec('juste', i, JUSTE, 'correct', j), spec('ordre inversé', i, INVERSE, 'incorrect', j), spec('racine mal placée', i, RACINE[0 if petit else 1], 'incorrect', j))]


E7P = ['$x$ est entre $0$ et $1$ : multiplier par $x$ rend plus petit. Donc $x^2<x$, puis $x^3<x^2$.', '$\\sqrt{x}$ est aussi entre $0$ et $1$, et son carré est $x$ : donc $x<\\sqrt{x}$.', '$x^3<x^2<x<\\sqrt{x}$']
E7G = ['$x$ est plus grand que $1$ : multiplier par $x$ rend plus grand. Donc $x<x^2$, puis $x^2<x^3$.', '$\\sqrt{x}$ est aussi plus grand que $1$, et son carré est $x$ : donc $\\sqrt{x}<x$.', '$\\sqrt{x}<x<x^2<x^3$']
T7 = 'Ranger x, x², x³ et √x : cas '
J7 = [{'a': 4}, {'p': 2, 'g': 3, 'q': 5}, {}]
modele('O7a-ranger-entre-0-et-1', T7 + '1', 'Nombre compris entre 0 et 1.', '2-358',
       [ranger('On pose $x=0{,}{{a}}$.', [var('a', '1..9')], E7P, True), ranger('On pose $x=\\dfrac{ {{p}} }{ {{q}} }$.', [var('p', '1..7'), var('g', '1..5'), var('q', 'eval:p+g')], E7P, True, ['gcd(p,q) == 1']),
        ranger('$x$ est un nombre tel que $0<x<1$.', [], E7P, True)], J7, specs7(J7, True), noeud=CARRE + ' > définition et courbe', delay=45)
J8 = [{'u': 2, 'a': 4}, {'q': 3, 'g': 2, 'p': 5}, {}]
modele('O7b-ranger-plus-grand-que-1', T7 + '2', 'Nombre plus grand que 1.', '2-358',
       [ranger('On pose $x={{u}}{,}{{a}}$.', [var('u', '1..9'), var('a', '1..9')], E7G, False), ranger('On pose $x=\\dfrac{ {{p}} }{ {{q}} }$.', [var('q', '2..7'), var('g', '1..5'), var('p', 'eval:q+g')], E7G, False, ['gcd(p,q) == 1']),
        ranger('$x$ est un nombre tel que $x>1$.', [], E7G, False)], J8, specs7(J8, False), noeud=CARRE + ' > définition et courbe', delay=45)

# --- Objectif 8 : encadrer x² -----------------------------------------------------------------------------------------------
A2, B2 = '{{eval:a^2}}', '{{eval:b^2}}'
VAB = [var('a', '1..6'), var('d', '1..5'), var('b', 'eval:a+d')]
DOUBLE = 'Tu as multiplié par 2 : le carré d\'un nombre, c\'est ce nombre multiplié par lui-même.'


def encadrer(g, d, signe, gauche, droite, milieu, cases, variables, etapes, hint, conditions=None, signe2=None):
    s2 = signe2 or (signe, signe)
    return variation(f'Soit $x$ un nombre réel tel que ${g}{signe}x{signe}{d}$.\n\nComplète l\'encadrement.\n\n$$?{s2[0]}{milieu}{s2[1]}?$$', variables, cases, etapes, hint, conditions)


def carre_positif(s):
    return encadrer('{{a}}', '{{b}}', s, A2, B2, 'x^2', [case(A2, [err(B2, 'Bornes échangées', 'La borne de gauche doit être la plus petite.'), err('{{eval:2*a}}', 'Double', DOUBLE)]), case(B2, [err(A2, 'Bornes échangées', 'La borne de droite doit être la plus grande.'), err('{{eval:2*b}}', 'Double', DOUBLE)])], VAB,
                    ['$x$ est positif, et la fonction carré est croissante sur $\\left[0\\,;+\\infty\\right[$ : l\'ordre est conservé.', f'${{{{a}}}}^2{s}x^2{s}{{{{b}}}}^2$, c\'est-à-dire ${A2}{s}x^2{s}{B2}$.'], 'Sur les nombres positifs, la fonction carré est-elle croissante ou décroissante ?')


def carre_negatif(s):
    neg = 'Un carré n\'est jamais négatif.'
    return encadrer('-{{b}}', '-{{a}}', s, A2, B2, 'x^2', [case(A2, [err(B2, 'Ordre non changé', 'Sur les nombres négatifs, la fonction carré est décroissante : l\'ordre change.'), err('{{eval:-b^2}}', 'Carré négatif', neg)]), case(B2, [err(A2, 'Ordre non changé', 'Sur les nombres négatifs, la fonction carré est décroissante : l\'ordre change.'), err('{{eval:-a^2}}', 'Carré négatif', neg)])], VAB,
                    ['$x$ est négatif, et la fonction carré est décroissante sur $\\left]-\\infty\\,;0\\right]$ : l\'ordre change.', f'$(-{{{{a}}}})^2{s}x^2{s}(-{{{{b}}}})^2$, c\'est-à-dire ${A2}{s}x^2{s}{B2}$.'], 'Sur les nombres négatifs, la fonction carré est-elle croissante ou décroissante ?')


def carre_zero(gauche, s):
    g, d = ('-{{b}}', '{{a}}') if gauche else ('-{{a}}', '{{b}}')
    return encadrer(g, d, s, '0', B2, 'x^2', [case('0', [err(A2, 'Minimum oublié', 'x peut être égal à 0 : quel est alors son carré ?'), err('-' + (B2 if gauche else A2), 'Carré négatif', 'Un carré n\'est jamais négatif.')]), case(B2, [err(A2, 'Mauvaise extrémité', 'Compare les carrés des deux bornes : le plus grand est celui de la borne la plus éloignée de 0.')])], VAB,
                    ['$x$ peut être négatif, nul ou positif. Le plus petit carré possible est $0$, pour $x=0$.', f'La borne la plus éloignée de $0$ est ${"-" if gauche else ""}{{{{b}}}}$ ; son carré est ${B2}$. Donc $0\\leqslant x^2{s}{B2}$.'], 'L\'intervalle contient $0$ : quel est le plus petit carré possible ? Et de quel côté le carré est-il le plus grand ?', signe2=('\\leqslant ', s))


L = '\\leqslant '
T8 = 'Encadrer x² quand on connaît un encadrement de x : cas '
JAB = {'a': 3, 'd': 2}
modele('O8a-encadrer-carre-positif', T8 + '1', 'x positif.', '2-355', [carre_positif('<'), carre_positif(L)], [JAB] * 2, noeud=CARRE + ' > variations', delay=45)
modele('O8b-encadrer-carre-negatif', T8 + '2', 'x négatif.', '2-355', [carre_negatif('<'), carre_negatif(L)], [JAB] * 2, noeud=CARRE + ' > variations', delay=45)
modele('O8c-encadrer-carre-avec-0', T8 + '3', 'x entre un nombre négatif et un nombre positif.', '2-355', [carre_zero(g, s) for g in (True, False) for s in ('<', L)], [JAB] * 4, noeud=CARRE + ' > variations', delay=60)

# --- Objectif 9 : encadrer 1/x -----------------------------------------------------------------------------------------------
V9 = [var('a', '2..6'), var('d', '1..5'), var('b', 'eval:a+d')]
CHANGE = 'La fonction inverse est décroissante pour ces nombres : l\'ordre change.'


def inv(s, moins, demi=False):
    """1/x pour x entre a et b (ou entre -b et -a) ; `demi` : la borne la plus proche de 0 est 1/a."""
    m = '-' if moins else ''
    fa = m + ('{{a}}' if demi else '\\frac{1}{ {{a}} }')
    fb = m + '\\frac{1}{ {{b}} }'
    ba, bb = m + ('\\dfrac{1}{ {{a}} }' if demi else '{{a}}'), m + '{{b}}'
    g, d = (bb, ba) if moins else (ba, bb)
    jg, jd = (fa, fb) if moins else (fb, fa)
    signe = 'Un nombre et son inverse ont le même signe.'
    joli = [x.replace('\\frac', '\\dfrac') for x in (jg, jd)]
    dom = '\\left]-\\infty\\,;0\\right[' if moins else '\\left]0\\,;+\\infty\\right['
    oppose = [x[1:] if x.startswith('-') else '-' + x for x in (jg, jd)]
    return encadrer(g, d, s, jg, jd, IX, [deci(jg, [err(jd, 'Ordre non changé', CHANGE), err(oppose[0], 'Signe', signe)]), deci(jd, [err(jg, 'Ordre non changé', CHANGE), err(oppose[1], 'Signe', signe)])], V9,
                    [f'$x$ est {"négatif" if moins else "positif"}, et la fonction inverse est décroissante sur ${dom}$ : l\'ordre change.', f'L\'inverse de ${d}$ est ${joli[0]}$ et celui de ${g}$ est ${joli[1]}$ : ${joli[0]}{s}{IX}{s}{joli[1]}$.'],
                    'Pour ces nombres, la fonction inverse est-elle croissante ou décroissante ? Que devient l\'ordre ?')


T9 = 'Encadrer 1/x quand on connaît un encadrement de x : cas '
modele('O9a-encadrer-inverse-positif', T9 + '1', 'x positif.', None, [inv('<', False), inv(L, False), inv('<', False, True)], [JAB] * 3, noeud=INV + ' > variations', delay=60)
modele('O9b-encadrer-inverse-negatif', T9 + '2', 'x négatif.', None, [inv('<', True), inv(L, True), inv('<', True, True)], [JAB] * 3, noeud=INV + ' > variations', delay=60)
