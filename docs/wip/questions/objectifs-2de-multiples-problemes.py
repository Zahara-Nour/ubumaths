"""Objectifs 15 à 18 de « Raisonner sur les entiers » (2de) : problèmes. 10 modèles.

Usage, depuis la racine : python3 docs/wip/questions/objectifs-2de-multiples-problemes.py
- PGCD et PPCM ne sont pas au programme de 2de : on dit « diviseur commun » et « multiple commun ».
- O18b et O18c reprennent `53c55b4a`, qui reste intact.
"""
from objectifs_multiples_commun import DIV, MULTIPLES, PARITE, case, choix, cocher, err, ev, lot, poser, rep

modele = lot('problemes', DIV + ' > division euclidienne')
P = '2-237'

# --- 15. Quotient et reste ----------------------------------------------------------------------------------------------
VQ = [('b', '6..15'), ('q', '12..30'), ('r', '1..14'), ('N', 'eval:b*q+r')]
CQ = ['r < b', 'N < 400']
DIVISION = '${{N}}={{b}}\\times{{q}}+{{r}}$ : le quotient est ${{q}}$ et le reste ${{r}}$.'


def equipes(enonce, fin):
    return poser(enonce, VQ,
                 [rep('q', ('q+1', 'Un groupe de trop', 'Le dernier groupe ne serait pas complet.'), ('r', 'Quotient et reste inversés', 'Tu as inversé le quotient et le reste.')),
                  rep('r', ('b-r', 'Ce qui manque', 'C\'est ce qui manque pour compléter un groupe de plus, pas ce qui reste.'), ('q', 'Quotient et reste inversés', 'Tu as inversé le quotient et le reste.'))],
                 ['On pose la division euclidienne de ${{N}}$ par ${{b}}$.', DIVISION, fin], 'Quelle division faut-il poser ? Que représente le quotient, et que représente le reste ?', CQ)


T15 = 'Problème avec le quotient et le reste d\'une division : cas %d'
modele('O15a-quotient-et-reste', T15 % 1, 'Le quotient et le reste.', P,
       [equipes('${{N}}$ élèves participent à un tournoi. On forme le plus possible d\'équipes de ${{b}}$ élèves.\n\nIl y a $?$ équipes complètes, et $?$ élèves sans équipe.',
                'Il y a ${{q}}$ équipes complètes, et ${{r}}$ élèves sans équipe.'),
        equipes('Une fleuriste a ${{N}}$ roses. Elle prépare le plus possible de bouquets de ${{b}}$ roses.\n\nElle prépare $?$ bouquets, et il lui reste $?$ roses.',
                'Elle prépare ${{q}}$ bouquets, et il lui reste ${{r}}$ roses.')], delay=90)


def arrondi(enonce, variables, fin, cond):
    return poser(enonce, variables,
                 [rep('q+1', ('q', 'Quotient', 'Cela ne suffit pas : il y a un reste, à placer aussi.'), ('q+2', 'Un de trop', 'C\'est assez, mais un de moins suffit déjà.'))],
                 ['On pose la division euclidienne de ${{N}}$ par ${{b}}$.', DIVISION, fin], 'Que deviennent ceux qui restent quand tous les autres sont placés ?', cond)


modele('O15b-quotient-plus-un', T15 % 2, 'Le quotient plus 1.', P,
       [arrondi('Un lycée organise une sortie pour ${{N}}$ personnes. Chaque car a ${{b}}$ places.\n\nIl faut réserver au moins $?$ cars.',
                [('b', '49..61'), ('q', '3..8'), ('r', '1..48'), ('N', 'eval:b*q+r')], '${{q}}$ cars pleins ne suffisent pas : il reste ${{r}}$ personnes. Il faut $' + ev('q+1') + '$ cars.', ['N < 500']),
        arrondi('Zoé veut coller ${{N}}$ photos dans un album. Chaque page contient ${{b}}$ photos au plus.\n\nElle a besoin d\'au moins $?$ pages.',
                [('b', '6|8|9|12'), ('q', '11..35'), ('r', '1..11'), ('N', 'eval:b*q+r')], '${{q}}$ pages pleines ne suffisent pas : il reste ${{r}}$ photos. Il faut $' + ev('q+1') + '$ pages.', CQ)], delay=75)

JOURS = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche']
COULEURS = ['rouge', 'jaune', 'verte', 'bleue', 'blanche']


def nomme(variable, noms):
    r = noms[-1]
    for i in range(len(noms) - 2, -1, -1):
        r = '{{if:%s==%d|%s|%s}}' % (variable, i, noms[i], r)
    return r


modele('O15c-reste-seul', T15 % 3, 'Le reste seul : jour de la semaine, suite de couleurs.', P,
       [poser('Aujourd\'hui, c\'est ' + nomme('j', JOURS) + '. Quel jour de la semaine sera-t-on dans ${{N}}$ jours ?\n\n' + choix(JOURS, melanger=False),
              [('j', '0..6'), ('q', '11..50'), ('r', '1..6'), ('N', 'eval:7*q+r'), ('f', 'eval:mod(j+r,7)')],
              [case('{{f}}', [err(ev('mod(j+r+1,7)'), 'Un jour de trop', 'Tu as compté un jour de trop : demain, c\'est « dans 1 jour ».'),
                              err(ev('mod(j+r+6,7)'), 'Un jour de moins', 'Tu as compté aujourd\'hui : commence à compter demain.')])],
              ['La semaine se répète tous les $7$ jours : on divise ${{N}}$ par $7$.', '${{N}}=7\\times{{q}}+{{r}}$ : après ${{q}}$ semaines, on est encore ' + nomme('j', JOURS) + '.',
               'Il reste à avancer de ${{r}}$ {{if:r==1|jour|jours}} : on sera ' + nomme('f', JOURS) + '.'], 'Tous les combien de jours retrouve-t-on le même jour de la semaine ?'),
        poser('Les ampoules d\'une guirlande se suivent toujours dans cet ordre : rouge, jaune, verte, bleue, blanche, puis de nouveau rouge, jaune…\n\nDe quelle couleur est la ${{N}}$ᵉ ampoule ?\n\n'
              + choix(COULEURS, melanger=False), [('q', '11..60'), ('r', '1..4'), ('N', 'eval:5*q+r')],
              [case(ev('r-1'), [err('{{r}}', 'Une ampoule de trop', 'Tu as compté une ampoule de trop : la première ampoule est rouge.')])],
              ['Les couleurs se répètent toutes les $5$ ampoules : on divise ${{N}}$ par $5$.', '${{N}}=5\\times{{q}}+{{r}}$ : après ${{q}}$ groupes complets, il faut encore ${{r}}$ {{if:r==1|ampoule|ampoules}}.',
               'La ${{N}}$ᵉ ampoule a la même couleur que l\'ampoule numéro ${{r}}$ : elle est ' + nomme('r', ['', *COULEURS[:4]]) + '.'], 'Toutes les combien d\'ampoules les couleurs recommencent-elles ?')], delay=75)

# --- 16. Partage sans reste -----------------------------------------------------------------------------------------------
V16 = [('g', '6|8|10|12|14|16|18'), ('x', '2..9'), ('y', '2..9'), ('A', 'eval:g*x'), ('B', 'eval:g*y')]


def lots(enonce, un, deux, objet):
    return poser(enonce, V16,
                 [rep('g', ('g/2', 'Diviseur commun plus petit', 'Ce partage est possible, mais ce n\'est pas le plus grand nombre.')),
                  rep('x', ('y', 'Contenu inversé', 'Tu as inversé les deux quantités.')), rep('y', ('x', 'Contenu inversé', 'Tu as inversé les deux quantités.'))],
                 [f'Le nombre de {objet} doit être un diviseur de ${{{{A}}}}$ et de ${{{{B}}}}$. On cherche le plus grand diviseur commun.',
                  '${{A}}={{g}}\\times{{x}}$ et ${{B}}={{g}}\\times{{y}}$ ; ${{x}}$ et ${{y}}$ n\'ont pas de diviseur commun autre que $1$, donc ${{g}}$ est le plus grand.',
                  f'On fait ${{{{g}}}}$ {objet}, avec ${{{{x}}}}$ {un} et ${{{{y}}}}$ {deux} dans chacun.'],
                 'Le nombre cherché doit diviser les deux quantités. Écris leurs diviseurs communs.', ['gcd(x,y) == 1', 'A != B'])


modele('O16a-plus-grand-partage', 'Problème de partage sans reste : cas 1', 'Le plus grand nombre de lots et leur contenu.', P,
       [lots('Une association a ${{A}}$ stylos et ${{B}}$ carnets. Elle prépare le plus possible de lots identiques, en utilisant tous les stylos et tous les carnets.\n\n'
             'Elle prépare $?$ lots. Chaque lot contient $?$ stylos et $?$ carnets.', 'stylos', 'carnets', 'lots'),
        lots('Un pâtissier a ${{A}}$ macarons et ${{B}}$ chocolats. Il remplit le plus possible de sachets identiques, en utilisant tous les macarons et tous les chocolats.\n\n'
             'Il remplit $?$ sachets. Chaque sachet contient $?$ macarons et $?$ chocolats.', 'macarons', 'chocolats', 'sachets')], noeud=MULTIPLES, delay=150, level=2)


def possibles(enonce, un, deux):
    un_seul = ('Un seul partage possible', 'Ce nombre divise une des deux quantités, mais pas l\'autre.')
    return cocher(enonce, ['${{g}}$', '$' + ev('g/2') + '$', '${{x}}$', '${{y}}$', '$' + ev('2*g') + '$'], [0, 1],
                  {2: un_seul, 3: un_seul, 4: ('Aucun partage possible', 'Ce nombre ne divise aucune des deux quantités.')},
                  [('g', '6|8|12|16'), ('x', '5|11'), ('y', '7|13'), ('A', 'eval:g*x'), ('B', 'eval:g*y')],
                  ['Le nombre cherché doit être un diviseur de ${{A}}$ et de ${{B}}$.', '${{A}}={{g}}\\times{{x}}$ et ${{B}}={{g}}\\times{{y}}$ : ${{g}}$ et $' + ev('g/2') + '$ conviennent.',
                   '${{x}}$ ne divise pas ${{B}}$, ${{y}}$ ne divise pas ${{A}}$, et $' + ev('2*g') + '$ ne divise ni l\'un ni l\'autre.'],
                  f'Pour chaque nombre, regarde s\'il divise le nombre {un}, puis le nombre {deux}.')


modele('O16b-partages-possibles', 'Problème de partage sans reste : cas 2', 'Cocher les nombres de groupes possibles.', P,
       [possibles('Un club a ${{A}}$ filles et ${{B}}$ garçons. On veut former des équipes identiques : autant de filles dans chaque équipe, et autant de garçons dans chaque équipe, sans laisser personne de côté.\n\n'
                  'Coche tous les nombres d\'équipes possibles.', 'de filles', 'de garçons'),
        possibles('On range ${{A}}$ livres et ${{B}}$ revues dans des cartons identiques : autant de livres dans chaque carton, et autant de revues dans chaque carton, sans rien laisser.\n\n'
                  'Coche tous les nombres de cartons possibles.', 'de livres', 'de revues')], noeud=MULTIPLES, delay=90, level=2)

# --- 17. Deux évènements ensemble -------------------------------------------------------------------------------------------
V17 = [('g', '2..6'), ('x', '2..7'), ('y', '2..7'), ('A', 'eval:g*x'), ('B', 'eval:g*y'), ('L', 'eval:g*x*y')]
C17 = ['gcd(x,y) == 1', 'x < y', 'x > 1']
H17 = 'Écris les premiers multiples des deux durées. Quel est le premier nombre commun aux deux listes ?'
ETAPES17 = ['Le temps cherché est un multiple de ${{A}}$ et de ${{B}}$ : on cherche le plus petit multiple commun, autre que $0$.', '${{L}}={{A}}\\times{{y}}$ et ${{L}}={{B}}\\times{{x}}$ ; aucun nombre plus petit ne convient.']


def ensemble17(enonce, unite):
    return poser(enonce, V17,
                 [rep('L', ('A*B', 'Produit', 'À ce moment-là, cela se produit bien, mais ce n\'est pas la première fois.'), ('A+B', 'Somme', 'Tu as additionné : cherche un nombre qui est dans les deux tables.'),
                      ('B-A', 'Différence', 'Tu as soustrait : cherche un nombre qui est dans les deux tables.'))],
                 [*ETAPES17, f'Cela se reproduit au bout de ${{{{L}}}}$ {unite}.'], H17, [*C17, 'L < 200'])


modele('O17a-duree', 'Deux évènements qui se reproduisent ensemble : cas 1', 'Au bout de combien de temps.', P,
       [ensemble17('Un phare s\'allume toutes les ${{A}}$ secondes, un autre toutes les ${{B}}$ secondes. Ils viennent de s\'allumer en même temps.\n\nIls s\'allumeront de nouveau en même temps dans $?$ secondes.', 'secondes'),
        ensemble17('Deux cyclistes partent ensemble de la ligne de départ d\'un circuit. Le premier fait un tour en ${{A}}$ minutes, le second en ${{B}}$ minutes.\n\nIls passeront de nouveau ensemble sur la ligne au bout de $?$ minutes.', 'minutes')],
       noeud=MULTIPLES, delay=100, level=2)


def heure17(enonce, fin):
    return poser(enonce, [*V17, ('h', '7..14'), ('s', '10|15|20|30|40'), ('T', 'eval:h*60+s+L'), ('m', 'eval:mod(T,60)'), ('H', 'eval:(T-m)/60')],
                 [rep('H', ('h', 'Heure de départ', 'Il s\'est écoulé assez de temps pour changer d\'heure.')),
                  rep('m', ('mod(L,60)', 'Heure de départ oubliée', 'Ajoute ce temps à l\'heure de départ, minutes comprises.'))],
                 [*ETAPES17, '${{h}}$ h ${{s}}$ plus ${{L}}$ minutes : ' + fin + ' à ${{H}}$ h ${{m}}$.'], H17, [*C17, 'm >= 10', 'L < 150', 'A >= 6'])


modele('O17b-heure', 'Deux évènements qui se reproduisent ensemble : cas 2', 'À quelle heure.', P,
       [heure17('Une navette part de la gare toutes les ${{A}}$ minutes, et un bus toutes les ${{B}}$ minutes. À ${{h}}$ h ${{s}}$, ils partent en même temps.\n\nIls partiront de nouveau en même temps à $?$ h $?$.', 'ils partent de nouveau ensemble'),
        heure17('Dans un parc, un jet d\'eau se déclenche toutes les ${{A}}$ minutes, et une musique toutes les ${{B}}$ minutes. À ${{h}}$ h ${{s}}$, ils se déclenchent en même temps.\n\nIls se déclencheront de nouveau en même temps à $?$ h $?$.', 'ils se déclenchent de nouveau ensemble')],
       noeud=MULTIPLES, delay=120, level=2)

# --- 18. Entiers consécutifs ---------------------------------------------------------------------------------------------------
REDUITE = {'pattern': 'a:integer*n + b:integer', 'message': 'C\'est égal, mais on demande la forme réduite.'}


def somme18(debut, somme, a, b, erreurs, hint):
    return poser(f'$n$ désigne un entier. {debut}\n\nSous forme réduite, leur somme est $?$.', [],
                 [case(f'{a}n+{b}', [err(*x) for x in erreurs], REDUITE)], [f'Ces entiers sont ${somme[0]}$.', f'${somme[1]}={a}n+{b}$'], hint)


H18 = 'Quel est l\'entier qui suit $n$ ? Additionne, puis regroupe les $n$ entre eux.'
modele('O18a-somme-en-fonction-de-n', 'Écrire la somme d\'entiers consécutifs', 'En fonction de n, sous forme réduite.', P,
       [somme18('On considère trois entiers consécutifs, dont le plus petit est $n$.', ('n$, $n+1$ et $n+2', 'n+(n+1)+(n+2)'), 3, 3,
                [('3n', 'Entiers égaux', 'Tu as additionné trois fois le même entier : ils se suivent.'), ('3n+2', 'Un terme oublié', 'Tu as oublié d\'ajouter le 1 du deuxième entier.'), ('n+3', 'Lettres oubliées', 'Il y a une lettre dans chacun des trois entiers.')], H18),
        somme18('On considère quatre entiers consécutifs, dont le plus petit est $n$.', ('n$, $n+1$, $n+2$ et $n+3', 'n+(n+1)+(n+2)+(n+3)'), 4, 6,
                [('4n', 'Entiers égaux', 'Tu as additionné quatre fois le même entier : ils se suivent.'), ('4n+4', 'Mauvaise somme', 'Les écarts avec le plus petit sont 1, 2 et 3 : additionne-les.'), ('n+6', 'Lettres oubliées', 'Il y a une lettre dans chacun des quatre entiers.')], H18),
        somme18('On considère deux entiers pairs consécutifs, dont le plus petit est $2n$.', ('2n$ et $2n+2', '2n+(2n+2)'), 4, 2,
                [('4n+1', 'Écart de 1', 'Le nombre qui suit est impair : deux entiers pairs consécutifs sont écartés de 2.'), ('4n', 'Entiers égaux', 'Tu as additionné deux fois le même entier.'), ('2n+2', 'Un seul entier', 'C\'est le second entier, pas la somme des deux.')],
                'De combien sont écartés deux entiers pairs qui se suivent ? Additionne, puis regroupe les $n$ entre eux.')], delay=60)

T18 = 'Retrouver des entiers consécutifs dont on connaît la somme : cas %d'
MILIEU = ('n+1', 'Entier du milieu', 'C\'est l\'entier du milieu.')
V3 = ['On appelle $x$ le plus petit : $x+(x+1)+(x+2)=3x+3$.', '$3x+3=' + ev('3*n+3') + '$, donc $3x=' + ev('3*n') + '$ et $x={{n}}$.', 'Les trois entiers sont ${{n}}$, $' + ev('n+1') + '$ et $' + ev('n+2') + '$.']
H3 = 'Appelle $x$ le plus petit. Comment s\'écrivent les deux suivants ?'
modele('O18b-trois-consecutifs', T18 % 1, 'Trois entiers consécutifs.', P,
       [poser('Trois entiers consécutifs ont pour somme $' + ev('3*n+3') + '$.\n\nLe plus petit des trois est $?$.', [('n', '12..95')],
              [rep('n', MILIEU, ('n+2', 'Plus grand des trois', 'C\'est le plus grand des trois.'))], V3, H3),
        poser('Trois entiers consécutifs ont pour somme $' + ev('3*n+3') + '$.\n\nLe plus grand des trois est $?$.', [('n', '12..95')],
              [rep('n+2', MILIEU, ('n', 'Plus petit des trois', 'C\'est le plus petit des trois.'))], V3, H3)], noeud=MULTIPLES, delay=100, level=2)


def deux(parite, quel, impair):
    petit, grand = ('2*k+1', '2*k+3') if impair else ('2*k', '2*k+2')
    autre = 'grand' if quel == 'petit' else 'petit'
    juste, faux = (petit, grand) if quel == 'petit' else (grand, petit)
    s = '4*k+4' if impair else '4*k+2'
    return poser(f'Deux entiers {parite} consécutifs ont pour somme ${ev(s)}$.\n\nLe plus {quel} des deux est $?$.', [('k', '8..45')],
                 [rep(juste, (faux, f'Plus {autre} des deux', f'C\'est le plus {autre} des deux.'), (f'({s})/2', 'Moitié de la somme', 'La moitié de la somme est entre les deux nombres : elle n\'a pas la bonne parité.'))],
                 [f'Deux entiers {parite} consécutifs sont écartés de $2$ : on les appelle $x$ et $x+2$.', f'$2x+2={ev(s)}$, donc $2x={ev(s + "-2")}$ et $x={ev(petit)}$.', f'Les deux entiers sont ${ev(petit)}$ et ${ev(grand)}$.'],
                 f'De combien sont écartés deux entiers {parite} qui se suivent ?')


modele('O18c-pairs-ou-impairs', T18 % 2, 'Deux entiers pairs ou deux entiers impairs consécutifs.', P,
       [deux('pairs', 'grand', False), deux('pairs', 'petit', False), deux('impairs', 'petit', True), deux('impairs', 'grand', True)], noeud=PARITE, delay=100, level=2, combien=1)
