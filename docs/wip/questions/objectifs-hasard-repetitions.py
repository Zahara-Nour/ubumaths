"""Écrit les modèles neufs des objectifs 11 à 17 (« Indépendance et répétitions ») de « Quantifier le hasard », 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-quantifier-le-hasard-progress.md.

- Objectif 11 : même énoncé et mêmes choix dans les trois modèles ; le calcul du produit évite de répondre au hasard.
- Objectif 16, quatre épreuves : pas d'arbre dessiné (16 chemins), l'élève le trace lui-même.

Usage : python3 docs/wip/questions/objectifs-hasard-repetitions.py scripts/questions/1spe-objectifs-hasard-repetitions
"""
import sys

from objectifs_hasard_commun import FORME, case, dossier, err, var, variation

INDEP = 'Probabilités > Probabilités conditionnelles > indépendance'
EPREUVES = 'Probabilités > Probabilités conditionnelles > épreuves indépendantes successives'
ecrire = dossier(sys.argv[1])

# --- Objectif 11 : indépendants ou non ----------------------------------------------------------
H11 = 'Compare le produit que tu viens de calculer avec la probabilité de « A et B ».'
REGLE = '$A$ et $B$ sont indépendants quand $P(A\\cap B)=P(A)\\times P(B)$.'
M11 = ['Les deux nombres sont différents : l\'égalité qui définit l\'indépendance n\'est pas vérifiée.',
       'Les deux nombres sont égaux : c\'est l\'égalité qui définit l\'indépendance.']


def independance(nom, cas, description, inter, bon, variables, conditions, valeurs, fin, autres=()):
    produit = [err('{{eval:(a+b)/10}}', 'Somme au lieu du produit', 'Tu as additionné : on demande un produit.'),
               err('{{eval:a*b/10}}', 'Virgule mal placée', 'Le produit de deux dixièmes donne des centièmes.')]
    ecrire(nom, 'Deux évènements sont-ils indépendants : cas %d' % cas, description, INDEP, '1SPE-424',
           [variation(
               'On considère deux évènements $A$ et $B$ tels que $P(A)={{eval:a/10;d}}$, $P(B)={{eval:b/10;d}}$ et '
               '$P(A\\cap B)=%s$. %s\n\n$P(A)\\times P(B)=?$\n\nLes évènements $A$ et $B$ :\n\n```choix\nmelanger: non\n'
               '- sont indépendants\n- ne sont pas indépendants\n```' % (inter, FORME),
               [var('a', '2..8'), var('b', '2..8')] + variables,
               [case('{{eval:a*b/100}}', produit + list(autres)),
                case(bon, [err(1 - bon, 'Mauvaise conclusion', M11[bon ^ 1])])],
               ['$P(A)\\times P(B)={{eval:a/10;d}}\\times{{eval:b/10;d}}={{eval:a*b/100;d}}$.', REGLE + ' ' + fin],
               H11, conditions)],
           [valeurs], delay=60)


independance('O11a-independants-1', 1, 'P(A et B) est égale au produit.', '{{eval:a*b/100;d}}', 0, [],
             ['mod(a*b,10) != 0'], {'a': 3, 'b': 4}, 'C\'est le cas : ils sont indépendants.')
independance('O11b-independants-2', 2, 'P(A et B) est différente du produit.', '{{eval:m/100;d}}', 1, [var('m', '5..60')],
             ['m < 10*a', 'm < 10*b', 'm >= 10*a+10*b-100', 'm != a*b', 'abs(m-a*b) <= 6', 'mod(m,10) != 0'],
             {'a': 3, 'b': 4, 'm': 15}, 'Or ${{eval:m/100;d}}\\neq{{eval:a*b/100;d}}$ : ils ne sont pas indépendants.',
             [err('{{eval:m/100}}', 'P(A et B) recopiée', 'Tu as recopié la probabilité de « A et B » : on demande le produit.')])
independance('O11c-independants-3', 3, 'Évènements incompatibles : P(A et B) = 0.', '0', 1, [], ['a+b <= 10'],
             {'a': 3, 'b': 4}, 'Or $0\\neq{{eval:a*b/100;d}}$ : ils ne sont pas indépendants. Des évènements '
             'incompatibles ne peuvent pas se réaliser ensemble, ce n\'est pas l\'indépendance.')

# --- Objectif 12 : calculer avec l'indépendance -------------------------------------------------
DEUX = '$A$ et $B$ sont deux évènements **indépendants** tels que '
ecrire('O12a-independance-retrouver', 'Utiliser l\'indépendance : retrouver une probabilité',
       'P(A) et P(A et B) sont données, on cherche P(B).', INDEP, '1SPE-341',
       [variation(DEUX + '$P(A)={{eval:a/10;d}}$ et $P(A\\cap B)={{eval:a*b/100;d}}$. ' + FORME + '\n\n$P(B)=?$',
                  [var('a', '2..9'), var('b', '1..9')],
                  [case('{{eval:b/10}}', [
                      err('{{eval:a*a*b/1000}}', 'Produit au lieu du quotient',
                          'Tu as multiplié : la probabilité de « A et B » est déjà le produit des deux autres.'),
                      err('{{eval:10/b}}', 'Quotient à l\'envers', 'Ton quotient est à l\'envers : une probabilité ne dépasse pas 1.'),
                      err('{{eval:(10*a-a*b)/100}}', 'Différence',
                          'Tu as soustrait : utilise plutôt l\'égalité qui définit l\'indépendance.')])],
                  ['$A$ et $B$ sont indépendants : $P(A\\cap B)=P(A)\\times P(B)$.',
                   'Donc $P(B)=\\dfrac{ {{eval:a*b/100;d}} }{ {{eval:a/10;d}} }={{eval:b/10;d}}$.'],
                  'Écris l\'égalité qui définit l\'indépendance : quel nombre y manque ?', ['a != b'])],
       [{'a': 4, 'b': 7}], level=2)

M12 = 'Tu n\'as pas pris l\'évènement contraire : relis ce qui est demandé.'


def contraire(demande, calcul, detail, autres):
    return variation(DEUX + '$P(A)={{eval:a/10;d}}$ et $P(B)={{eval:b/10;d}}$. ' + FORME + '\n\n$P(%s)=?$' % demande,
                     [var('a', '2..8'), var('b', '2..8')],
                     [case('{{eval:%s/100}}' % calcul, [err('{{eval:a*b/100}}', 'Contraire oublié', M12)] + autres)],
                     ['L\'indépendance reste vraie avec les évènements contraires.', '$P(%s)=%s={{eval:%s/100;d}}$.'
                      % (demande, detail, calcul)],
                     'Si deux évènements sont indépendants, leurs contraires le sont aussi.', ['a != b', 'a != 5', 'b != 5',
                                                                                              'a+b != 10'])


ecrire('O12b-independance-contraire', 'Utiliser l\'indépendance avec un évènement contraire',
       'Intersection où figure un évènement contraire.', INDEP, '1SPE-341',
       [contraire('A\\cap\\overline{B}', 'a*(10-b)',
                  'P(A)\\times P(\\overline{B})={{eval:a/10;d}}\\times{{eval:(10-b)/10;d}}',
                  [err('{{eval:(10-a)*b/100}}', 'Mauvais contraire', 'Tu as pris le contraire de A : c\'est celui de B.'),
                   err('{{eval:(100-a*b)/100}}', 'Contraire de « A et B »',
                       'C\'est la probabilité du contraire de « A et B » : seul B est remplacé par son contraire.')]),
        contraire('\\overline{A}\\cap\\overline{B}', '(10-a)*(10-b)',
                  'P(\\overline{A})\\times P(\\overline{B})={{eval:(10-a)/10;d}}\\times{{eval:(10-b)/10;d}}',
                  [err('{{eval:a*(10-b)/100}}', 'Un seul contraire', 'Il faut prendre le contraire des deux évènements.'),
                   err('{{eval:(100-a*b)/100}}', 'Contraire de « A et B »',
                       'C\'est la probabilité du contraire de « A et B », qui comprend d\'autres issues.')])],
       [{'a': 3, 'b': 4}, {'a': 3, 'b': 4}], level=2)

# --- Objectif 13 : arbre de deux tirages avec remise --------------------------------------------
REMISE = 'La boule est remise : le second tirage se fait dans la même urne, avec le même nombre de boules.'
ecrire('O13-arbre-deux-tirages-avec-remise', 'Compléter l\'arbre de deux tirages avec remise',
       'Mêmes pondérations aux deux niveaux.', EPREUVES, '1SPE-342',
       [variation(
           'Une urne contient ${{a}}$ boules rouges et ${{b}}$ boules noires. On tire une boule au hasard, on la remet dans '
           'l\'urne, puis on tire une seconde boule. On note $R$ « la boule est rouge » et $N$ « la boule est noire ».\n\n'
           '```probtree\nR:p\n  R:q\n  N:?\nN:?\n  R:r\n  N:s\n```\n\n' + FORME + '\n\n$p=?$\n\n$q=?$\n\n$r=?$\n\n$s=?$',
           [var('a', '2..8'), var('b', '2..8')],
           [case('{{eval:a/(a+b)}}', [
               err('{{eval:a/b}}', 'Rouges sur noires', 'Divise par le nombre total de boules, pas par le nombre de noires.'),
               err('{{eval:b/(a+b)}}', 'Mauvaise couleur', 'C\'est la probabilité de tirer une boule noire.')]),
            case('{{eval:a/(a+b)}}', [err('{{eval:(a-1)/(a+b-1)}}', 'Tirage sans remise', REMISE),
                                      err('{{eval:a*a/((a+b)*(a+b))}}', 'Probabilité du chemin',
                                          'Une branche porte la probabilité d\'un seul tirage, pas celle du chemin.')]),
            case('{{eval:a/(a+b)}}', [err('{{eval:a/(a+b-1)}}', 'Tirage sans remise', REMISE),
                                      err('{{eval:b/(a+b)}}', 'Mauvaise couleur',
                                          'C\'est la probabilité de tirer une boule noire.')]),
            case('{{eval:b/(a+b)}}', [err('{{eval:(b-1)/(a+b-1)}}', 'Tirage sans remise', REMISE),
                                      err('{{eval:a/(a+b)}}', 'Mauvaise couleur',
                                          'C\'est la probabilité de tirer une boule rouge.')])],
           ['À chaque tirage, l\'urne contient ${{a}}$ boules rouges parmi ${{eval:a+b}}$ : $p=q=r={{eval:a/(a+b)}}$.',
            'Et ${{b}}$ boules noires : $s={{eval:b/(a+b)}}$.'],
           'La première boule est remise : que contient l\'urne au second tirage ?', ['a != b'])],
       [{'a': 3, 'b': 5}], delay=90)

# --- Objectif 14 : tableau de deux épreuves -----------------------------------------------------
SOMME14 = 'Tu as additionné : on note ici le produit des deux nombres.'


def case14(ligne, colonne):
    return case('{{eval:%d*(m+%d)}}' % (ligne, colonne), [err('{{eval:%d+m+%d}}' % (ligne, colonne), 'Somme', SOMME14)])


ecrire('O14a-tableau-des-issues', 'Compléter le tableau de deux épreuves : issues', 'Produit de deux nombres tirés.',
       EPREUVES, '1SPE-425',
       [variation(
           'On fait tourner deux roues équilibrées. La première s\'arrête sur $1$, $2$ ou $3$ ; la seconde sur ${{m}}$, '
           '${{eval:m+1}}$ ou ${{eval:m+2}}$. On note le **produit** des deux nombres obtenus.\n\nComplète le tableau '
           '(ligne : première roue ; colonne : seconde roue).\n\n| $\\times$ | ${{m}}$ | ${{eval:m+1}}$ | ${{eval:m+2}}$ |\n'
           '|---|---|---|---|\n| $1$ | ${{m}}$ | $?$ | ${{eval:m+2}}$ |\n| $2$ | $?$ | ${{eval:2*m+2}}$ | $?$ |\n'
           '| $3$ | ${{eval:3*m}}$ | $?$ | $?$ |',
           [var('m', '3..6')], [case14(1, 1), case14(2, 0), case14(2, 2), case14(3, 1), case14(3, 2)],
           ['Dans chaque case, on multiplie le nombre de la ligne par celui de la colonne.\n\n'
            '| $\\times$ | ${{m}}$ | ${{eval:m+1}}$ | ${{eval:m+2}}$ |\n|---|---|---|---|\n'
            '| $1$ | ${{m}}$ | ${{eval:m+1}}$ | ${{eval:m+2}}$ |\n| $2$ | ${{eval:2*m}}$ | ${{eval:2*m+2}}$ | ${{eval:2*m+4}}$ |\n'
            '| $3$ | ${{eval:3*m}}$ | ${{eval:3*m+3}}$ | ${{eval:3*m+6}}$ |'],
           'Croise le nombre de la ligne et celui de la colonne, puis relis ce que l\'on note.')], [{'m': 4}])

SOMME_CASE = 'Tu as additionné : les deux feux sont indépendants, on multiplie.'
ecrire('O14b-tableau-des-probabilites', 'Compléter le tableau de deux épreuves : probabilités',
       'Produits et totaux, deux épreuves indépendantes.', EPREUVES, '1SPE-425',
       [variation(
           'Sur un trajet, un cycliste rencontre deux feux indépendants. Le premier est vert avec la probabilité '
           '${{eval:a/10;d}}$, le second avec la probabilité ${{eval:b/10;d}}$. On note $A$ « le premier feu est vert » et $B$ '
           '« le second feu est vert ».\n\nComplète le tableau des probabilités. ' + FORME + '\n\n'
           '|  | $B$ | $\\overline{B}$ | Total |\n|---|---|---|---|\n| $A$ | $?$ | $?$ | ${{eval:a/10;d}}$ |\n'
           '| $\\overline{A}$ | $?$ | $?$ | $?$ |\n| Total | ${{eval:b/10;d}}$ | $?$ | $1$ |',
           [var('a', '2..8'), var('b', '2..8')],
           [case('{{eval:a*b/100}}', [err('{{eval:(a+b)/10}}', 'Somme', SOMME_CASE)]),
            case('{{eval:a*(10-b)/100}}', [err('{{eval:(10+a-b)/10}}', 'Somme', SOMME_CASE)]),
            case('{{eval:(10-a)*b/100}}', [err('{{eval:(10-a+b)/10}}', 'Somme', SOMME_CASE)]),
            case('{{eval:(10-a)*(10-b)/100}}', [err('{{eval:(20-a-b)/10}}', 'Somme', SOMME_CASE)]),
            case('{{eval:(10-a)/10}}', [err('{{eval:a/10}}', 'Contraire oublié',
                                            'Cette ligne est celle du contraire de A : les deux totaux ont pour somme 1.')]),
            case('{{eval:(10-b)/10}}', [err('{{eval:b/10}}', 'Contraire oublié',
                                            'Cette colonne est celle du contraire de B : les deux totaux ont pour somme 1.')])],
           ['Totaux : $P(\\overline{A})={{eval:(10-a)/10;d}}$ et $P(\\overline{B})={{eval:(10-b)/10;d}}$.',
            'Les feux sont indépendants : chaque case est le produit du total de sa ligne et du total de sa colonne.\n\n'
            '|  | $B$ | $\\overline{B}$ | Total |\n|---|---|---|---|\n'
            '| $A$ | ${{eval:a*b/100;d}}$ | ${{eval:a*(10-b)/100;d}}$ | ${{eval:a/10;d}}$ |\n'
            '| $\\overline{A}$ | ${{eval:(10-a)*b/100;d}}$ | ${{eval:(10-a)*(10-b)/100;d}}$ | ${{eval:(10-a)/10;d}}$ |\n'
            '| Total | ${{eval:b/10;d}}$ | ${{eval:(10-b)/10;d}}$ | $1$ |'],
           'Commence par les totaux ; les deux feux sont indépendants.', ['a != b', 'a != 5', 'b != 5'])],
       [{'a': 3, 'b': 4}], level=2, delay=120)

# --- Objectif 15 : probabilité dans une succession de deux épreuves ------------------------------
UN_ORDRE = 'Tu n\'as compté qu\'un seul ordre : la réussite peut arriver en premier ou en second.'
AU_MOINS = 'C\'est la probabilité de réussir au moins une fois : on ne veut pas deux réussites.'
ecrire('O15a-exactement-une-fois', 'Deux épreuves indépendantes : exactement une réussite', 'Sans arbre donné.',
       EPREUVES, '1SPE-338',
       [variation(
           'À un jeu d\'adresse, un joueur réussit chaque essai avec la probabilité ${{eval:a/10;d}}$. Il fait deux essais '
           'indépendants. ' + FORME + '\n\nLa probabilité qu\'il réussisse exactement un essai est $?$.', [var('a', '1..9')],
           [case('{{eval:2*a*(10-a)/100}}', [
               err('{{eval:a*(10-a)/100}}', 'Un seul ordre', UN_ORDRE),
               err('{{eval:(100-(10-a)*(10-a))/100}}', 'Au moins une réussite', AU_MOINS),
               err('{{eval:a*a/100}}', 'Deux réussites', 'C\'est la probabilité de réussir les deux essais.')])],
           ['Deux chemins conviennent : réussir puis rater, ou rater puis réussir.',
            '$2\\times{{eval:a/10;d}}\\times{{eval:(10-a)/10;d}}={{eval:2*a*(10-a)/100;d}}$.'],
           'Dessine l\'arbre : combien de chemins contiennent une seule réussite ?', ['a != 5']),
        variation(
           'Un athlète fait un saut puis un lancer, indépendants. Il réussit le saut avec la probabilité ${{eval:a/10;d}}$ et '
           'le lancer avec la probabilité ${{eval:b/10;d}}$. ' + FORME
           + '\n\nLa probabilité qu\'il réussisse exactement une des deux épreuves est $?$.',
           [var('a', '2..8'), var('b', '2..8')],
           [case('{{eval:(a*(10-b)+(10-a)*b)/100}}', [
               err('{{eval:a*(10-b)/100}}', 'Un seul chemin', 'Il peut aussi rater le saut et réussir le lancer.'),
               err('{{eval:(100-(10-a)*(10-b))/100}}', 'Au moins une réussite', AU_MOINS),
               err('{{eval:a*b/100}}', 'Deux réussites', 'C\'est la probabilité de réussir les deux épreuves.')])],
           ['Deux chemins conviennent : saut réussi et lancer raté, ou saut raté et lancer réussi.',
            '${{eval:a/10;d}}\\times{{eval:(10-b)/10;d}}+{{eval:(10-a)/10;d}}\\times{{eval:b/10;d}}='
            '{{eval:(a*(10-b)+(10-a)*b)/100;d}}$.'],
           'Dessine l\'arbre : combien de chemins contiennent une seule réussite ?', ['a != b', 'a != 5', 'b != 5'])],
       [{'a': 3}, {'a': 3, 'b': 4}], level=2, delay=90)

NB = '(6-abs(s-7))'
ecrire('O15b-somme-de-deux-des', 'Deux épreuves indépendantes : somme de deux dés', 'Le tableau est à faire soi-même.',
       EPREUVES, '1SPE-423',
       [variation(
           'On lance deux dés équilibrés à six faces et on additionne les deux nombres obtenus. ' + FORME
           + '\n\nLa probabilité que la somme soit égale à ${{s}}$ est $?$.', [var('s', '3..11')],
           [case('{{eval:%s/36}}' % NB, [
               err('{{eval:1/11}}', 'Sommes équiprobables',
                   'Les onze sommes possibles n\'ont pas toutes la même probabilité : compte les couples de nombres.'),
               err('{{eval:(%s+mod(%s,2))/72}}' % (NB, NB), 'Couples comptés une seule fois',
                   'Les deux dés sont distincts : un couple et le même couple retourné sont deux issues.'),
               err('{{eval:%s/12}}' % NB, 'Douze issues', 'Deux dés à six faces donnent 6 × 6 issues, pas 6 + 6.')])],
           ['Le tableau à double entrée compte $6\\times6=36$ cases équiprobables.',
            'La somme ${{s}}$ apparaît dans ${{eval:%s}}$ cases : la probabilité est $\\dfrac{ {{eval:%s}} }{36}={{eval:%s/36}}$.'
            % (NB, NB, NB)],
           'Fais un tableau à double entrée : un dé en ligne, l\'autre en colonne.')],
       [{'s': 5}], level=2, delay=90)

# --- Objectif 16 : arbre d'une épreuve répétée --------------------------------------------------
CHEMIN = 'Une branche porte la probabilité d\'une seule épreuve, pas celle du chemin.'
INVERSE = 'Tu as échangé succès et échec.'
ecrire('O16a-arbre-trois-epreuves', 'Arbre d\'une épreuve répétée trois fois', 'Compléter les pondérations.', EPREUVES,
       '1SPE-343',
       [variation(
           'Une roue équilibrée a ${{n}}$ secteurs de même taille, dont ${{k}}$ gagnants. On la fait tourner trois fois, de '
           'façon indépendante. On note $S$ « le secteur est gagnant ».\n\n```probtree\nS:p\n  S:?\n    S:?\n    \\overline{S}:?\n'
           '  \\overline{S}:q\n    S:r\n    \\overline{S}:?\n\\overline{S}:?\n  S:?\n    S:?\n    \\overline{S}:?\n'
           '  \\overline{S}:?\n    S:?\n    \\overline{S}:s\n```\n\n' + FORME + '\n\n$p=?$\n\n$q=?$\n\n$r=?$\n\n$s=?$',
           [var('n', '5..12'), var('k', '2..5')],
           [case('{{eval:k/n}}', [err('{{eval:(n-k)/n}}', 'Succès et échec échangés', INVERSE),
                                  err('{{eval:k/(n-k)}}', 'Gagnants sur perdants',
                                      'Divise par le nombre total de secteurs, pas par le nombre de perdants.')]),
            case('{{eval:(n-k)/n}}', [err('{{eval:k/n}}', 'Succès et échec échangés', INVERSE),
                                      err('{{eval:k*(n-k)/(n*n)}}', 'Probabilité du chemin', CHEMIN)]),
            case('{{eval:k/n}}', [err('{{eval:(n-k)/n}}', 'Succès et échec échangés', INVERSE),
                                  err('{{eval:k*(n-k)*k/(n*n*n)}}', 'Probabilité du chemin', CHEMIN)]),
            case('{{eval:(n-k)/n}}', [err('{{eval:k/n}}', 'Succès et échec échangés', INVERSE),
                                      err('{{eval:(n-k)*(n-k)*(n-k)/(n*n*n)}}', 'Probabilité du chemin', CHEMIN)])],
           ['Les trois épreuves sont identiques et indépendantes : les pondérations sont les mêmes à chaque niveau.',
            'Branches $S$ : $p=r={{eval:k/n}}$ (${{k}}$ secteurs gagnants sur ${{n}}$). Branches $\\overline{S}$ : '
            '$q=s=1-{{eval:k/n}}={{eval:(n-k)/n}}$.'],
           'La roue change-t-elle d\'un essai à l\'autre ?', ['k < n', '2*k != n'])],
       [{'n': 8, 'k': 3}], delay=90)

ecrire('O16b-arbre-quatre-epreuves', 'Arbre d\'une épreuve répétée quatre fois', 'Compter les chemins ; arbre non dessiné.',
       EPREUVES, '1SPE-343',
       [variation(
           'On répète quatre fois, de façon indépendante, une épreuve qui a deux issues : succès ou échec. On représente cette '
           'expérience par un arbre.\n\nLe nombre total de chemins de l\'arbre est $?$.\n\nLe nombre de chemins qui donnent '
           'exactement ${{k}}$ succès est $?$.', [var('k', '1..3')],
           [case('16', [err('8', 'Double du nombre d\'épreuves', 'Chaque épreuve double le nombre de chemins : ce n\'est pas 4 × 2.'),
                        err('4', 'Nombre d\'épreuves', 'C\'est le nombre d\'épreuves : chacune double le nombre de chemins.')]),
            case('{{eval:2*k*(4-k)-2}}', [err('1', 'Un seul ordre', 'Les succès peuvent arriver dans différents ordres.'),
                                         err('{{eval:16*k/4}}', 'Proportion',
                                             'Ce n\'est pas proportionnel au nombre de succès : écris la liste des chemins.')])],
           ['Chaque épreuve double le nombre de chemins : $2\\times2\\times2\\times2=16$.',
            'Avec S pour succès et E pour échec, ${{k}}$ succès : {{if:k=1|SEEE, ESEE, EESE, EEES}}'
            '{{if:k=2|SSEE, SESE, SEES, ESSE, ESES, EESS}}{{if:k=3|SSSE, SSES, SESS, ESSS}}, soit '
            '${{eval:2*k*(4-k)-2}}$ chemins.'],
           'Dessine l\'arbre, ou écris la liste des chemins avec S et E.')],
       [{'k': 2}], level=2, delay=120)

# --- Objectif 17 : probabilité d'une répétition -------------------------------------------------
ARCHER = ('Un archer touche la cible à chaque tir avec la probabilité ${{eval:a/10;d}}$. Il fait %s tirs indépendants. '
          + FORME + '\n\nLa probabilité qu\'il %s est $?$.')
H17 = 'Dessine l\'arbre : quels chemins conviennent, et quelle est la probabilité de chacun ?'
UN_CHEMIN = 'C\'est la probabilité d\'un seul chemin : plusieurs ordres conviennent.'

ecrire('O17a-repetition-1', 'Probabilité d\'une épreuve répétée : cas 1', 'Succès et échecs dans un ordre donné.', EPREUVES,
       '1SPE-426',
       [variation(ARCHER % ('trois', 'touche la cible, la rate, puis la touche'), [var('a', '1..9')],
                  [case('{{eval:a*a*(10-a)/1000}}', [
                      err('{{eval:3*a*a*(10-a)/1000}}', 'Tous les ordres', 'L\'ordre des tirs est donné : un seul chemin convient.'),
                      err('{{eval:a*a*a/1000}}', 'Échec oublié', 'Au deuxième tir, il rate : prends la probabilité de rater.'),
                      err('{{eval:(10+a)/10}}', 'Somme', 'Tu as additionné : le long d\'un chemin, on multiplie.')])],
                  ['Un seul chemin convient, on multiplie ses branches : '
                   '${{eval:a/10;d}}\\times{{eval:(10-a)/10;d}}\\times{{eval:a/10;d}}={{eval:a*a*(10-a)/1000;d}}$.'],
                  H17, ['a != 5']),
        variation(ARCHER % ('quatre', 'rate les deux premiers tirs et réussisse les deux derniers'), [var('a', '1..9')],
                  [case('{{eval:a*a*(10-a)*(10-a)/10000}}', [
                      err('{{eval:6*a*a*(10-a)*(10-a)/10000}}', 'Tous les ordres',
                          'L\'ordre des tirs est donné : un seul chemin convient.'),
                      err('{{eval:a*(10-a)/100}}', 'Deux tirs oubliés', 'Il y a quatre tirs : le chemin a quatre branches.'),
                      err('2', 'Somme', 'Tu as additionné : le long d\'un chemin, on multiplie.')])],
                  ['Un seul chemin convient, on multiplie ses quatre branches : ${{eval:(10-a)/10;d}}\\times{{eval:(10-a)/10;d}}'
                   '\\times{{eval:a/10;d}}\\times{{eval:a/10;d}}={{eval:a*a*(10-a)*(10-a)/10000;d}}$.'], H17, ['a != 5'])],
       [{'a': 3}, {'a': 3}], level=2, delay=90)

P3 = 'a^k*(10-a)^(3-k)'
P4 = 'a^k*(10-a)^(4-k)'
C4 = '(2*k*(4-k)-2)'
ecrire('O17b-repetition-2', 'Probabilité d\'une épreuve répétée : cas 2', 'Exactement k succès.', EPREUVES, '1SPE-426',
       [variation(ARCHER % ('trois', 'touche la cible exactement ${{k}}$ fois'), [var('a', '1..9'), var('k', '1..2')],
                  [case('{{eval:3*%s/1000}}' % P3, [
                      err('{{eval:%s/1000}}' % P3, 'Un seul chemin', UN_CHEMIN),
                      err('{{eval:3*a^k/10^k}}', 'Échecs oubliés', 'Les tirs ratés comptent aussi dans la probabilité du chemin.'),
                      err('{{eval:a^k/10^k}}', 'Seulement les succès',
                          'Il manque les tirs ratés et le nombre de chemins.')])],
                  ['$3$ chemins conviennent, chacun de probabilité ${{eval:a/10;d}}^{ {{k}} }\\times{{eval:(10-a)/10;d}}^{ {{eval:3-k}} }'
                   '={{eval:%s/1000;d}}$.' % P3, '$3\\times{{eval:%s/1000;d}}={{eval:3*%s/1000;d}}$.' % (P3, P3)], H17, ['a != 5']),
        variation(ARCHER % ('quatre', 'touche la cible exactement ${{k}}$ fois'), [var('a', '1..9'), var('k', '1..3')],
                  [case('{{eval:%s*%s/10000}}' % (C4, P4), [
                      err('{{eval:%s/10000}}' % P4, 'Un seul chemin', UN_CHEMIN),
                      err('{{eval:%s*a^k/10^k}}' % C4, 'Échecs oubliés',
                          'Les tirs ratés comptent aussi dans la probabilité du chemin.'),
                      err('{{eval:a^k/10^k}}', 'Seulement les succès', 'Il manque les tirs ratés et le nombre de chemins.')])],
                  ['${{eval:%s}}$ chemins conviennent, chacun de probabilité ${{eval:a/10;d}}^{ {{k}} }\\times'
                   '{{eval:(10-a)/10;d}}^{ {{eval:4-k}} }={{eval:%s/10000;d}}$.' % (C4, P4),
                   '${{eval:%s}}\\times{{eval:%s/10000;d}}={{eval:%s*%s/10000;d}}$.' % (C4, P4, C4, P4)], H17, ['a != 5'])],
       [{'a': 3, 'k': 2}, {'a': 3, 'k': 2}], level=3, delay=120)


def au_moins(mot, n):
    d = 10 ** n
    return variation(ARCHER % (mot, 'touche la cible au moins une fois'), [var('a', '1..9')],
                     [case('{{eval:(%d-(10-a)^%d)/%d}}' % (d, n, d), [
                         err('{{eval:(10-a)^%d/%d}}' % (n, d), 'Contraire',
                             'C\'est la probabilité de ne jamais toucher la cible : prends le contraire.'),
                         err('{{eval:%d*a/10}}' % n, 'Somme des probabilités',
                             'On ne multiplie pas la probabilité par le nombre de tirs : passe par l\'évènement contraire.'),
                         err('{{eval:(%d-a^%d)/%d}}' % (d, n, d), 'Mauvais contraire',
                             'Le contraire de « au moins une fois » est « jamais », pas « à chaque fois ».')])],
                     ['Le contraire est « ne jamais toucher la cible », de probabilité '
                      '${{eval:(10-a)/10;d}}^%d={{eval:(10-a)^%d/%d;d}}$.' % (n, n, d),
                      '$1-{{eval:(10-a)^%d/%d;d}}={{eval:(%d-(10-a)^%d)/%d;d}}$.' % (n, d, d, n, d)],
                     'Quel est l\'évènement contraire de « au moins une fois » ?', ['a != 5'])


ecrire('O17c-repetition-3', 'Probabilité d\'une épreuve répétée : cas 3', 'Au moins un succès.', EPREUVES, '1SPE-426',
       [au_moins('trois', 3), au_moins('quatre', 4)], [{'a': 3}, {'a': 3}], level=2, delay=90)
