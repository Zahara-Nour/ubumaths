"""Écrit les modèles neufs des objectifs 18 à 22 (« Variables aléatoires et lois ») de « Quantifier le hasard », 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-quantifier-le-hasard-progress.md.

- Objectif 18 : une seule réponse, l'ensemble des valeurs (`answerKind: intervalles`) ; l'énoncé ne dit pas combien.
- Objectif 19 : mêmes quatre choix, dans le même ordre, pour les deux modèles « phrase vers notation ».
- Objectif 21 : même énoncé, même tableau de cinq valeurs dans les trois modèles.

Usage : python3 docs/wip/questions/objectifs-hasard-variables.py scripts/questions/1spe-objectifs-hasard-variables
"""
import sys

from objectifs_hasard_commun import FORME, case, dossier, err, var, variation

VA = 'Probabilités > Variables aléatoires'
LOI = VA + ' > loi d\'une variable aléatoire'
ecrire = dossier(sys.argv[1])

# --- Objectif 18 : valeurs possibles ------------------------------------------------------------
ENSEMBLE = 'Écris un ensemble entre accolades.\n\nL\'ensemble des valeurs possibles de $G$ est $?$.'


def ensemble(*valeurs):
    return '\\{ %s \\}' % ' ; '.join('{{eval:%s}}' % v for v in valeurs)


ecrire('O18a-valeurs-mise-a-retirer', 'Valeurs possibles d\'une variable aléatoire : cas 1', 'Gain dont il faut retirer la mise.',
       VA, '1SPE-354',
       [variation(
           'À un jeu, on mise ${{m}}~\\unit{€}$ puis on tire une boule dans une urne. Une boule rouge rapporte '
           '${{a}}~\\unit{€}$, une boule verte rapporte ${{b}}~\\unit{€}$ et une boule noire ne rapporte rien. On note $G$ le '
           'gain algébrique du joueur en euros, mise déduite.\n\n' + ENSEMBLE,
           [var('m', '2..5'), var('b', '3..9'), var('a', '10..20')],
           [case(ensemble('-m', 'b-m', 'a-m'), [
               err(ensemble('0', 'b', 'a'), 'Mise oubliée', 'Tu as oublié de retirer la mise, payée à chaque partie.'),
               err(ensemble('b-m', 'a-m'), 'Perte oubliée', 'Avec une boule noire, le joueur perd sa mise : c\'est aussi un gain, négatif.'),
               err(ensemble('0', 'b-m', 'a-m'), 'Zéro au lieu de la perte',
                   'Avec une boule noire, le joueur ne reçoit rien, mais il a payé sa mise.')], answerKind='intervalles')],
           ['Rouge : ${{a}}-{{m}}={{eval:a-m}}$. Verte : ${{b}}-{{m}}={{eval:b-m}}$. Noire : $0-{{m}}=-{{m}}$.',
            'Les valeurs possibles sont $%s$.' % ensemble('-m', 'b-m', 'a-m')],
           'Pour chaque couleur, calcule ce que le joueur reçoit, moins ce qu\'il a payé.', ['b != m'])],
       [{'m': 3, 'b': 5, 'a': 12}], delay=60)

ecrire('O18b-valeurs-gain-cumule', 'Valeurs possibles d\'une variable aléatoire : cas 2', 'Gain cumulé sur deux épreuves.',
       VA, '1SPE-354',
       [variation(
           'On fait tourner deux fois une roue. À chaque tour, on gagne ${{a}}$ points ou on perd ${{b}}$ points. On note $G$ '
           'le total des points obtenus.\n\n' + ENSEMBLE,
           [var('a', '3..9'), var('b', '2..6')],
           [case(ensemble('-2*b', 'a-b', '2*a'), [
               err(ensemble('-b', 'a'), 'Un seul tour', 'Ce sont les valeurs pour un seul tour : la roue tourne deux fois.'),
               err(ensemble('-2*b', '2*a'), 'Résultats différents oubliés', 'On peut aussi gagner à un tour et perdre à l\'autre.')],
                 answerKind='intervalles')],
           ['Deux gains : $2\\times{{a}}={{eval:2*a}}$. Un gain et une perte : ${{a}}-{{b}}={{eval:a-b}}$. Deux pertes : '
            '$-2\\times{{b}}={{eval:-2*b}}$.', 'Les valeurs possibles sont $%s$.' % ensemble('-2*b', 'a-b', '2*a')],
           'Fais la liste des résultats des deux tours, puis le total de chacun.', ['a != b']),
        variation(
           'On fait tourner deux fois une roue. À chaque tour, elle s\'arrête sur $0$, ${{a}}$ ou ${{b}}$ points. On note $G$ le '
           'total des points obtenus.\n\n' + ENSEMBLE,
           [var('a', '1..4'), var('b', '5..9')],
           [case(ensemble('0', 'a', '2*a', 'b', 'a+b', '2*b'), [
               err(ensemble('0', 'a', 'b'), 'Un seul tour', 'Ce sont les valeurs pour un seul tour : la roue tourne deux fois.'),
               err(ensemble('0', '2*a', '2*b'), 'Résultats différents oubliés',
                   'Les deux tours peuvent donner des résultats différents.')], answerKind='intervalles')],
           ['On fait le tableau des totaux.\n\n| $+$ | $0$ | ${{a}}$ | ${{b}}$ |\n|---|---|---|---|\n'
            '| $0$ | $0$ | ${{a}}$ | ${{b}}$ |\n| ${{a}}$ | ${{a}}$ | ${{eval:2*a}}$ | ${{eval:a+b}}$ |\n'
            '| ${{b}}$ | ${{b}}$ | ${{eval:a+b}}$ | ${{eval:2*b}}$ |',
            'Les valeurs possibles sont $%s$.' % ensemble('0', 'a', '2*a', 'b', 'a+b', '2*b')],
           'Fais un tableau : premier tour en ligne, second tour en colonne.', ['b != 2*a'])],
       [{'a': 5, 'b': 2}, {'a': 2, 'b': 5}], level=2, delay=90)

# --- Objectif 19 : phrase et notation -----------------------------------------------------------
SIGNES = ['\\geqslant', '>', '\\leqslant', '<']
CONTEXTES = [('Une boulangerie note $X$ le nombre de clients entrés en une heure. L\'évènement « %s ${{a}}$ clients sont entrés »',
              'clients'),
             ('On note $X$ le nombre de messages reçus par une classe en une journée. L\'évènement « %s ${{a}}$ messages ont été '
              'reçus »', 'messages')]
SENS = ['Relis la phrase : ce signe désigne les valeurs plus grandes.', 'Relis la phrase : ce signe désigne les valeurs plus petites.']


def message19(choisi, bon):
    if choisi // 2 != bon // 2:
        return SENS[choisi // 2]
    return ('Ce signe compte aussi le nombre de la phrase : ici, il n\'est pas compris.' if choisi % 2 == 0
            else 'Ce signe ne compte pas le nombre de la phrase : ici, il est compris.')


def vers_notation(nom, cas, description, cas_phrases):
    vs = []
    for (texte, _), (mot, bon) in zip(CONTEXTES, cas_phrases):
        vs.append(variation(
            texte % (mot[0].lower() + mot[1:]) + ' s\'écrit :\n\n```choix\n%s```' % ''.join('- $\\{X%s {{a}}\\}$\n' % s for s in SIGNES),
            [var('a', '5..30')],
            [case(bon, [err(i, 'Signe ' + ['≥', '>', '≤', '<'][i], message19(i, bon)) for i in range(4) if i != bon])],
            ['« %s ${{a}}$ » : %s. L\'évènement s\'écrit $\\{X%s {{a}}\\}$.'
             % (mot, ['${{a}}$ ou plus, ${{a}}$ compris', 'strictement plus de ${{a}}$', '${{a}}$ ou moins, ${{a}}$ compris',
                      'strictement moins de ${{a}}$'][bon], SIGNES[bon])],
            'Le nombre de la phrase est-il compris ou non ?'))
    ecrire(nom, 'De la phrase à la notation : cas %d' % cas, description, LOI, '1SPE-429', vs, [{'a': 12}, {'a': 12}], delay=30)


vers_notation('O19a-phrase-vers-notation-1', 1, '« Au moins », « au plus ».', [('Au moins', 0), ('Au plus', 2)])
vers_notation('O19b-phrase-vers-notation-2', 2, '« Plus de », « moins de ».', [('Plus de', 1), ('Moins de', 3)])

PHRASES = ['au moins ${{a}}$ %s', 'plus de ${{a}}$ %s', 'au plus ${{a}}$ %s', 'moins de ${{a}}$ %s']


def vers_phrase(debut, mot, bon):
    return variation(
        debut + '\n\n```choix\n%s```' % ''.join('- %s\n' % (p % mot) for p in PHRASES), [var('a', '5..30')],
        [case(bon, [err(i, ['Au moins', 'Plus de', 'Au plus', 'Moins de'][i],
                        'Relis le signe : il désigne des valeurs plus %s.' % ('petites' if bon >= 2 else 'grandes')
                        if i // 2 != bon // 2 else
                        ('Avec ce signe, le nombre lui-même n\'est pas compris.' if i % 2 == 0
                         else 'Avec ce signe, le nombre lui-même est compris.')) for i in range(4) if i != bon])],
        ['$X%s {{a}}$ veut dire « %s ».' % (SIGNES[bon], PHRASES[bon] % mot)],
        'La valeur ${{a}}$ est-elle comprise ?')


ecrire('O19c-notation-vers-phrase', 'De la notation à la phrase', '{X ≤ a}, P(X > a) à dire en mots.', LOI, '1SPE-430',
       [vers_phrase('Une boulangerie note $X$ le nombre de clients entrés en une heure. L\'évènement $\\{X\\leqslant {{a}}\\}$ '
                    'veut dire qu\'il est entré :', 'clients', 2),
        vers_phrase('On note $X$ le nombre de messages reçus par une classe en une journée. $P(X>{{a}})$ est la probabilité '
                    'que la classe ait reçu :', 'messages', 1)], [{'a': 12}, {'a': 12}], delay=30)

# --- Objectif 20 : déterminer une loi -----------------------------------------------------------
ORDRE = 'Range les valeurs de G dans l\'ordre croissant.'
MISE = 'Tu as oublié de retirer la mise.'
ecrire('O20a-loi-gain-apres-mise', 'Donner la loi d\'une variable aléatoire : cas 1', 'Gain après une mise.', LOI, '1SPE-355',
       [variation(
           'Une urne contient $20$ boules : ${{r}}$ rouges, ${{v}}$ vertes et des noires. On mise ${{m}}~\\unit{€}$, puis on tire '
           'une boule au hasard. Une rouge rapporte ${{a}}~\\unit{€}$, une verte ${{b}}~\\unit{€}$, une noire ne rapporte rien. '
           'On note $G$ le gain algébrique en euros, mise déduite.\n\nComplète la loi de $G$, valeurs dans l\'ordre croissant. '
           + FORME + '\n\n| $g$ | $?$ | $?$ | $?$ |\n|---|---|---|---|\n| $P(G=g)$ | $?$ | $?$ | $?$ |',
           [var('r', '2..4'), var('v', '5..8'), var('m', '2..5'), var('b', '6..9'), var('a', '10..20')],
           [case('{{eval:-m}}', [err('0', 'Mise oubliée', 'Avec une boule noire, le joueur a quand même perdu sa mise.'),
                                 err('{{m}}', 'Signe', 'Perdre sa mise donne un gain négatif.'),
                                 err('{{eval:a-m}}', 'Ordre décroissant', ORDRE)]),
            case('{{eval:b-m}}', [err('{{b}}', 'Mise oubliée', MISE), err('{{eval:a-m}}', 'Ordre', ORDRE)]),
            case('{{eval:a-m}}', [err('{{a}}', 'Mise oubliée', MISE), err('{{eval:-m}}', 'Ordre décroissant', ORDRE)]),
            case('{{eval:(20-r-v)/20}}', [err('{{eval:r/20}}', 'Boules rouges', 'C\'est la probabilité de tirer une boule rouge.'),
                                          err('{{eval:1/3}}', 'Couleurs équiprobables',
                                              'Les trois couleurs n\'ont pas la même probabilité : compte les boules.')]),
            case('{{eval:v/20}}', [err('{{eval:1/3}}', 'Couleurs équiprobables',
                                       'Les trois couleurs n\'ont pas la même probabilité : compte les boules.')]),
            case('{{eval:r/20}}', [err('{{eval:(20-r-v)/20}}', 'Boules noires', 'C\'est la probabilité de tirer une boule noire.'),
                                   err('{{eval:1/3}}', 'Couleurs équiprobables',
                                       'Les trois couleurs n\'ont pas la même probabilité : compte les boules.')])],
           ['Noire : $0-{{m}}=-{{m}}$. Verte : ${{b}}-{{m}}={{eval:b-m}}$. Rouge : ${{a}}-{{m}}={{eval:a-m}}$.',
            'Il y a $20-{{r}}-{{v}}={{eval:20-r-v}}$ boules noires.\n\n| $g$ | $-{{m}}$ | ${{eval:b-m}}$ | ${{eval:a-m}}$ |\n'
            '|---|---|---|---|\n| $P(G=g)$ | ${{eval:(20-r-v)/20}}$ | ${{eval:v/20}}$ | ${{eval:r/20}}$ |'],
           'Commence par le gain de chaque couleur, mise déduite, puis compte les boules.')],
       [{'r': 3, 'v': 6, 'm': 2, 'b': 7, 'a': 15}], level=2, delay=150)

ecrire('O20b-loi-nombre-de-succes', 'Donner la loi d\'une variable aléatoire : cas 2', 'Nombre de succès en deux épreuves.',
       LOI, '1SPE-355',
       [variation(
           'Un joueur réussit chaque lancer franc avec la probabilité ${{eval:a/10;d}}$. Il en tire deux, de façon indépendante. '
           'On note $X$ le nombre de lancers réussis.\n\nComplète la loi de $X$. ' + FORME
           + '\n\n| $x$ | $0$ | $1$ | $2$ |\n|---|---|---|---|\n| $P(X=x)$ | $?$ | $?$ | $?$ |', [var('a', '1..9')],
           [case('{{eval:(10-a)*(10-a)/100}}', [
               err('{{eval:(10-a)/10}}', 'Un seul lancer', 'Il doit rater les deux lancers, pas un seul.'),
               err('{{eval:a*a/100}}', 'Succès et échec échangés', 'C\'est la probabilité de réussir les deux lancers.')]),
            case('{{eval:2*a*(10-a)/100}}', [
                err('{{eval:a*(10-a)/100}}', 'Un seul ordre', 'La réussite peut arriver au premier ou au second lancer.'),
                err('{{eval:a/10}}', 'Un seul lancer', 'Il y a deux lancers : un réussi et un raté.')]),
            case('{{eval:a*a/100}}', [
                err('{{eval:2*a/10}}', 'Somme', 'Tu as additionné : pour deux réussites de suite, on multiplie.'),
                err('{{eval:(10-a)*(10-a)/100}}', 'Succès et échec échangés', 'C\'est la probabilité de rater les deux lancers.')])],
           ['$P(X=0)={{eval:(10-a)/10;d}}\\times{{eval:(10-a)/10;d}}={{eval:(10-a)*(10-a)/100;d}}$ et '
            '$P(X=2)={{eval:a/10;d}}\\times{{eval:a/10;d}}={{eval:a*a/100;d}}$.',
            'Deux chemins donnent un seul succès : $P(X=1)=2\\times{{eval:a/10;d}}\\times{{eval:(10-a)/10;d}}='
            '{{eval:2*a*(10-a)/100;d}}$. La somme des trois vaut bien $1$.'],
           'Dessine l\'arbre des deux lancers et compte les réussites de chaque chemin.', ['a != 5'])],
       [{'a': 3}], level=2, delay=120)

COUPLE = 'Compte les couples de résultats : les deux dés sont distincts, un couple retourné est une autre issue.'
EQUI = 'Les valeurs de X n\'ont pas toutes la même probabilité : compte les cases du tableau.'


def deux_des(definition, valeurs, tableau, effectifs, demi):
    cases = [case('{{eval:%d/16}}' % n, [err(a, l, m) for a, l, m in
                                         ([('{{eval:1/4}}', 'Valeurs équiprobables', EQUI)] if 4 not in (n, k) else [])
                                         + ([('{{eval:%d/16}}' % k, 'Couples comptés une seule fois', COUPLE)]
                                            if k != n else [('{{eval:2/5}}', 'Couples comptés une seule fois', COUPLE)])])
             for n, k in zip(effectifs, demi)]
    return variation(
        'On lance deux dés équilibrés à quatre faces, numérotées de $1$ à $4$. On note $X$ %s.\n\nComplète la loi de $X$. %s\n\n'
        '| $x$ | %s |\n|---|---|---|---|---|\n| $P(X=x)$ | $?$ | $?$ | $?$ | $?$ |'
        % (definition, FORME, ' | '.join('$%d$' % v for v in valeurs)), [], cases,
        ['Les $16$ cases du tableau sont équiprobables.\n\n| | $1$ | $2$ | $3$ | $4$ |\n|---|---|---|---|---|\n' + '\n'.join(
            '| $%d$ | %s |' % (i + 1, ' | '.join('$%d$' % x for x in ligne)) for i, ligne in enumerate(tableau)),
         'On compte les cases : ' + ' ; '.join('$%d$ fois la valeur $%d$' % (n, v) for n, v in zip(effectifs, valeurs)) + '.'],
        'Fais un tableau à double entrée et compte les cases où chaque valeur apparaît.')


ecrire('O20c-loi-deux-des', 'Donner la loi d\'une variable aléatoire : cas 3', 'Plusieurs issues donnent la même valeur.', LOI,
       '1SPE-355',
       [deux_des('le plus grand des deux numéros obtenus (ou leur valeur commune)', [1, 2, 3, 4],
                 [[max(i, j) for j in range(1, 5)] for i in range(1, 5)], [1, 3, 5, 7], [1, 2, 3, 4]),
        deux_des('l\'écart entre les deux numéros obtenus (le plus grand moins le plus petit)', [0, 1, 2, 3],
                 [[abs(i - j) for j in range(1, 5)] for i in range(1, 5)], [4, 6, 4, 2], [4, 3, 2, 1])],
       [{}, {}], level=3, delay=150)

# --- Objectif 21 : lire la loi ------------------------------------------------------------------
X21 = ['u', 'u+s', 'u+s+t', 'u+s+t+w', 'u+s+t+w+z']
P21 = ['a', 'b', 'c', 'd', 'f']
T21 = ('La loi d\'une variable aléatoire $X$ est donnée dans le tableau.\n\n| $x$ | %s |\n|---|---|---|---|---|---|\n'
       '| $P(X=x)$ | %s |\n\n%s' % (' | '.join('${{eval:%s}}$' % x for x in X21),
                                    ' | '.join('${{eval:%s/20;d}}$' % p for p in P21), FORME))
V21 = [var('u', '-4..1'), var('s', '1..3'), var('t', '1..3'), var('w', '1..3'), var('z', '1..3'), var('a', '1..6'), var('b', '1..6'),
       var('c', '1..6'), var('d', '1..6'), var('f', 'eval:20-a-b-c-d')]
TIRAGE21 = {'u': -2, 's': 1, 't': 2, 'w': 1, 'z': 3, 'a': 2, 'b': 5, 'c': 4, 'd': 6, 'f': 3}


def x(i):
    return '{{eval:%s}}' % X21[i]


def lire(evenement, bons, erreurs):
    """bons : rangs des valeurs à garder ; erreurs : (rangs, étiquette, message)."""
    somme = lambda rangs: '(%s)/20' % '+'.join(P21[i] for i in rangs)
    return variation(
        T21 + '\n\n$P(%s)=?$' % evenement, V21,
        [case('{{eval:%s}}' % somme(bons), [err('{{eval:%s}}' % somme(r), e, m) for r, e, m in erreurs])],
        ['Les valeurs qui conviennent sont %s.' % ' ; '.join('$%s$' % x(i) for i in bons),
         '$P(%s)=%s={{eval:%s;d}}$.' % (evenement, '+'.join('{{eval:%s/20;d}}' % P21[i] for i in bons), somme(bons))],
        'Quelles valeurs du tableau conviennent ? La borne est-elle comprise ?', ['f >= 1', 'f <= 7'])


COMPRISE = 'La borne est comprise dans cet évènement : ajoute sa probabilité.'
EXCLUE = 'La borne n\'est pas comprise dans cet évènement : ne compte pas sa probabilité.'
COTE = 'Tu as pris les valeurs de l\'autre côté : relis le sens de l\'inégalité.'
SEULE = 'Tu n\'as lu que la probabilité de la borne : d\'autres valeurs conviennent.'


def loi21(nom, cas, description, vs):
    ecrire(nom, 'Calculer une probabilité à partir d\'une loi : cas %d' % cas, description, LOI, '1SPE-428', vs,
           [TIRAGE21] * len(vs), level=2)


loi21('O21a-inegalite-1', 1, 'Inégalité large.',
      [lire('X\\geqslant ' + x(2), [2, 3, 4], [([3, 4], 'Borne oubliée', COMPRISE), ([0, 1, 2], 'Mauvais côté', COTE),
                                               ([2], 'Borne seule', SEULE)]),
       lire('X\\leqslant ' + x(2), [0, 1, 2], [([0, 1], 'Borne oubliée', COMPRISE), ([2, 3, 4], 'Mauvais côté', COTE),
                                               ([2], 'Borne seule', SEULE)])])
loi21('O21b-inegalite-2', 2, 'Inégalité stricte.',
      [lire('X>' + x(2), [3, 4], [([2, 3, 4], 'Borne comptée', EXCLUE), ([0, 1], 'Mauvais côté', COTE),
                                  ([3], 'Une valeur oubliée', 'Une autre valeur du tableau convient aussi.')]),
       lire('X<' + x(2), [0, 1], [([0, 1, 2], 'Borne comptée', EXCLUE), ([3, 4], 'Mauvais côté', COTE),
                                  ([1], 'Une valeur oubliée', 'Une autre valeur du tableau convient aussi.')])])
ENTRE = 'Une valeur comprise entre les deux bornes convient aussi.'
loi21('O21c-inegalite-3', 3, 'Encadrement.',
      [lire('%s\\leqslant X\\leqslant %s' % (x(1), x(3)), [1, 2, 3], [
          ([2], 'Bornes oubliées', 'Les deux bornes sont comprises : ajoute leurs probabilités.'), ([1, 3], 'Milieu oublié', ENTRE)]),
       lire('%s<X\\leqslant %s' % (x(1), x(3)), [2, 3], [
           ([1, 2, 3], 'Borne de gauche comptée', 'La borne de gauche n\'est pas comprise.'),
           ([2], 'Borne de droite oubliée', 'La borne de droite est comprise.'),
           ([1, 2], 'Bornes échangées', 'Relis les deux signes : une seule des bornes est comprise, et pas celle-là.')])])

# --- Objectif 22 : compléter une loi ------------------------------------------------------------
VAL = [var('u', '-4..1'), var('s', '1..3'), var('t', '1..3'), var('w', '1..3')]
ENTETE = ('La loi d\'une variable aléatoire $X$ est donnée dans le tableau, où $p$ est un nombre à trouver.\n\n'
          '| $x$ | ${{u}}$ | ${{eval:u+s}}$ | ${{eval:u+s+t}}$ | ${{eval:u+s+t+w}}$ |\n|---|---|---|---|---|\n'
          '| $P(X=x)$ | %s | %s | %s | %s |\n\n' + FORME)
H22 = 'Combien vaut la somme de toutes les probabilités d\'une loi ?'
ecrire('O22a-loi-une-probabilite-manque', 'Compléter une loi : cas 1', 'Une seule probabilité manque.', LOI, '1SPE-348',
       [variation(ENTETE % ('${{eval:a/100;d}}$', '$p$', '${{eval:b/100;d}}$', '${{eval:c/100;d}}$') + '\n\n$p=?$',
                  VAL + [var('a', '11..34'), var('b', '11..34'), var('c', '11..29')],
                  [case('{{eval:(100-a-b-c)/100}}', [
                      err('{{eval:(a+b+c)/100}}', 'Somme des autres',
                          'C\'est la somme des autres probabilités : p est ce qui manque pour arriver à 1.'),
                      err('{{eval:1/4}}', 'Valeurs équiprobables', 'Les valeurs n\'ont pas toutes la même probabilité.'),
                      err('{{eval:(a+b+c)/300}}', 'Moyenne', 'Ce n\'est pas la moyenne des autres probabilités.')])],
                  ['La somme des probabilités vaut $1$.',
                   '$p=1-({{eval:a/100;d}}+{{eval:b/100;d}}+{{eval:c/100;d}})=1-{{eval:(a+b+c)/100;d}}={{eval:(100-a-b-c)/100;d}}$.'],
                  H22)],
       [{'u': -2, 's': 1, 't': 2, 'w': 1, 'a': 12, 'b': 31, 'c': 24}], delay=45)

ecrire('O22b-loi-en-fonction-de-p', 'Compléter une loi : cas 2', 'Plusieurs probabilités s\'écrivent avec p.', LOI, '1SPE-348',
       [variation(ENTETE % ('$p$', '${{b}}p$', '${{eval:k/10;d}}$', '${{c}}p$') + '\n\n$p=?$\n\n$P(X={{eval:u+s+t+w}})=?$',
                  VAL + [var('b', '2..6'), var('c', '2..6'), var('k', '1..6')],
                  [case('{{eval:(10-k)/(10*(1+b+c))}}', [
                      err('{{eval:1/(1+b+c)}}', 'Probabilité connue oubliée',
                          'Tu as oublié la probabilité déjà connue dans la somme.'),
                      err('{{eval:(10-k)/(10*(b+c))}}', 'p oublié', 'Compte aussi la première probabilité, qui vaut p.'),
                      err('{{eval:(10-k)/10}}', 'Division oubliée', 'Il reste à diviser par le nombre de p.')]),
                   case('{{eval:c*(10-k)/(10*(1+b+c))}}', [
                       err('{{eval:(10-k)/(10*(1+b+c))}}', 'p au lieu de la probabilité',
                           'C\'est la valeur de p : lis dans le tableau combien de fois p il faut.')])],
                  ['La somme des probabilités vaut $1$ : $p+{{b}}p+{{eval:k/10;d}}+{{c}}p=1$, soit '
                   '${{eval:1+b+c}}p={{eval:(10-k)/10;d}}$.',
                   'Donc $p={{eval:(10-k)/(10*(1+b+c))}}$ et $P(X={{eval:u+s+t+w}})={{c}}p={{eval:c*(10-k)/(10*(1+b+c))}}$.'],
                  H22, ['b != c'])],
       [{'u': -2, 's': 1, 't': 2, 'w': 1, 'b': 2, 'c': 5, 'k': 2}], level=2, delay=90)
