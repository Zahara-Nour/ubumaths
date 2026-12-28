"""Écrit les modèles neufs des objectifs 1 à 6 (principes de dénombrement), Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-denombrement-progress.md.
Les titres « cas 1 » à « cas 3 » ne disent pas le cas : le titre ne doit pas aider.

Usage : python3 docs/wip/questions/objectifs-denombrement-principes.py scripts/questions/tspe-objectifs-denombrement-principes
"""
import sys

from objectifs_denombrement_commun import CARTESIEN, ENTIER, PRINCIPES, PROBLEMES, E, M, case, choix, groupe

modele = groupe(sys.argv[1])
ADD = PRINCIPES + 'principes additif et multiplicatif'

# --- Objectif 1 -------------------------------------------------------------------------------
M_ORD = "Dans un couple, l'ordre compte : le premier terme vient du premier ensemble."
M_ACC = "Avec des accolades, c'est un ensemble : les éléments d'un produit cartésien sont des couples."
M_B = "Le second terme de ce couple n'est pas dans le second ensemble."
M_HORS = "Les deux termes du couple doivent appartenir à l'ensemble."
M_TRI = "C'est un triplet : les éléments cherchés sont des couples."
H1 = "Un élément d'un produit cartésien est un couple. D'où vient chacun de ses deux termes ?"
AB = 'On considère les ensembles $A=\\{ {{a}}\\,;{{b}}\\,;{{c}} \\}$ et $B=\\{ {{p}}\\,;{{q}} \\}$.\n\nCoche tous les éléments de $A\\times B$.\n\n'
V_AB = 'a=1..2 b=3..4 c=5..6 p=7..8 q=9..10'
modele('O1a-elements-produit-cartesien', "Reconnaître les éléments d'un produit cartésien : cas 1", 'Deux ensembles différents.', CARTESIEN,
       'TSPE-540',
       [M(AB + choix('$({{a}}\\,;{{q}})$', '$({{c}}\\,;{{p}})$', '$({{p}}\\,;{{b}})$', '$\\{ {{b}}\\,;{{q}} \\}$', '$({{a}}\\,;{{c}})$', plusieurs=True),
          V_AB, [case('0;1', E(2, 'Ordre', M_ORD), E(3, 'Accolades', M_ACC), E(4, 'Second terme', M_B))],
          ["Les éléments de $A\\times B$ sont les couples dont le premier terme est dans $A$ **et** le second dans $B$.",
           '$({{a}}\\,;{{q}})$ et $({{c}}\\,;{{p}})$ conviennent. $({{p}}\\,;{{b}})$ est dans le mauvais ordre, $\\{ {{b}}\\,;{{q}} \\}$ est un '
           "ensemble, et ${{c}}$ n'est pas dans $B$."],
          H1, 'a=1 b=3 c=5 p=7 q=9', ['0;1'], multiple=True),
        M(AB + choix('$({{b}}\\,;{{p}})$', '$({{b}}\\,;{{q}})$', '$({{a}}\\,;{{p}})$', '$({{q}}\\,;{{c}})$', '$\\{ {{a}}\\,;{{q}} \\}$', plusieurs=True),
          V_AB, [case('0;1;2', E(3, 'Ordre', M_ORD), E(4, 'Accolades', M_ACC))],
          ["Les éléments de $A\\times B$ sont les couples dont le premier terme est dans $A$ **et** le second dans $B$.",
           '$({{b}}\\,;{{p}})$, $({{b}}\\,;{{q}})$ et $({{a}}\\,;{{p}})$ conviennent. $({{q}}\\,;{{c}})$ est dans le mauvais ordre et '
           '$\\{ {{a}}\\,;{{q}} \\}$ est un ensemble.'],
          H1, 'a=2 b=4 c=6 p=8 q=10', ['0;1;2'], multiple=True)])
modele('O1b-elements-carre-cartesien', "Reconnaître les éléments d'un produit cartésien : cas 2", 'Un ensemble et lui-même, terme répété.', CARTESIEN,
       'TSPE-540',
       [M('On considère l\'ensemble $A=\\{ {{a}}\\,;{{b}}\\,;{{c}} \\}$.\n\nCoche tous les éléments de $A^2$, c\'est-à-dire de $A\\times A$.\n\n'
          + choix('$({{b}}\\,;{{b}})$', '$({{c}}\\,;{{a}})$', '$\\{ {{a}}\\,;{{b}} \\}$', '$({{a}}\\,;{{b}}\\,;{{c}})$', '$({{a}}\\,;{{d}})$', plusieurs=True),
          'a=1..2 b=3..5 c=6..7 d=8..9', [case('0;1', E(2, 'Accolades', M_ACC), E(3, 'Triplet', M_TRI), E(4, "Hors de l'ensemble", M_HORS))],
          ["Les éléments de $A^2$ sont les couples dont les **deux** termes sont dans $A$. Le même élément peut servir deux fois.",
           "$({{b}}\\,;{{b}})$ et $({{c}}\\,;{{a}})$ conviennent. $\\{ {{a}}\\,;{{b}} \\}$ est un ensemble, $({{a}}\\,;{{b}}\\,;{{c}})$ un triplet, et "
           "${{d}}$ n'est pas dans $A$."],
          'Le même élément peut-il servir deux fois dans un couple ?', 'a=1 b=3 c=6 d=8', ['0;1'], multiple=True),
        M("On lance deux fois de suite un dé à six faces. L'ensemble des résultats est $D^2$, avec $D=\\{1\\,;2\\,;3\\,;4\\,;5\\,;6\\}$.\n\n"
          'Coche tous les éléments de $D^2$.\n\n'
          + choix('$({{a}}\\,;{{a}})$', '$({{b}}\\,;{{a}})$', '$({{a}}\\,;{{b}})$', '$\\{ {{a}}\\,;{{b}} \\}$', '$({{z}}\\,;{{b}})$', plusieurs=True),
          'a=1..3 b=4..6 z=0|7', [case('0;1;2', E(3, 'Accolades', M_ACC), E(4, "Hors de l'ensemble", M_HORS))],
          ['Un élément de $D^2$ est un couple de deux nombres de $D$, égaux ou non.',
           "$({{a}}\\,;{{a}})$, $({{b}}\\,;{{a}})$ et $({{a}}\\,;{{b}})$ conviennent : ce sont trois résultats différents. "
           "$\\{ {{a}}\\,;{{b}} \\}$ est un ensemble, et ${{z}}$ n'est pas dans $D$."],
          'Peut-on obtenir deux fois le même nombre ?', 'a=2 b=5 z=7', ['0;1;2'], multiple=True)])

# --- Objectif 2 -------------------------------------------------------------------------------
REPR = ['un arbre', 'un tableau à double entrée', 'un diagramme de deux ensembles qui se chevauchent', 'une liste de tous les cas, sans organisation']
M_ARB = "Un arbre sert à représenter des choix faits l'un après l'autre : ce n'est pas le cas ici."
M_TAB = "Un tableau à double entrée croise deux critères : ici, il y a trois étapes."
M_TAB2 = "Un tableau servirait à croiser deux critères : ici, on part de deux groupes qui ont une partie commune."
M_DIA = "Aucun groupe n'est donné avec une partie commune : le diagramme ne montrerait pas la situation."
M_LIS = "Sans organisation, on risque d'oublier un cas ou de le compter deux fois."


def repr_(bonne, messages, texte, variables, vals, etapes, indice):
    options = [REPR[bonne]] + [r for i, r in enumerate(REPR) if i != bonne]
    return M(texte + ' Quelle représentation choisir ?\n\n' + choix(*options), variables,
             [case(0, *[E(i + 1, l, m) for i, (l, m) in enumerate(messages)])], etapes, indice, vals, ['0'])


E_A = [('Tableau', M_TAB), ('Diagramme', M_DIA), ('Liste', M_LIS)]
E_T = [('Arbre', M_ARB), ('Diagramme', M_DIA), ('Liste', M_LIS)]
E_D = [('Arbre', M_ARB), ('Tableau', M_TAB2), ('Liste', M_LIS)]
H2 = 'Cherche ce qui organise la situation : des étapes, deux critères, ou deux groupes ?'
modele('O2a-representation', 'Choisir une représentation : cas 1', 'Étapes successives.', PROBLEMES, 'TSPE-317',
       [repr_(0, E_A, 'On lance une pièce trois fois de suite et on note la suite des résultats. On veut représenter toutes les suites possibles.', '', '',
              ["Il y a trois étapes, l'une après l'autre : un **arbre** à trois niveaux.", 'Il a $2\\times2\\times2=8$ chemins, un par suite de résultats.'], H2),
        repr_(0, E_A, 'Pour s\'habiller, on choisit un pantalon parmi ${{a}}$, puis un haut parmi ${{b}}$, puis une paire de chaussures parmi ${{c}}$. '
              'On veut représenter toutes les tenues possibles.', 'a=2..3 b=3..4 c=2..3', 'a=2 b=3 c=2',
              ["Il y a trois choix, l'un après l'autre : un **arbre** à trois niveaux.",
               'Il a ${{a}}\\times{{b}}\\times{{c}}={{eval:a*b*c}}$ chemins, un par tenue.'], H2),
        repr_(0, E_A, "On tire l'une après l'autre trois boules d'une urne qui contient des boules rouges et des boules bleues, et on note les couleurs dans "
              "l'ordre. On veut représenter tous les résultats possibles.", '', '',
              ["Il y a trois tirages, l'un après l'autre : un **arbre** à trois niveaux.", 'Chaque chemin donne une suite de trois couleurs.'], H2)],
       delay=45)
modele('O2b-representation', 'Choisir une représentation : cas 2', 'Deux critères croisés.', PROBLEMES, 'TSPE-317',
       [repr_(1, E_T, 'On lance un dé rouge et un dé vert en même temps, et on calcule la somme des deux nombres obtenus. On veut voir toutes les sommes d\'un seul '
              'coup d\'œil.', '', '',
              ['Chaque somme dépend de **deux** nombres : un **tableau à double entrée**, une ligne par résultat du dé rouge, une colonne par résultat du dé vert.',
               'Il a $6\\times6=36$ cases.'], H2),
        repr_(1, E_T, 'Une entreprise a trois sites. On répartit ses ${{n}}$ salariés selon leur site et selon leur contrat (à durée déterminée ou indéterminée).',
              'n=120|150|180|240', 'n=120',
              ['Chaque salarié est classé selon **deux critères** : un **tableau à double entrée**, une ligne par site, une colonne par contrat.',
               'Les totaux se lisent au bout des lignes et des colonnes.'], H2),
        repr_(1, E_T, 'Une médiathèque classe ses ${{n}}$ documents selon leur genre (livre, film, disque) et selon le public (enfants, adultes).',
              'n=2000|3500|5000', 'n=2000',
              ['Chaque document est classé selon **deux critères** : un **tableau à double entrée**, une ligne par genre, une colonne par public.',
               'Les totaux se lisent au bout des lignes et des colonnes.'], H2)], delay=45)
modele('O2c-representation', 'Choisir une représentation : cas 3', 'Deux groupes qui ont une partie commune.', PROBLEMES, 'TSPE-317',
       [repr_(2, E_D, 'Dans un groupe de touristes, ${{a}}$ parlent anglais, ${{b}}$ parlent espagnol et ${{c}}$ parlent les deux langues. On veut compter ceux qui '
              'parlent au moins une des deux.', 'a=15..25 b=9..14 c=3..7', 'a=20 b=10 c=4',
              ['Les deux groupes ont une partie commune : un **diagramme** de deux ensembles qui se chevauchent.',
               'On y lit ${{a}}+{{b}}-{{c}}={{eval:a+b-c}}$ touristes.'], H2),
        repr_(2, E_D, 'On veut compter les entiers de $1$ à ${{n}}$ qui sont multiples de $3$ ou multiples de $5$, sachant que certains sont multiples des deux.',
              'n=60|90|100', 'n=60',
              ['Les multiples de $3$ et les multiples de $5$ ont une partie commune : un **diagramme** de deux ensembles qui se chevauchent.',
               'La partie commune contient les multiples de $15$ : on ne les compte qu\'une fois.'], H2),
        repr_(2, E_D, 'Parmi les abonnés d\'un journal, ${{a}}$ lisent la version papier, ${{b}}$ la version numérique et ${{c}}$ lisent les deux. On veut compter tous '
              'les abonnés.', 'a=300|450 b=520|600 c=80|120', 'a=300 b=520 c=80',
              ['Les deux groupes de lecteurs ont une partie commune : un **diagramme** de deux ensembles qui se chevauchent.',
               'On y lit ${{a}}+{{b}}-{{c}}={{eval:a+b-c}}$ abonnés.'], H2)], delay=45)

# --- Objectif 3 -------------------------------------------------------------------------------
M_MUL = "On fait un seul choix, dans un groupe ou dans l'autre : les nombres de cas ne se multiplient pas."
M_2F = "Certains éléments sont dans les deux groupes : tu les as comptés deux fois."
M_COM = "Tu as compté seulement les éléments communs aux deux groupes."
M_R2 = "Tu as retiré les éléments communs deux fois : il faut les compter une fois."
H3 = 'Un même élément peut-il être dans les deux groupes à la fois ?'
modele('O3a-reunion', "Compter les éléments d'une réunion : cas 1", 'Ensembles disjoints.', ADD, 'TSPE-305',
       [M('Une agence propose ${{a}}$ séjours à la mer et ${{b}}$ séjours à la montagne. Un client réserve **un seul** séjour.\n\n'
          'Le nombre de choix possibles est $?$.', 'a=5..12 b=3..9',
          [case('{{eval:a+b}}', E('{{eval:a*b}}', 'Multiplication', M_MUL))],
          ["Un séjour est à la mer **ou** à la montagne, jamais les deux : on additionne.", '${{a}}+{{b}}={{eval:a+b}}$'], H3, 'a=6 b=4', ['10']),
        M('Une bibliothèque a ${{a}}$ romans policiers et ${{b}}$ bandes dessinées. Un lecteur emprunte **un seul** de ces livres.\n\n'
          'Le nombre de choix possibles est $?$.', 'a=20..40 b=12..30',
          [case('{{eval:a+b}}', E('{{eval:a*b}}', 'Multiplication', M_MUL))],
          ["Le livre est un roman policier **ou** une bande dessinée, jamais les deux : on additionne.", '${{a}}+{{b}}={{eval:a+b}}$'], H3,
          'a=25 b=15', ['40'])])


def reunion(texte, variables, a, b, c, vals, juste, etapes, conditions=()):
    return M(texte, variables, [case('{{eval:%s+%s-%s}}' % (a, b, c), E('{{eval:%s+%s}}' % (a, b), 'Partie commune comptée deux fois', M_2F),
                                     E('{{eval:%s}}' % c, 'Partie commune seule', M_COM), E('{{eval:%s+%s-2*(%s)}}' % (a, b, c), 'Retirée deux fois', M_R2))],
             etapes, H3, vals, [juste], conditions)


JEU = 'Un jeu de ${{n}}$ cartes contient ${{eval:n/4}}$ cartes de chaque couleur (cœur, carreau, pique, trèfle), dont un roi, une dame et un valet.\n\n'
modele('O3b-reunion', "Compter les éléments d'une réunion : cas 2", 'Ensembles qui se chevauchent, partie commune à trouver.', ADD, 'TSPE-305',
       [reunion(JEU + 'Le nombre de cartes qui sont un cœur **ou** un roi est $?$.', 'n=32|52', 'n/4', '4', '1', 'n=32', '11',
                ['Il y a ${{eval:n/4}}$ cœurs et $4$ rois, mais le roi de cœur est dans les deux groupes.', '${{eval:n/4}}+4-1={{eval:n/4+3}}$']),
        reunion(JEU + 'Le nombre de cartes qui sont un trèfle **ou** une figure (roi, dame, valet) est $?$.', 'n=32|52', 'n/4', '12', '3', 'n=52', '22',
                ['Il y a ${{eval:n/4}}$ trèfles et $12$ figures, mais les $3$ figures de trèfle sont dans les deux groupes.',
                 '${{eval:n/4}}+12-3={{eval:n/4+9}}$']),
        reunion('Le nombre d\'entiers de $1$ à ${{n}}$ qui sont multiples de ${{p}}$ **ou** de $5$ est $?$.', 'n=30..60 p=2|3', 'floor(n/p)', 'floor(n/5)',
                'floor(n/(5*p))', 'n=30 p=2', '18',
                ['De $1$ à ${{n}}$, il y a ${{eval:floor(n/p)}}$ multiples de ${{p}}$ et ${{eval:floor(n/5)}}$ multiples de $5$.',
                 'Les multiples de ${{eval:5*p}}$ sont dans les deux groupes : il y en a ${{eval:floor(n/(5*p))}}$.',
                 '${{eval:floor(n/p)}}+{{eval:floor(n/5)}}-{{eval:floor(n/(5*p))}}={{eval:floor(n/p)+floor(n/5)-floor(n/(5*p))}}$'])], level=2, delay=90)

# --- Objectif 4 -------------------------------------------------------------------------------
M_SOM = "Chaque choix se combine avec tous les autres : on multiplie, on n'additionne pas."
M_DER = "Le dernier choix se combine lui aussi avec tous les autres : il faut le multiplier."
M_TOUT = "Les deux possibilités s'excluent : on additionne leurs nombres de cas."
M_ETAGE = "Dans chaque possibilité, on fait deux choix à la suite : il faut les multiplier."
H4 = 'Combien de choix à chaque étape ? Faut-il faire toutes les étapes ?'


def suite3(texte, variables, vals, juste, quoi):
    return M(texte, variables, [case('{{eval:a*b*c}}', E('{{eval:a+b+c}}', 'Addition', M_SOM), E('{{eval:a*b+c}}', 'Dernier choix ajouté', M_DER))],
             ["%s : on fait trois choix à la suite, on multiplie." % quoi, '${{a}}\\times{{b}}\\times{{c}}={{eval:a*b*c}}$'], H4, vals, [juste])


modele('O4a-choix-successifs', 'Compter les résultats de plusieurs choix : cas 1', 'Trois choix à la suite.', ADD, 'TSPE-306',
       [suite3('Pour s\'habiller, on choisit un pantalon parmi ${{a}}$, un haut parmi ${{b}}$ et une paire de chaussures parmi ${{c}}$.\n\n'
               'Le nombre de tenues possibles est $?$.', 'a=3..5 b=4..8 c=2..4', 'a=3 b=5 c=2', '30', 'Une tenue est formée de trois vêtements'),
        suite3('Pour aller de Lys à Mont, il y a ${{a}}$ routes ; de Mont à Port, ${{b}}$ routes ; de Port à Val, ${{c}}$ routes.\n\n'
               'Le nombre d\'itinéraires de Lys à Val qui passent par Mont puis par Port est $?$.', 'a=2..4 b=3..5 c=2..6', 'a=2 b=3 c=4', '24',
               'Un itinéraire est formé de trois routes')])


def soit(texte, variables, vals, juste, x, y, etapes):
    return M(texte, variables, [case('{{eval:%s+%s}}' % (x, y), E('{{eval:%s*%s}}' % (x, y), 'Tout multiplié', M_TOUT),
                                     E('{{eval:%s+%s}}' % (x.replace('*', '+'), y.replace('*', '+')), 'Tout additionné', M_ETAGE))],
             etapes, H4, vals, [juste])


modele('O4b-choix-successifs', 'Compter les résultats de plusieurs choix : cas 2', 'Deux possibilités qui s\'excluent, deux choix dans chacune.', ADD, 'TSPE-306',
       [soit('Un restaurant propose ${{a}}$ entrées, ${{b}}$ plats et ${{c}}$ desserts. Le menu du midi est **soit** une entrée et un plat, **soit** un plat et un '
             'dessert.\n\nLe nombre de menus possibles est $?$.', 'a=3..5 b=4..6 c=2..5', 'a=3 b=4 c=2', '20', 'a*b', 'b*c',
             ['Entrée et plat : ${{a}}\\times{{b}}={{eval:a*b}}$ menus. Plat et dessert : ${{b}}\\times{{c}}={{eval:b*c}}$ menus.',
              'Un menu est de l\'une **ou** de l\'autre sorte : ${{eval:a*b}}+{{eval:b*c}}={{eval:a*b+b*c}}$.']),
        soit('Pour rejoindre une ile, on prend **soit** l\'un des ${{a}}$ trains puis l\'un des ${{b}}$ bateaux, **soit** l\'un des ${{c}}$ avions puis l\'un des '
             '${{d}}$ bus.\n\nLe nombre de trajets possibles est $?$.', 'a=3..6 b=2..5 c=2..4 d=5..7', 'a=4 b=3 c=2 d=5', '22', 'a*b', 'c*d',
             ['Train puis bateau : ${{a}}\\times{{b}}={{eval:a*b}}$ trajets. Avion puis bus : ${{c}}\\times{{d}}={{eval:c*d}}$ trajets.',
              'Un trajet est de l\'une **ou** de l\'autre sorte : ${{eval:a*b}}+{{eval:c*d}}={{eval:a*b+c*d}}$.'])], level=2)

# --- Objectif 5 -------------------------------------------------------------------------------
KU = PRINCIPES + 'k-uplets'
M_INV = "La puissance est inversée : à chaque place, combien de possibilités ? Ce nombre se multiplie autant de fois qu'il y a de places."
M_FOIS = "Les choix des différentes places se multiplient entre eux, ils ne s'additionnent pas."
M_REP = "Le même résultat peut revenir : à chaque place, il y a toujours autant de possibilités."
H5 = 'Combien de possibilités pour la première place ? Et pour chacune des suivantes ?'


def listes(texte, variables, vals, juste, quoi, m='{{m}}', conditions=('m != k',)):
    n = m.strip('{}')
    return M(texte, variables, [case('{{eval:%s^k}}' % n, E('{{eval:k^%s}}' % n, 'Puissance inversée', M_INV), E('{{eval:%s*k}}' % n, 'Produit', M_FOIS),
                                     E('{{eval:factorial(%s)/factorial(%s-k)}}' % (n, n), 'Sans répétition', M_REP))],
             ['%s : une liste de ${{k}}$ éléments, où une répétition est possible.' % quoi, '${{%s}}^{ {{k}} }={{eval:%s^k}}$' % (n, n)], H5, vals, [juste],
             conditions)


modele('O5a-listes-avec-repetition', 'Compter des listes avec répétition : cas 1', 'Toutes les places se valent.', KU, 'TSPE-307',
       [listes('Un questionnaire a ${{k}}$ questions. Chacune propose ${{m}}$ réponses, et on en coche une seule par question.\n\n'
               'Le nombre de façons de remplir ce questionnaire est $?$' + ENTIER + '.', 'k=3..4 m=5..6', 'k=3 m=5', '125',
               'On note les réponses dans l\'ordre des questions'),
        listes('${{k}}$ amis choisissent chacun un parfum de glace parmi ${{m}}$. Plusieurs peuvent choisir le même.\n\n'
               'Le nombre de résultats possibles est $?$' + ENTIER + '.', 'k=3..4 m=6..9', 'k=3 m=6', '216', 'On note le parfum de chaque ami'),
        listes('Un cadenas a ${{k}}$ molettes. Chacune porte les lettres de A à {{if:m==5|E|{{if:m==6|F|H}}}}.\n\n'
               'Le nombre de codes possibles est $?$' + ENTIER + '.', 'k=3..4 m=5|6|8', 'k=4 m=6', '1296', 'Un code se lit molette après molette')])
M_LIM = "Une des places n'accepte pas tous les signes : compte à part ses possibilités."
M_PART = "La contrainte ne porte que sur une place : les autres acceptent tous les signes."
H5B = 'Commence par la place qui a une contrainte, puis compte les possibilités des autres.'


def place(texte, vals, juste, c, n, etapes, variables='k=3..5'):
    return M(texte, variables, [case('{{eval:%d*%d^(k-1)}}' % (c, n), E('{{eval:%d^k}}' % n, 'Contrainte oubliée', M_LIM),
                                     E('{{eval:%d^k}}' % c, 'Contrainte partout', M_PART),
                                     E('{{eval:%d+%d^(k-1)}}' % (c, n), 'Addition', M_FOIS))], etapes, H5B, vals, [juste])


modele('O5b-listes-avec-repetition', 'Compter des listes avec répétition : cas 2', 'Une place a moins de possibilités que les autres.', KU, 'TSPE-307',
       [place('Un code est formé de ${{k}}$ chiffres de $0$ à $9$, qui peuvent se répéter. Le premier chiffre n\'est pas $0$.\n\n'
              'Le nombre de codes possibles est $?$' + ENTIER + '.', 'k=3', '900', 9, 10,
              ['Le premier chiffre a $9$ possibilités, chacun des ${{eval:k-1}}$ autres en a $10$.', '$9\\times10^{ {{eval:k-1}} }={{eval:9*10^(k-1)}}$']),
        place('Un code est formé de ${{k}}$ chiffres de $0$ à $9$, qui peuvent se répéter. Le dernier chiffre est pair.\n\n'
              'Le nombre de codes possibles est $?$' + ENTIER + '.', 'k=4', '5000', 5, 10,
              ['Le dernier chiffre a $5$ possibilités ($0$, $2$, $4$, $6$, $8$), chacun des ${{eval:k-1}}$ autres en a $10$.',
               '$5\\times10^{ {{eval:k-1}} }={{eval:5*10^(k-1)}}$']),
        place('Un « mot » est formé de ${{k}}$ lettres de l\'alphabet, qui peuvent se répéter. Sa première lettre est une voyelle (a, e, i, o, u, y).\n\n'
              'Le nombre de mots possibles est $?$' + ENTIER + '.', 'k=3', '4056', 6, 26,
              ['La première lettre a $6$ possibilités, {{if:k==2|la seconde|chacune des deux autres}} en a $26$.',
               '$6\\times26{{if:k==2||\\times26}}={{eval:6*26^(k-1)}}$'],
              'k=2..3')], level=2, delay=90)

# --- Objectif 6 -------------------------------------------------------------------------------
PARTIES = PRINCIPES + "parties d'un ensemble"
M_CAR = "Pour chaque élément, il y a deux possibilités, dedans ou dehors : elles se multiplient."
M_VID = "Tu as oublié un cas : celui où l'on ne prend rien."
M_AJ = "Les deux possibilités de chaque élément se multiplient, elles ne s'additionnent pas."
M_TOT = "Tu as compté aussi le cas où l'on ne prend rien : il est interdit ici."
M_UN = "Tu as compté seulement les choix d'un seul élément : on peut en prendre plusieurs."
H6 = 'Pour chaque élément, combien de possibilités ?'


def parties(texte, variables, vals, juste, quoi):
    return M(texte, variables, [case('{{eval:2^n}}', E('{{eval:n^2}}', 'Carré', M_CAR), E('{{eval:2*n}}', 'Double', M_AJ),
                                     E('{{eval:2^n-1}}', 'Rien oublié', M_VID))],
             [quoi, '$2^{ {{n}} }={{eval:2^n}}$'], H6, vals, [juste])


modele('O6a-parties', "Compter les parties d'un ensemble : cas 1", 'Toutes les parties.', PARTIES, 'TSPE-308',
       [parties('$E$ est un ensemble à ${{n}}$ éléments.\n\nLe nombre de parties de $E$ est $?$' + ENTIER + '.', 'n=5..9', 'n=5', '32',
                "Pour former une partie, on décide pour chacun des ${{n}}$ éléments s'il est dedans ou non : $2$ possibilités à chaque fois. "
                "L'ensemble vide et $E$ sont des parties de $E$."),
        parties('Une crêperie propose ${{n}}$ ingrédients. Chaque client met dans sa crêpe ceux qu\'il veut, ou aucun, sans en doubler.\n\n'
                'Le nombre de crêpes différentes est $?$' + ENTIER + '.', 'n=5..8', 'n=6', '64',
                "Une crêpe est une partie de l'ensemble des ${{n}}$ ingrédients : chacun est dedans ou non, soit $2$ possibilités à chaque fois."),
        parties('Un tableau de bord a ${{n}}$ voyants. Chacun est allumé ou éteint.\n\n'
                'Le nombre d\'états du tableau de bord est $?$' + ENTIER + '.', 'n=5..10', 'n=7', '128',
                "Un état est donné par la partie des voyants allumés : chaque voyant est dedans ou non, soit $2$ possibilités à chaque fois.")])


def non_vides(texte, variables, vals, juste, quoi):
    return M(texte, variables, [case('{{eval:2^n-1}}', E('{{eval:2^n}}', 'Rien compté', M_TOT), E('{{n}}', 'Un seul élément', M_UN),
                                     E('{{eval:n^2-1}}', 'Carré', M_CAR))],
             [quoi, 'Il y a $2^{ {{n}} }={{eval:2^n}}$ parties, dont une seule est vide : ${{eval:2^n}}-1={{eval:2^n-1}}$.'],
             H6 + ' Quel cas faut-il retirer ?', vals, [juste])


modele('O6b-parties', "Compter les parties d'un ensemble : cas 2", 'Au moins un élément.', PARTIES, 'TSPE-308',
       [non_vides('Une pizzeria propose ${{n}}$ garnitures. Chaque client en choisit **au moins une**, sans en doubler.\n\n'
                  'Le nombre de pizzas différentes est $?$' + ENTIER + '.', 'n=5..9', 'n=5', '31',
                  "Une pizza est une partie **non vide** de l'ensemble des ${{n}}$ garnitures."),
        non_vides('Un professeur interroge **au moins un** élève d\'un groupe de ${{n}}$. Il peut en interroger plusieurs, et l\'ordre ne compte pas.\n\n'
                  'Le nombre de choix possibles est $?$' + ENTIER + '.', 'n=6..10', 'n=6', '63',
                  "Un choix est une partie **non vide** de l'ensemble des ${{n}}$ élèves."),
        non_vides('$E$ est un ensemble à ${{n}}$ éléments.\n\nLe nombre de parties de $E$ qui ne sont pas vides est $?$' + ENTIER + '.', 'n=5..9', 'n=8', '255',
                  "On compte toutes les parties de $E$, puis on retire l'ensemble vide.")])
