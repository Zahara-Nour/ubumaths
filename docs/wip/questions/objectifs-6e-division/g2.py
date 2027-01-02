"""Écrit les 11 modèles neufs du groupe « Problèmes avec un reste » (objectifs 5 à 9).

Usage : python3 docs/wip/questions/objectifs-6e-division/g2.py scripts/questions/6e-objectifs-division-reste
"""
import sys

from division6e import EGALITE, EUCLIDIENNE, P_PB_EUCLIDIENNE, distinctes, ev, groupe, pb, qcm, vs

modele = groupe(sys.argv[1], EUCLIDIENNE, P_PB_EUCLIDIENNE)


def de(mot):
    return ('d\'' if mot[0] in 'aeiouéœ' else 'de ') + mot


ECHANGE = 'Tu as échangé le quotient et le reste.'
CAS = ['q', 'r', 'q+1', 'd-r']

# --- Objectif 5 : groupes complets et reste ------------------------------------------------------------------------------
T5 = 'Trouver un nombre de parts et ce qui reste : cas %d'


def parts(enonce, de_trop, manque, conclusion, hint, d, q):
    return pb(enonce, [('{{q}}', [(ev('q+1'), 'Une part de trop', de_trop), ('{{r}}', 'Quotient et reste échangés', ECHANGE)]),
                       ('{{r}}', [(ev('d-r'), 'Ce qui manque au lieu du reste', manque), ('{{q}}', 'Quotient et reste échangés', ECHANGE)])],
              vs(d=d, q=q, r='2..{{eval:d-1}}', N='eval:d*q+r'), ['On fait la division euclidienne de ${{N}}$ par ${{d}}$.', EGALITE + ', et ${{r}}$ est plus petit que ${{d}}$.', conclusion], hint, distinctes(*CAS))


modele('O5a-faire-des-groupes', T5 % 1, 'Former des groupes de taille connue.',
       [parts('Un fleuriste a ${{N}}$ roses. Il fait des bouquets de ${{d}}$ roses.\n\nIl peut faire $?$ bouquets complets et il lui reste $?$ roses.', 'Le dernier bouquet n\'est pas complet : ne le compte pas.', 'Tu as compté les roses qui manquent pour un bouquet de plus : on demande celles qui restent.',
              'Il peut faire ${{q}}$ bouquets complets et il lui reste ${{r}}$ roses.', 'Combien de fois ${{d}}$ roses tiennent-elles dans ${{N}}$ roses ?', '11..25!m(10)', '8..25'),
        parts('Une libraire range ${{N}}$ livres dans des cartons de ${{d}}$ livres.\n\nElle remplit $?$ cartons et il reste $?$ livres.', 'Le dernier carton n\'est pas plein : ne le compte pas.', 'Tu as compté les livres qui manquent pour un carton de plus : on demande ceux qui restent.',
              'Elle remplit ${{q}}$ cartons et il reste ${{r}}$ livres.', 'Combien de fois ${{d}}$ livres tiennent-ils dans ${{N}}$ livres ?', '12..35!m(10)', '6..20'),
        parts('On range ${{N}}$ photos dans un album. Chaque page reçoit ${{d}}$ photos.\n\nOn remplit $?$ pages et il reste $?$ photos.', 'La dernière page n\'est pas pleine : ne la compte pas.', 'Tu as compté les photos qui manquent pour une page de plus : on demande celles qui restent.',
              'On remplit ${{q}}$ pages et il reste ${{r}}$ photos.', 'Combien de fois ${{d}}$ photos tiennent-elles dans ${{N}}$ photos ?', '6..9', '12..40')], delay=90)
modele('O5b-partager', T5 % 2, 'Partager entre un nombre connu de personnes.',
       [parts('On distribue ${{N}}$ cartes à ${{d}}$ joueurs : chacun en reçoit autant, le plus possible.\n\nChaque joueur reçoit $?$ cartes et il reste $?$ cartes.', 'Il n\'y a pas assez de cartes pour en donner une de plus à chacun.', 'Tu as compté les cartes qui manquent pour en donner une de plus à chacun : on demande celles qui restent.',
              'Chaque joueur reçoit ${{q}}$ cartes et il reste ${{r}}$ cartes.', 'On partage ${{N}}$ cartes en ${{d}}$ parts égales : quelle opération donne une part ?', '4..9', '12..40'),
        parts('Un professeur partage ${{N}}$ feuilles entre ${{d}}$ élèves : chacun en reçoit autant, le plus possible.\n\nChaque élève reçoit $?$ feuilles et il reste $?$ feuilles.', 'Il n\'y a pas assez de feuilles pour en donner une de plus à chacun.', 'Tu as compté les feuilles qui manquent pour en donner une de plus à chacun : on demande celles qui restent.',
              'Chaque élève reçoit ${{q}}$ feuilles et il reste ${{r}}$ feuilles.', 'On partage ${{N}}$ feuilles en ${{d}}$ parts égales : quelle opération donne une part ?', '21..29', '4..20')], delay=90)

# --- Objectif 6 : tout faire tenir ------------------------------------------------------------------------------------------
T6 = 'Trouver combien il en faut pour que tout tienne : cas %d'
CONTEXTES = [
    ('${{N}}$ élèves partent en sortie. Un bus a ${{d}}$ places.\n\nPour emmener tous les élèves, il faut au minimum $?$ bus.', 'bus', 'élèves', 'Que deviennent les élèves qui ne sont pas dans les bus pleins ?', '40|45|48|52|55', '3..9'),
    ('On range ${{N}}$ œufs dans des boîtes de ${{d}}$.\n\nPour ranger tous les œufs, il faut au minimum $?$ boîtes.', 'boîtes', 'œufs', 'Que deviennent les œufs qui ne sont pas dans les boîtes pleines ?', '6|10|12', '8..25'),
    ('${{N}}$ invités vont s\'asseoir à des tables de ${{d}}$ places.\n\nPour que tous les invités soient assis, il faut au minimum $?$ tables.', 'tables', 'invités', 'Que deviennent les invités qui ne sont pas aux tables pleines ?', '6..9', '7..20')]


def tenir(ctx, reste):
    enonce, u, x, hint, d, q = ctx
    if reste:
        return pb(enonce, [(ev('q+1'), [('{{q}}', 'Le reste oublié', 'Il reste des %s : où vont-ils ?' % x), ('{{r}}', 'Reste donné', 'Tu as donné le nombre %s qui restent : on demande un nombre %s.' % (de(x), de(u)))])],
                  vs(d=d, q=q, r='2..{{eval:d-1}}', N='eval:d*q+r'), [EGALITE + ' : on remplit ${{q}}$ %s et il reste ${{r}}$ %s.' % (u, x), 'Pour ces ${{r}}$ %s, il faut compter un de plus : ${{q}}+1=%s$.' % (x, ev('q+1')), 'Il faut $%s$ %s.' % (ev('q+1'), u)], hint, distinctes('q', 'r', 'q+1'))
    return pb(enonce, [('{{q}}', [(ev('q+1'), 'Un de trop', 'La division tombe juste : il ne reste pas %s à placer.' % de(x)), (ev('q-1'), 'Un de moins', 'Vérifie avec une multiplication : tous les %s n\'ont pas de place.' % x)])],
              vs(d=d, q=q, N='eval:d*q'), ['${{N}}={{d}}\\times{{q}}$ : la division tombe juste, le reste est $0$.', 'Il ne reste pas %s à placer : il faut ${{q}}$ %s.' % (de(x), u)], hint)


modele('O6a-cas-1', T6 % 1, 'Il reste quelque chose à placer.', [tenir(c, True) for c in CONTEXTES], delay=90)
modele('O6b-cas-2', T6 % 2, 'La division tombe juste.', [tenir(c, False) for c in CONTEXTES], delay=90)

# --- Objectif 7 : ce qui manque ------------------------------------------------------------------------------------------------
PERLES = ('Zoé a ${{N}}$ perles. Elle fait des colliers de ${{d}}$ perles, le plus possible.', 'colliers', 'perles', 'un collier', 'Elle peut faire $?$ colliers complets.', 'Il lui reste alors $?$ perles.', 'il lui manque $?$ perles', '8..15', '6..20')
PHOTOS = ('Hugo a ${{N}}$ photos. Il remplit des pages de ${{d}}$ photos, le plus possible.', 'pages', 'photos', 'une page', 'Il peut remplir $?$ pages.', 'Il lui reste alors $?$ photos.', 'il lui manque $?$ photos', '6..9', '11..30')
JOUEURS = ('${{N}}$ enfants forment des équipes de ${{d}}$, le plus possible.', 'équipes', 'enfants', 'une équipe', 'Ils forment $?$ équipes complètes.', 'Il reste alors $?$ enfants sans équipe.', 'il manque $?$ enfants', '7..11', '6..15')
R7 = ('{{r}}', 'Reste donné', 'Tu as donné ce qui reste : on demande ce qui manque.')


def manque(c, guide):
    debut, u, x, un, l1, l2, l3, d, q = c
    fin = 'Pour faire %s de plus, %s.' % (un, l3) if un != 'une page' else 'Pour remplir une page de plus, %s.' % l3
    derniere = (ev('d-r'), [R7, ('{{d}}', 'Un groupe entier', 'Il en reste déjà ${{r}}$ : il n\'en manque pas ${{d}}$.'), (ev('q+1'), 'Nombre %s' % de(u), 'Tu as compté des %s : on demande un nombre %s.' % (u, de(x)))])
    cases = [derniere]
    if guide:
        cases = [('{{q}}', [(ev('q+1'), 'Un de trop', 'Le dernier groupe n\'est pas complet : ne le compte pas.')]), ('{{r}}', [(ev('d-r'), 'Ce qui manque', 'Tu as donné ce qui manque : on demande d\'abord ce qui reste.')]), derniere]
    return pb(debut + '\n\n' + (l1 + '\n\n' + l2 + '\n\n' if guide else '') + fin, cases, vs(d=d, q=q, r='2..{{eval:d-2}}', N='eval:d*q+r'),
              [EGALITE + ' : il y a ${{q}}$ %s et il reste ${{r}}$ %s.' % (u, x), 'Il en faut ${{d}}$ pour %s : il manque ${{d}}-{{r}}=%s$ %s.' % (un, ev('d-r'), x)],
              'Fais la division euclidienne de ${{N}}$ par ${{d}}$.' if guide else 'Cherche d\'abord ce qui reste quand on en fait le plus possible.', distinctes('d-r', 'r', 'd', 'q+1', 'q'))


T7 = 'Trouver ce qui manque pour un groupe de plus'
modele('O7a-question-directe', T7, 'Une seule question.', [manque(c, False) for c in (PERLES, PHOTOS, JOUEURS)], delay=90)
modele('O7b-en-trois-questions', T7 + ', étape par étape', 'Trois questions qui guident.', [manque(c, True) for c in (PERLES, PHOTOS, JOUEURS)], delay=120)

# --- Objectif 8 : durées ----------------------------------------------------------------------------------------------------------
T8 = 'Convertir une durée avec une division : cas %d'


def duree(petit, grand, d, faux, message, q, r, hint, rappel, nom, enonce=None):
    return pb(enonce or '$${{N}}~%s=?~%s~?~%s$$' % (petit, grand, petit), [('{{q}}', [(ev('floor(N/%d)' % faux), 'Mauvais diviseur', message)]), ('{{r}}', [(ev('mod(N,%d)' % faux), 'Mauvais diviseur', message), (ev('%d-r' % d), 'Ce qui manque', 'Tu as compté ce qui manque pour %s de plus : on demande ce qui reste.' % nom)])],
              vs(q=q, r=r, N='eval:%d*q+r' % d), ['%s : on divise ${{N}}$ par $%d$.' % (rappel, d), '${{N}}=(%d\\times{{q}})+{{r}}$' % d, 'Le quotient donne ${{q}}~%s$ et le reste ${{r}}~%s$.' % (grand, petit)], hint,
              distinctes('q', 'floor(N/%d)' % faux) + distinctes('r', 'mod(N,%d)' % faux, '%d-r' % d))


MIN, H, S, J, SEM, HE = '\\unit{min}', '\\unit{h}', '\\unit{s}', '\\text{jours}', '\\text{semaines}', '\\text{heures}'
Z = {'constraints': {'zeros': 'off'}}
modele('O8a-minutes-et-secondes', T8 % 1, 'Des minutes en heures et minutes, des secondes en minutes et secondes.',
       [duree(MIN, H, 60, 100, 'Une heure compte $60$ minutes, pas $100$.', '2..9', '5..55', 'Combien de fois $60$ minutes dans ${{N}}$ minutes ?', 'Une heure compte $60$ minutes', 'une heure'),
        duree(S, MIN, 60, 100, 'Une minute compte $60$ secondes, pas $100$.', '2..9', '5..55', 'Combien de fois $60$ secondes dans ${{N}}$ secondes ?', 'Une minute compte $60$ secondes', 'une minute')], consigne='Convertis.', options=Z)
modele('O8b-jours-et-semaines', T8 % 2, 'Des heures en jours et heures, des jours en semaines et jours.',
       [duree(HE, J, 24, 12, 'Un jour compte $24$ heures, pas $12$.', '2..9', '2..22', 'Combien de fois $24$ heures dans ${{N}}$ heures ?', 'Un jour compte $24$ heures', 'un jour', '${{N}}$ heures, c\'est $?$ jours et $?$ heures.'),
        duree(J, SEM, 7, 10, 'Une semaine compte $7$ jours, pas $10$.', '6..30', '2..5', 'Combien de fois $7$ jours dans ${{N}}$ jours ?', 'Une semaine compte $7$ jours', 'une semaine', '${{N}}$ jours, c\'est $?$ semaines et $?$ jours.')], consigne='Convertis.', options=Z)

# --- Objectif 9 : répétitions --------------------------------------------------------------------------------------------------------
JOURS = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche']


def nom(v, mots):
    t = mots[-1]
    for i in reversed(range(len(mots) - 1)):
        t = '{{if:%s==%d|%s|%s}}' % (v, i, mots[i], t)
    return t


J7 = lambda k: ev('mod(j+r+%d,7)' % k)  # noqa: E731
jour = qcm('Aujourd\'hui, c\'est %s. Dans ${{N}}$ jours, ce sera :' % nom('j', JOURS), JOURS, '{{k}}', {}, vs(j='0..6', N='30..150', q='eval:floor(N/7)', r='eval:mod(N,7)', k='eval:mod(j+r,7)'),
           ['Les jours reviennent toutes les semaines, c\'est-à-dire tous les $7$ jours.', '${{N}}=(7\\times{{q}})+{{r}}$', 'Après ${{q}}$ semaines, c\'est encore %s. Il reste ${{r}}$ jours à avancer : ce sera %s.' % (nom('j', JOURS), nom('k', JOURS))],
           'Tous les combien de jours retrouve-t-on le même jour de la semaine ?', ['r >= 2', 'r <= 5'])
jour['blanks'][0]['expectedErrors'] = [{'answer': '{{j}}', 'label': 'Même jour', 'message': 'Ce serait le même jour si le nombre de jours était un multiple de $7$ : regarde le reste.'},
                                       {'answer': J7(6), 'label': 'Un jour de moins', 'message': 'Compte bien : demain, c\'est dans $1$ jour.'}, {'answer': J7(1), 'label': 'Un jour de trop', 'message': 'Compte bien : demain, c\'est dans $1$ jour, pas aujourd\'hui.'}]
modele('O9a-jour-de-la-semaine', 'Trouver le jour de la semaine dans N jours', 'Un cycle de sept jours.', [jour], delay=90)
T9 = 'Trouver un élément lointain d\'un motif qui se répète : cas %d'
COLLIERS = [('Un collier répète toujours les mêmes perles, dans le même ordre : rouge, bleue, verte, jaune, rouge, bleue, verte, jaune…\n\nLa perle n° ${{N}}$ est :', ['rouge', 'bleue', 'verte', 'jaune'], 'perles'),
            ('Une guirlande répète toujours les mêmes lampes, dans le même ordre : blanche, rouge, verte, orange, bleue, blanche, rouge, verte, orange, bleue…\n\nLa lampe n° ${{N}}$ est :', ['blanche', 'rouge', 'verte', 'orange', 'bleue'], 'lampes')]
H9 = 'Combien de %s compte le motif qui se répète ? Combien de motifs entiers avant celle que tu cherches ?'


def motif(c, reste):
    enonce, mots, x = c
    n = len(mots)
    if reste:
        v = qcm(enonce, mots, '{{k}}', {}, vs(N='30..120', q='eval:floor(N/%d)' % n, r='eval:mod(N,%d)' % n, k='eval:r-1'),
                ['Le motif compte $%d$ %s : ${{N}}=(%d\\times{{q}})+{{r}}$.' % (n, x, n), 'Après ${{q}}$ motifs entiers, on avance encore de ${{r}}$ : on tombe sur la couleur n° ${{r}}$ du motif, %s.' % nom('k', mots)], H9 % x, ['r != 0'])
        v['blanks'][0]['expectedErrors'] = [{'answer': '{{r}}', 'label': 'Une place de trop', 'message': 'Quand le reste est $1$, c\'est la première couleur du motif.'}, {'answer': ev('mod(r+%d,%d)' % (n - 2, n)), 'label': 'Une place de moins', 'message': 'Recompte à partir de la première couleur : elle correspond au reste $1$.'}]
        return v
    return qcm(enonce, mots, n - 1, {0: ('Première couleur', 'Le reste est $0$ : le dernier motif est terminé, on n\'en commence pas un autre.'), n - 2: ('Avant-dernière couleur', 'Le reste est $0$ : c\'est la dernière couleur du motif.')}, vs(q='8..25', N='eval:%d*q' % n),
               ['Le motif compte $%d$ %s : ${{N}}=%d\\times{{q}}$, le reste est $0$.' % (n, x, n), 'Cette place termine le motif n° ${{q}}$ : c\'est la dernière couleur, %s.' % mots[-1]], H9 % x)


modele('O9b-cas-1', T9 % 1, 'Le reste n\'est pas nul.', [motif(c, True) for c in COLLIERS], delay=90)
modele('O9c-cas-2', T9 % 2, 'Le reste est nul : la dernière couleur du motif.', [motif(c, False) for c in COLLIERS], delay=90)
