"""Groupe « Boucle « répéter jusqu'à ce que » » (objectifs 16 à 19) : 6 modèles neufs.

Usage : python3 docs/wip/questions/objectifs-3e-racine-carree/g4.py scripts/questions/3e-objectifs-racine-carree-boucles
"""
import sys

from commun import ALGO, BOUCLE, case, err, ev, groupe, qcm, spec, var, variation

modele = groupe(sys.argv[1], BOUCLE)
P = '3-049'
MOINS = ('Un tour de moins', 'La condition n\'est pas encore vraie à ce moment : la boucle fait un tour de plus.')
PLUS = ('Un tour de trop', 'La boucle s\'arrête dès que la condition est vraie, et elle l\'était déjà au tour précédent.')
SEUIL = ('Nombre de la condition', 'C\'est le nombre de la condition : fais tourner la boucle et note la valeur de la variable.')


def boucle(avant, condition, dedans, apres):
    return '```scratch\n%s\nrépéter jusqu\'à ce que <%s>\n%s\nfin%s\n```' % ('\n'.join(avant), condition, '\n'.join(dedans), ''.join('\n' + x for x in apres))


# --- Objectif 16 : résultat --------------------------------------------------------------------------------------
T16 = 'Trouver le résultat d\'une boucle « répéter jusqu\'à ce que » : cas %d'
H16 = 'Note la valeur de chaque variable à la fin de chaque tour, et teste la condition avant d\'en commencer un autre.'
TEST = 'La condition est testée avant chaque tour.'
DIT = '\n\nÀ la fin, le programme dit $?$ au lecteur.'.replace(' au lecteur', '')


def resultat(prog, attendu, erreurs, variables, etapes, conditions=()):
    return variation('Voici un programme.\n\n' + prog + DIT, variables, [case(attendu, [err(*e) for e in erreurs])], [TEST] + etapes, H16, list(conditions))


modele('O16a-une-variable', T16 % 1, 'Une seule variable change dans la boucle.', P,
       [resultat(boucle(['mettre [x v] à ({{n}})'], '(x) > [{{s}}]', ['ajouter ({{p}}) à [x v]'], ['dire (x)']), ev('n+t*p'), [(ev('n+(t-1)*p'), *MOINS), (ev('n+(t+1)*p'), *PLUS), ('{{s}}', *SEUIL)],
                 [var('n', '1..9'), var('p', '4..9'), var('t', '3..5'), var('r', '1..3'), var('s', 'eval:n+(t-1)*p+r')],
                 ['Au bout de %s tours, $x=%s$ : la condition est encore fausse.' % (ev('t-1'), ev('n+(t-1)*p')), 'Au tour suivant, $x=%s$ et la boucle s\'arrête.' % ev('n+t*p')]),
        resultat(boucle(['mettre [x v] à ({{n}})'], '(x) < [{{s}}]', ['mettre [x v] à ((x) - ({{p}}))'], ['dire (x)']), ev('n-t*p'), [(ev('n-(t-1)*p'), *MOINS), (ev('n-(t+1)*p'), *PLUS), ('{{s}}', *SEUIL)],
                 [var('n', '50..70'), var('p', '4..9'), var('t', '3..5'), var('r', '1..3'), var('s', 'eval:n-(t-1)*p-r')],
                 ['Au bout de %s tours, $x=%s$ : la condition est encore fausse.' % (ev('t-1'), ev('n-(t-1)*p')), 'Au tour suivant, $x=%s$ et la boucle s\'arrête.' % ev('n-t*p')]),
        resultat(boucle(['mettre [x v] à ({{n}})'], '(x) > [{{s}}]', ['mettre [x v] à ((x) * ({{p}}))'], ['dire (x)']), ev('n*p^t'), [(ev('n*p^(t-1)'), *MOINS), (ev('n*p^(t+1)'), *PLUS), ('{{s}}', *SEUIL)],
                 [var('n', '2..5'), var('p', '2|3'), var('t', '3..4'), var('r', '1..5'), var('s', 'eval:n*p^(t-1)+r')],
                 ['Au bout de %s tours, $x=%s$ : la condition est encore fausse.' % (ev('t-1'), ev('n*p^(t-1)')), 'Au tour suivant, $x=%s$ et la boucle s\'arrête.' % ev('n*p^t')])],
       [{'n': 2, 'p': 5, 't': 3, 'r': 2}, {'n': 60, 'p': 7, 't': 4, 'r': 2}, {'n': 2, 'p': 3, 't': 3, 'r': 1}], options=ALGO, delay=90)
AUTRE = ('Autre variable', 'C\'est la valeur de l\'autre variable : regarde laquelle le programme dit à la fin.')
modele('O16b-deux-variables', T16 % 2, 'Deux variables changent dans la boucle.', P,
       [resultat(boucle(['mettre [a v] à ({{n}})', 'mettre [b v] à (0)'], '(a) > [{{s}}]', ['ajouter ({{p}}) à [a v]', 'ajouter (a) à [b v]'], ['dire (b)']), ev('3*n+6*p'), [(ev('2*n+3*p'), *MOINS), (ev('n+3*p'), *AUTRE), (ev('3*n+3*p'), 'Ancienne valeur', 'À chaque tour, la première variable change d\'abord, et c\'est sa nouvelle valeur qui est ajoutée.')],
                 [var('n', '1..6'), var('p', '3..6'), var('r', '0..2'), var('s', 'eval:n+2*p+r')],
                 ['Tour 1 : $a=%s$, puis $b=%s$' % (ev('n+p'), ev('n+p')), 'Tour 2 : $a=%s$, puis $b=%s$' % (ev('n+2*p'), ev('2*n+3*p')), 'Tour 3 : $a=%s$, puis $b=%s$. La boucle s\'arrête.' % (ev('n+3*p'), ev('3*n+6*p'))]),
        resultat(boucle(['mettre [x v] à ({{n}})', 'mettre [y v] à ({{c}})'], '(x) > [{{s}}]', ['mettre [x v] à ((x) * (2))', 'ajouter ({{p}}) à [y v]'], ['dire (y)']), ev('c+t*p'), [(ev('c+(t-1)*p'), *MOINS), (ev('c+(t+1)*p'), *PLUS), (ev('n*2^t'), *AUTRE)],
                 [var('n', '2..5'), var('c', '5..15'), var('p', '3..9'), var('t', '3..4'), var('r', '1..5'), var('s', 'eval:n*2^(t-1)+r')],
                 ['Au bout de %s tours, $x=%s$ : la condition est encore fausse.' % (ev('t-1'), ev('n*2^(t-1)')), 'Au tour suivant, $x=%s$ et la boucle s\'arrête.' % ev('n*2^t'), '$y$ a augmenté ${{t}}$ fois de ${{p}}$ : $y={{c}}+{{t}}\\times{{p}}=%s$' % ev('c+t*p')],
                 ['abs(n*2^t-c-t*p) > p'])],
       [{'n': 2, 'p': 4, 'r': 1}, {'n': 3, 'c': 5, 'p': 4, 't': 3, 'r': 2}], options=ALGO, delay=120)

# --- Objectif 17 : nombre de tours -------------------------------------------------------------------------------
FOIS = '\n\nLes instructions de la boucle sont exécutées $?$ fois.'
VALEUR = ('Valeur de la variable', 'C\'est la valeur de la variable à la fin : on demande le nombre de tours.')


def tours(prog, final, variables, signe):
    return variation('Voici un programme.\n\n' + prog + FOIS, variables, [case('{{t}}', [err(ev('t-1'), *MOINS), err(ev('t+1'), *PLUS), err(ev(final), *VALEUR)])],
                     [TEST, 'Au bout de %s tours, $x=%s$ : la condition est encore fausse.' % (ev('t-1'), ev(final.replace('t*p', '(t-1)*p'))), 'Au bout de ${{t}}$ tours, $x=%s$ : la condition est vraie et la boucle s\'arrête.' % ev(final)],
                     'Écris la valeur de la variable après chaque tour, et compte les tours jusqu\'à ce que la condition soit vraie.', ['abs(%s-t) > 1' % final])


modele('O17a-nombre-de-tours', 'Compter les tours d\'une boucle « répéter jusqu\'à ce que »', 'La boucle ajoute ou retire toujours le même nombre.', P,
       [tours(boucle(['mettre [x v] à ({{n}})'], '(x) > [{{s}}]', ['ajouter ({{p}}) à [x v]'], []), 'n+t*p', [var('n', '0..9'), var('p', '4..9'), var('t', '3..7'), var('r', '0..3'), var('s', 'eval:n+(t-1)*p+r')], '+'),
        tours(boucle(['mettre [x v] à ({{n}})'], '(x) < [{{s}}]', ['mettre [x v] à ((x) - ({{p}}))'], []), 'n-t*p', [var('n', '75..95'), var('p', '4..9'), var('t', '3..7'), var('r', '0..3'), var('s', 'eval:n-(t-1)*p-r')], '-')],
       [[{'n': 2, 'p': 5, 't': 4, 'r': 2}, {'n': 2, 'p': 5, 't': 4, 'r': 0}], {'n': 80, 'p': 7, 't': 5, 'r': 2}], options=ALGO, delay=90)

# --- Objectif 18 : condition d'arrêt -----------------------------------------------------------------------------
H18 = 'La boucle s\'arrête quand la condition devient vraie : que doit-on avoir obtenu à ce moment ?'


def condition(enonce, grandeur, temps, depart, sens, variables, conditions):
    bon, faux = ('>', '<') if sens == '+' else ('<', '>')
    action = 'ajouter ({{p}}) à [%s v]' % grandeur if sens == '+' else 'mettre [%s v] à ((%s) - ({{p}}))' % (grandeur, grandeur)
    prog = boucle(['mettre [%s v] à ({{d}})' % grandeur, 'mettre [%s v] à (0)' % temps], '', [action, 'ajouter (1) à [%s v]' % temps], ['dire (%s)' % temps])
    return qcm(enonce + '\n\n' + prog + '\n\nQuelle condition écrire après « répéter jusqu\'à ce que » ?', ['**%s** $%s{{s}}$' % (grandeur, bon), '**%s** $%s{{s}}$' % (grandeur, faux), '**%s** $={{s}}$' % grandeur, '**%s** $%s{{s}}$' % (temps, bon)], 0,
               {1: ('Condition contraire', 'Cette condition est vraie dès le départ : la boucle ne ferait aucun tour.'), 2: ('Égalité jamais atteinte', 'La variable saute ce nombre sans jamais le prendre : la boucle ne s\'arrêterait pas.'), 3: ('Mauvaise variable', 'Cette variable compte le temps : ce n\'est pas elle qu\'on compare à ce nombre.')},
               variables, ['La boucle doit s\'arrêter dès que la variable **%s** est plus %s que ${{s}}$' % (grandeur, 'grande' if sens == '+' else 'petite')], H18, conditions, melanger=True)


modele('O18a-condition-d-arret', 'Choisir la condition d\'arrêt d\'une boucle dans une situation', 'Épargne ou population, quatre conditions.', P,
       [condition('Léo a ${{d}}$ euros et ajoute ${{p}}$ euros chaque mois. Ce programme doit dire au bout de combien de mois il aura plus de ${{s}}$ euros.', 'somme', 'mois', '', '+', [var('d', '20|30|40|50'), var('p', '15|25|30|35'), var('s', '200|300|400')], ['mod(s-d,p) != 0']),
        condition('Un village de ${{d}}$ habitants en perd ${{p}}$ chaque année. Ce programme doit dire au bout de combien d\'années il aura moins de ${{s}}$ habitants.', 'habitants', 'années', '', '-', [var('d', '800|850|900'), var('p', '15|25|30|35'), var('s', '500|600|700')], ['mod(d-s,p) != 0'])],
       [{'d': 50, 'p': 35, 's': 200}, {'d': 800, 'p': 35, 's': 600}], options=ALGO, delay=60)

# --- Objectif 19 : écrire un programme ---------------------------------------------------------------------------
T19 = 'Écrire un programme avec une boucle « répéter jusqu\'à » : cas %d'
REP = 'répéter jusqu’à'


def ecrire(enonce, prog, essais, variables, etapes, hint, conditions=None):
    return variation(enonce + '\n\n```calcul\nniveau: 3e\nattendu: %s\nessais: %s\n```' % (prog, essais), variables, [], etapes, hint, conditions)


def sp(vi, jeu, cas):
    return [spec(n, vi, [p], 'correct' if ok else 'incorrect', jeu) for n, p, ok in cas]


A = 'mettre x à nombre ; ' + REP + ' x %s %s [ %s ] ; afficher x'
modele('O19a-valeur-atteinte', T19 % 1, 'Afficher la valeur atteinte.', P,
       [ecrire('Le nombre choisi est la somme, en euros, dans la tirelire de Léa. Chaque semaine, elle y ajoute ${{p}}$ euros.\n\nÉcris un programme qui affiche la première somme strictement plus grande que ${{s}}$ euros.', A % ('>', '{{s}}', 'ajouter {{p}} à x'), '0 ; 5 ; 17 ; %s ; %s' % (ev('s-p'), ev('s+3')), [var('p', '4..9'), var('s', '50|60|80|100')],
               ['Une variable **x** vaut d\'abord le nombre choisi.', 'On répète : ajouter ${{p}}$ à **x**, jusqu\'à ce que **x** soit plus grand que ${{s}}$', 'Après la boucle, on affiche **x**'], 'Il faut une variable qui part du nombre choisi. Quand la boucle doit-elle s\'arrêter ?'),
        ecrire('On triple le nombre choisi, puis on triple le résultat, et ainsi de suite.\n\nÉcris un programme qui affiche le premier résultat strictement plus grand que ${{s}}$ (ou le nombre choisi, s\'il l\'est déjà).', A % ('>', '{{s}}', 'mettre x à x × 3'), '1 ; 2 ; 5 ; {{s}} ; %s' % ev('s+3'), [var('s', '60|90|100|150|200')],
               ['Une variable **x** vaut d\'abord le nombre choisi.', 'On répète : mettre **x** à **x** $\\times3$, jusqu\'à ce que **x** soit plus grand que ${{s}}$', 'Après la boucle, on affiche **x**'], 'Il faut une variable qui part du nombre choisi. Quand la boucle doit-elle s\'arrêter ?')],
       [{'p': 7, 's': 60}, {'s': 90}],
       sp(0, {'p': 7, 's': 60}, [('référence', A % ('>', 60, 'ajouter 7 à x'), True), ('supérieur ou égal', A % ('≥', 60, 'ajouter 7 à x'), False), ('condition contraire', A % ('<', 60, 'ajouter 7 à x'), False), ('sans boucle', 'afficher nombre + 7', False)])
       + sp(1, {'s': 90}, [('référence', A % ('>', 90, 'mettre x à x × 3'), True), ('supérieur ou égal', A % ('≥', 90, 'mettre x à x × 3'), False), ('ajoute 3', A % ('>', 90, 'ajouter 3 à x'), False)]), options=ALGO, delay=300)
C = 'mettre x à nombre ; mettre compteur à 0 ; ' + REP + ' x %s %s [ %s ; ajouter 1 à compteur ] ; afficher %s'
HC = 'Il faut deux variables : une pour la quantité, qui part du nombre choisi, et une pour compter les tours.'
modele('O19b-compter-les-tours', T19 % 2, 'Compter les tours avec une variable de plus.', P,
       [ecrire('Le nombre choisi est la quantité d\'eau, en litres, dans une cuve. Chaque jour, on en retire ${{r}}$ litres.\n\nÉcris un programme qui affiche au bout de combien de jours il reste strictement moins de ${{s}}$ litres.', C % ('<', '{{s}}', 'mettre x à x − {{r}}', 'compteur'), '{{eval:s-1}} ; {{s}} ; {{eval:s+2*r}} ; 75 ; 100', [var('r', '4..9'), var('s', '10|20|30')],
               ['**x** vaut d\'abord le nombre choisi, et **compteur** vaut $0$', 'On répète : retirer ${{r}}$ à **x** et ajouter $1$ à **compteur**, jusqu\'à ce que **x** soit plus petit que ${{s}}$', 'Après la boucle, on affiche **compteur**'], HC),
        ecrire('Le nombre choisi est la taille d\'une plante, en centimètres. Elle grandit de ${{r}}$ centimètres par semaine.\n\nÉcris un programme qui affiche au bout de combien de semaines elle mesure strictement plus de ${{s}}$ centimètres.', C % ('>', '{{s}}', 'ajouter {{r}} à x', 'compteur'), '0 ; 12 ; 25 ; %s ; %s' % (ev('s-r'), ev('s+3')), [var('r', '3..8'), var('s', '40|50|60|80')],
               ['**x** vaut d\'abord le nombre choisi, et **compteur** vaut $0$', 'On répète : ajouter ${{r}}$ à **x** et ajouter $1$ à **compteur**, jusqu\'à ce que **x** soit plus grand que ${{s}}$', 'Après la boucle, on affiche **compteur**'], HC)],
       [{'r': 7, 's': 20}, {'r': 6, 's': 50}],
       sp(0, {'r': 7, 's': 20}, [('référence', C % ('<', 20, 'mettre x à x − 7', 'compteur'), True), ('inférieur ou égal', C % ('≤', 20, 'mettre x à x − 7', 'compteur'), False), ('affiche la quantité', C % ('<', 20, 'mettre x à x − 7', 'x'), False)])
       + sp(1, {'r': 6, 's': 50}, [('référence', C % ('>', 50, 'ajouter 6 à x', 'compteur'), True), ('supérieur ou égal', C % ('≥', 50, 'ajouter 6 à x', 'compteur'), False), ('affiche la taille', C % ('>', 50, 'ajouter 6 à x', 'x'), False)]), options=ALGO, delay=300)
