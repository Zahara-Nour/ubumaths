"""Écrit les 10 modèles neufs du groupe « Division euclidienne » (objectifs 1 à 4).

Usage : python3 docs/wip/questions/objectifs-6e-division/g1.py scripts/questions/6e-objectifs-division-euclidienne
"""
import sys

from division6e import EGALITE, EUCLIDIENNE, P_EUCLIDIENNE, ev, groupe, pb, posee, qcm, vs

modele = groupe(sys.argv[1], EUCLIDIENNE, P_EUCLIDIENNE)

# --- Objectif 1 : nombre de chiffres du quotient -------------------------------------------------------------------------
T1 = 'Prévoir le nombre de chiffres d\'un quotient : cas %d'
TROP = ('Autant de chiffres que le dividende', 'Le diviseur ne tient pas dans le premier chiffre du dividende : le quotient a moins de chiffres que lui.')


def fois(p):
    """d fois une puissance de dix, l'espace des milliers écrit à la main."""
    return {1000: '{{d}}\\,000', 10000: '{{d}}0\\,000'}.get(p) or ev('d*%d' % p)


def chiffres(n, erreurs, q, bornes, d, r0=0):
    """`n` chiffres au quotient ; `bornes` : intervalle du dividende."""
    bas, haut = 10 ** (n - 1), 10 ** n
    m = {10: '10', 100: '100', 1000: '1\\,000', 10000: '10\\,000', 1: '1'}
    return pb('Dans la division euclidienne de ${{N}}$ par ${{d}}$, le nombre de chiffres du quotient est $?$.',
              [(str(n), [(str(x), *e) for x, e in erreurs])], vs(d=d, q=q, r='%d..{{eval:d-1}}' % r0, N='eval:d*q+r'),
              ['On encadre ${{N}}$ entre deux produits : ${{d}}\\times%s=%s$ et ${{d}}\\times%s=%s$.' % (m[bas], fois(bas), m[haut], fois(haut)),
               '${{N}}$ est entre les deux : le quotient est au moins $%s$ et plus petit que $%s$.' % (m[bas], m[haut]),
               'Le quotient a donc $%d$ chiffre%s.' % (n, 's' if n > 1 else '')],
              'Compare ${{N}}$ à ${{d}}\\times10$, à ${{d}}\\times100$, à ${{d}}\\times1\\,000$.', ['N >= %d' % bornes[0], 'N <= %d' % bornes[1]])


PEU = ('Un chiffre de moins', 'Le diviseur tient déjà dans le premier chiffre du dividende : le quotient a autant de chiffres que lui.')
DIV = ('Autant de chiffres que le diviseur', 'Ne compte pas les chiffres du diviseur : cherche entre quels nombres se trouve le quotient.')
modele('O1a-diviseur-a-un-chiffre', T1 % 1, 'Diviseur à un chiffre.',
       [chiffres(3, [(2, PEU), (1, DIV)], '112..330', (100, 999), '3..8'), chiffres(2, [(3, TROP), (1, DIV)], '13..98', (100, 999), '3..9'),
        chiffres(4, [(3, PEU), (1, DIV)], '1112..3300', (1000, 9999), '3..8'), chiffres(3, [(4, TROP), (1, DIV)], '112..998', (1000, 9999), '3..9')])
PEU2 = ('Un chiffre de moins', 'Le diviseur tient déjà dans les deux premiers chiffres du dividende : compte un chiffre de plus.')
TROP2 = ('Un chiffre de trop', 'Le diviseur ne tient pas dans les deux premiers chiffres du dividende : il faut en prendre trois.')
MEME = ('Autant de chiffres que le dividende', 'Le diviseur a deux chiffres : il faut prendre au moins deux chiffres du dividende pour commencer.')
modele('O1b-diviseur-a-deux-chiffres', T1 % 2, 'Diviseur à deux chiffres.',
       [chiffres(2, [(3, MEME), (1, PEU2)], '11..60', (100, 999), '12..45!m(10)'), chiffres(1, [(3, MEME), (2, TROP2)], '3..9', (100, 999), '23..98!m(10)'),
        chiffres(3, [(4, MEME), (2, PEU2)], '103..600', (1000, 9999), '12..45!m(10)'), chiffres(2, [(4, MEME), (3, TROP2)], '21..98', (1000, 9999), '23..98!m(10)')])

# --- Objectif 2 : effectuer -----------------------------------------------------------------------------------------------
T2 = 'Effectuer une division euclidienne : cas %d'
POSE = 'Pose et effectue la division euclidienne.'
ENCORE = ('{{eval:q-1}}', 'Quotient trop petit', 'Avec ce quotient, le reste est plus grand que le diviseur : on peut encore mettre ${{d}}$ une fois de plus.')
GRAND = ('{{eval:q+1}}', 'Quotient trop grand', 'Multiplie ton quotient par ${{d}}$ : tu dépasses ${{N}}$.')
FIN = ['On vérifie : $({{d}}\\times{{q}})+{{r}}=%s+{{r}}={{N}}$, et le reste ${{r}}$ est plus petit que ${{d}}$.' % ev('d*q'), 'Le quotient est ${{q}}$ et le reste ${{r}}$.']
H2 = 'À chaque étape, demande-toi combien de fois ${{d}}$ tient dans le nombre. À la fin, le reste doit être plus petit que ${{d}}$.'


def division(erreurs, conditions=(), etape=None, hint=H2, **variables):
    return posee(POSE, '{{N}}', [('{{q}}', erreurs), ('{{r}}', [])], vs(**variables, N='eval:d*q+r'), ([etape] if etape else []) + FIN, hint, ['N <= 9999', *conditions])


Q3 = dict(a='1..9', b='1..9', c='1..9', q='eval:100*a+10*b+c')
modele('O2a-diviseur-a-un-chiffre', T2 % 1, 'Diviseur à un chiffre, aucun zéro au quotient.',
       [division([ENCORE, GRAND], ['N >= 1000'], d='3..9', **Q3, r='0..{{eval:d-1}}')], delay=120)
ZERO = 'Il manque un zéro au quotient : quand le diviseur ne tient pas dans le nombre, on écrit $0$ avant d\'abaisser le chiffre suivant.'
HZ = 'Chaque chiffre abaissé donne un chiffre au quotient, même quand ${{d}}$ ne tient pas dans le nombre.'
modele('O2b-zero-au-quotient', T2 % 2, 'Un zéro au quotient, au milieu ou à la fin.',
       [division([('{{eval:10*a+c}}', 'Zéro oublié', ZERO), ENCORE], ['N >= 500'], 'Au milieu, ${{d}}$ ne tient pas dans le nombre : on écrit $0$ au quotient, puis on abaisse le chiffre suivant.', HZ,
                 d='3..9', a='1..9', c='1..9', q='eval:100*a+c', r='0..{{eval:d-1}}'),
        division([('{{a}}', 'Zéro oublié', ZERO)], ['N >= 500'], 'Après avoir abaissé le dernier chiffre, ${{d}}$ ne tient pas dans le nombre : on écrit $0$ au quotient, et ce nombre est le reste.', HZ,
                 d='3..9', a='12..98!m(10)', q='eval:10*a', r='1..{{eval:d-1}}')], delay=120)
modele('O2c-diviseur-a-deux-chiffres', T2 % 3, 'Diviseur à deux chiffres.',
       [division([ENCORE, GRAND], ['N >= 200'], d='12..98!m(10)', q='12..98!m(10)', r='1..{{eval:d-1}}'),
        division([ENCORE, GRAND], ['N >= 100', 'N <= 999'], d='12..98!m(10)', q='4..9', r='1..{{eval:d-1}}')], delay=150)

# --- Objectif 3 : reconnaître et corriger l'égalité ---------------------------------------------------------------------------
H3 = 'Il faut deux choses : une égalité juste, et un reste plus petit que le diviseur ${{d}}$.'
modele('O3a-choisir-l-egalite', 'Reconnaître l\'égalité d\'une division euclidienne', 'Une seule des quatre égalités convient.',
       [qcm('L\'égalité de la division euclidienne de ${{N}}$ par ${{d}}$ est :',
            [EGALITE, '${{N}}=({{d}}\\times%s)+%s$' % (ev('q-1'), ev('r+d')), '${{N}}=({{d}}\\times%s)-%s$' % (ev('q+1'), ev('d-r')), '${{N}}=({{d}}\\times%s)+{{r}}$' % ev('q+1')], 0,
            {1: ('Reste trop grand', 'Cette égalité est juste, mais le reste est plus grand que le diviseur ${{d}}$.'),
             2: ('Soustraction', 'Cette égalité est juste, mais dans une division euclidienne on ajoute le reste.'),
             3: ('Égalité fausse', 'Calcule le membre de droite : tu ne retrouves pas ${{N}}$.')},
            vs(d='6..15!m(10)', q='7..40', r='1..{{eval:d-1}}', N='eval:d*q+r'),
            [EGALITE + ' : l\'égalité est juste et le reste ${{r}}$ est plus petit que le diviseur ${{d}}$.', 'C\'est l\'égalité de la division euclidienne de ${{N}}$ par ${{d}}$.'], H3, melanger=True)])


def corriger(m):
    faux = [(ev('q-%d' % m), 'Quotient recopié', 'Le reste était trop grand : le quotient doit augmenter.')]
    reste = [(ev('r+%d*d' % m), 'Reste recopié', 'Ce reste est plus grand que le diviseur ${{d}}$ : on peut encore enlever ${{d}}$.')]
    if m == 2:
        faux.append((ev('q-1'), 'Diviseur enlevé une seule fois', 'Le reste est encore plus grand que ${{d}}$ : on peut mettre ${{d}}$ une fois de plus.'))
        reste.append((ev('r+d'), 'Diviseur enlevé une seule fois', 'Ce reste est encore plus grand que ${{d}}$ : enlève ${{d}}$ une fois de plus.'))
    return pb('On a écrit l\'égalité juste ${{N}}=({{d}}\\times%s)+%s$, mais le reste est trop grand.\n\nL\'égalité de la division euclidienne de ${{N}}$ par ${{d}}$ est :\n\n$${{N}}=({{d}}\\times?)+?$$' % (ev('q-%d' % m), ev('r+%d*d' % m)),
              [('{{q}}', faux), ('{{r}}', reste)], vs(d='6..15!m(10)', q='8..40', r='0..{{eval:d-1}}', N='eval:d*q+r'),
              ['Dans $%s$, le diviseur ${{d}}$ tient encore %s.' % (ev('r+%d*d' % m), 'une fois' if m == 1 else 'deux fois'),
               'Le quotient augmente de $%d$ : il vaut ${{q}}$. Le reste vaut $%s-%s={{r}}$.' % (m, ev('r+%d*d' % m), ev('%d*d' % m)), EGALITE + ' et ${{r}}$ est plus petit que ${{d}}$.'],
              'Combien de fois le diviseur ${{d}}$ tient-il encore dans $%s$ ?' % ev('r+%d*d' % m))


modele('O3b-corriger-l-egalite', 'Corriger l\'égalité d\'une division euclidienne', 'Le reste écrit est trop grand.', [corriger(1), corriger(2)])


def par_quoi(juste, conditions, conclusion, a, b, r):
    M = {0: 'Compare le reste ${{r}}$ à chacun des deux nombres : il doit être plus petit que le diviseur.', 1: 'Compare le reste ${{r}}$ à ${{b}}$ : il doit être plus petit que le diviseur.',
         2: 'Le reste ${{r}}$ doit être plus petit que le diviseur : vérifie-le pour ${{a}}$ et pour ${{b}}$.', 3: 'Le reste ${{r}}$ est plus petit que l\'un au moins des deux nombres.'}
    noms = ['Premier nombre', 'Deuxième nombre', 'Les deux', 'Aucun']
    return qcm('${{N}}=({{a}}\\times{{b}})+{{r}}$\n\nC\'est l\'égalité de la division euclidienne de ${{N}}$ par :',
               ['${{a}}$ seulement', '${{b}}$ seulement', '${{a}}$, et aussi par ${{b}}$', 'ni ${{a}}$, ni ${{b}}$'], juste, {i: (noms[i], M[i]) for i in range(4) if i != juste},
               vs(a=a, b=b, r=r, N='eval:a*b+r'), ['Le reste doit être plus petit que le diviseur.', conclusion], 'Quel nombre peut être le diviseur ? Le reste doit être plus petit que lui.', conditions)


modele('O3c-par-quel-nombre', 'Trouver par quel nombre on a divisé', 'Une égalité, deux diviseurs possibles à tester.',
       [par_quoi(0, [], '${{r}}$ est plus petit que ${{a}}$, mais pas que ${{b}}$ : on a divisé par ${{a}}$.', '11..19', '5..8', '{{b}}..{{eval:a-1}}'),
        par_quoi(1, [], '${{r}}$ est plus petit que ${{b}}$, mais pas que ${{a}}$ : on a divisé par ${{b}}$.', '5..8', '11..19', '{{a}}..{{eval:b-1}}'),
        par_quoi(2, [], '${{r}}$ est plus petit que ${{a}}$ et que ${{b}}$ : l\'égalité convient pour les deux divisions.', '7..12', '13..19', '2..{{eval:a-1}}'),
        par_quoi(3, [], '${{r}}$ n\'est plus petit ni que ${{a}}$, ni que ${{b}}$ : ce n\'est l\'égalité d\'aucune des deux divisions.', '5..9', '10..14', '{{b}}..19')])

# --- Objectif 4 : retrouver le dividende ------------------------------------------------------------------------------------
T4 = 'Retrouver le nombre de départ d\'une division : cas %d'


def depart(enonce, oublie, hint, d, q):
    return pb(enonce, [('{{N}}', [(ev('d*q'), 'Reste oublié', oublie), (ev('d*q-r'), 'Reste soustrait', 'Le reste s\'ajoute : il fait partie du nombre de départ.'),
                                  (ev('d*(q+r)'), 'Reste ajouté trop tôt', 'Multiplie d\'abord, puis ajoute le reste.')])], vs(d=d, q=q, r='2..{{eval:d-1}}', N='eval:d*q+r'),
              ['On multiplie le diviseur par le quotient, puis on ajoute le reste.', '$({{d}}\\times{{q}})+{{r}}=%s+{{r}}={{N}}$' % ev('d*q')], hint, ['N <= 999'])


OUBLI = 'Tu as oublié d\'ajouter le reste.'
H4 = 'Écris l\'égalité de la division euclidienne : le diviseur, le quotient et le reste y sont, il manque le nombre divisé.'
modele('O4a-nombres-seuls', T4 % 1, 'Le diviseur, le quotient et le reste sont donnés.',
       [depart('On divise un nombre par ${{d}}$. Le quotient est ${{q}}$ et le reste est ${{r}}$.\n\nCe nombre est $?$.', OUBLI, H4, '6..15', '11..45'),
        depart('Dans une division euclidienne, le reste est ${{r}}$, le quotient est ${{q}}$ et le diviseur est ${{d}}$.\n\nLe dividende est $?$.', OUBLI, H4, '6..15', '11..45')])
modele('O4b-situation', T4 % 2, 'Retrouver une quantité de départ.',
       [depart('Léa range ses œufs dans des boîtes de ${{d}}$. Elle remplit ${{q}}$ boîtes et il lui reste ${{r}}$ œufs.\n\nAu départ, elle avait $?$ œufs.', 'Tu as oublié les œufs qui restent.', 'Combien d\'œufs y a-t-il dans les boîtes pleines ? Et en tout ?', '6|10|12', '7..30'),
        depart('Pour un tournoi, on forme ${{q}}$ équipes de ${{d}}$ joueurs. Il reste ${{r}}$ joueurs sans équipe.\n\nEn tout, $?$ joueurs sont venus.', 'Tu as oublié les joueurs sans équipe.', 'Combien de joueurs sont dans une équipe ? Et en tout ?', '5..11', '6..20'),
        depart('Tom partage ses cartes entre ${{d}}$ amis. Chacun reçoit ${{q}}$ cartes et il reste ${{r}}$ cartes.\n\nAvant le partage, Tom avait $?$ cartes.', 'Tu as oublié les cartes qui restent.', 'Combien de cartes les amis ont-ils reçues en tout ?', '4..9', '11..30')])
