"""Objectifs 19 à 22 de « Raisonner sur les entiers » (2de) : propositions. 8 modèles.

Usage, depuis la racine : python3 docs/wip/questions/objectifs-2de-multiples-propositions.py
- O19 : pas d'écriture comme « x + 3 = 7 », dont le statut dépend de ce qu'est x.
- O21 : la négation d'un « pour tout » est de 1re spé : que des propositions simples.
- O22 : « vrai ou faux » se devine une fois sur deux : on coche toutes les propositions vraies.
"""
from objectifs_multiples_commun import LOGIQUE, cocher, ev, lot, qcm

QUANTI = LOGIQUE + ' > Quantificateurs et négation'
modele = lot('propositions', QUANTI + ' > pour tout, il existe')

# --- 19. Reconnaître une proposition ---------------------------------------------------------------------------------
Q19 = 'Coche toutes les propositions mathématiques, vraies ou fausses.'
H19 = 'Pour chaque écriture, demande-toi : peut-on dire « c\'est vrai » ou « c\'est faux » ?'
EXPR = ('Expression', 'C\'est une expression : elle n\'est ni vraie ni fausse.')
CONSIGNE = ('Consigne', 'C\'est une consigne : elle n\'est ni vraie ni fausse.')
OBJET = ('Objet sans affirmation', 'Cette écriture désigne un objet, mais elle n\'affirme rien.')
AB = [('a', '3..9'), ('b', '3..9'), ('w', '0|1')]
modele('O19-cocher-propositions', 'Reconnaître une proposition mathématique', 'Propositions vraies ou fausses, expressions, consignes.', '2-208',
       [cocher(Q19, ['${{a}}\\times{{b}}=' + ev('a*b+w') + '$', 'Tout rectangle est un carré.', '${{a}}x+{{b}}$', 'Développer ${{a}}(x+{{b}})$.', 'Le périmètre du carré $ABCD$.'], [0, 1],
               {2: EXPR, 3: CONSIGNE, 4: OBJET}, AB,
               ['${{a}}\\times{{b}}=' + ev('a*b+w') + '$ est une proposition {{if:w==0|vraie|fausse}} ; « Tout rectangle est un carré » est une proposition fausse.',
                'L\'expression, la consigne et le périmètre n\'affirment rien : on ne peut pas dire si c\'est vrai ou faux.'], H19),
        cocher(Q19, ['${{n}}$ est un multiple de $7$.', 'Il existe un entier à la fois pair et premier.', '$\\sqrt{ {{a}} } > {{b}}$', '$x^2-{{b}}$', 'Résoudre l\'équation ${{a}}x={{b}}$.'], [0, 1, 2],
               {3: EXPR, 4: CONSIGNE}, [*AB[:2], ('n', '30..99')],
               ['« ${{n}}$ est un multiple de $7$ », « il existe un entier à la fois pair et premier » et $\\sqrt{ {{a}} } > {{b}}$ affirment quelque chose : ce sont des propositions, vraies ou fausses.',
                '$x^2-{{b}}$ est une expression, « Résoudre… » est une consigne.'], H19),
        cocher(Q19, ['Pour tout réel $x$, $x^2\\geqslant0$.', '${{a}}+{{b}} < {{a}}$', '$({{a}}+{{b}})\\times{{c}}$', 'Soit $n$ un entier.', 'La somme de deux entiers pairs.'], [0, 1],
               {2: EXPR, 3: ('Annonce d\'une lettre', 'Cette phrase présente une lettre : elle n\'affirme rien.'), 4: OBJET}, [*AB[:2], ('c', '2..9')],
               ['« Pour tout réel $x$, $x^2\\geqslant0$ » est vraie ; ${{a}}+{{b}} < {{a}}$ est fausse : ce sont deux propositions.',
                '$({{a}}+{{b}})\\times{{c}}$ est un nombre ; « Soit $n$ un entier » présente une lettre ; « La somme de deux entiers pairs » n\'affirme rien.'], H19)],
       noeud=LOGIQUE + ' > Proposition mathématique', delay=60)

# --- 20. Traduire une phrase -------------------------------------------------------------------------------------------
H20 = 'La phrase parle-t-elle de tous les nombres, ou d\'au moins un ?'
EXISTE = ('Il existe', 'La phrase parle de tous les nombres, pas d\'un seul.')
TOUS = ('Pour tout', 'La phrase parle d\'au moins un nombre, pas de tous.')
SANS = ('Lettre non présentée', 'On ne sait pas ce que représente la lettre : il faut le dire avant de l\'utiliser.')
AUTRE = ('Autre propriété', 'La lettre est bien présentée, mais cette proposition dit autre chose.')


def traduire(phrase, options, messages, variables, etape, conditions=()):
    return qcm(f'Quelle proposition traduit la phrase « {phrase} » ?', options, 0, dict(enumerate(messages, 1)), variables, etape, H20, conditions, melanger=True)


T20 = 'Traduire entre phrase et proposition : cas %d'
FIN20 = 'La phrase parle de tous les nombres : « pour tout ».'
modele('O20a-vers-pour-tout', T20 % 1, 'Phrase vers « pour tout ».', '2-209',
       [traduire('le produit d\'un entier par ${{a}}$ est toujours pair', ['Pour tout entier $n$, ${{a}}n$ est pair.', 'Il existe un entier $n$ tel que ${{a}}n$ est pair.', '${{a}}n$ est pair.', 'Pour tout entier $n$, $n+{{a}}$ est pair.'],
                 [EXISTE, SANS, AUTRE], [('a', '2|4|6|8')], [FIN20, 'Le produit de l\'entier $n$ par ${{a}}$ s\'écrit ${{a}}n$.']),
        traduire('un réel est toujours plus petit que son carré augmenté de ${{a}}$', ['Pour tout réel $x$, $x < x^2+{{a}}$.', 'Il existe un réel $x$ tel que $x < x^2+{{a}}$.', '$x < x^2+{{a}}$.', 'Pour tout réel $x$, $x < (x+{{a}})^2$.'],
                 [EXISTE, SANS, AUTRE], [('a', '1..9')], [FIN20, 'Le carré de $x$ augmenté de ${{a}}$ s\'écrit $x^2+{{a}}$.']),
        traduire('un multiple de ${{A}}$ est toujours un multiple de ${{m}}$', ['Pour tout entier $n$, ${{A}}n$ est un multiple de ${{m}}$.', 'Il existe un entier $n$ tel que ${{A}}n$ est un multiple de ${{m}}$.', '${{A}}n$ est un multiple de ${{m}}$.', 'Pour tout entier $n$, ${{m}}n$ est un multiple de ${{A}}$.'],
                 [EXISTE, SANS, AUTRE], [('m', '2..5'), ('c', '2..4'), ('A', 'eval:m*c')], [FIN20, 'Un multiple de ${{A}}$ s\'écrit ${{A}}n$, avec $n$ entier.'])],
       noeud=LOGIQUE + ' > Proposition mathématique > statut des lettres et des égalités', delay=45)
FIN20B = 'La phrase parle d\'au moins un nombre : « il existe ».'
modele('O20b-vers-il-existe', T20 % 2, 'Phrase vers « il existe ».', '2-412',
       [traduire('l\'équation $x^2={{a}}$ a au moins une solution réelle', ['Il existe un réel $x$ tel que $x^2={{a}}$.', 'Pour tout réel $x$, $x^2={{a}}$.', '$x^2={{a}}$.', 'Il existe un réel $x$ tel que $x={{a}}^2$.'],
                 [TOUS, SANS, AUTRE], [('a', '2..20')], [FIN20B, 'Une solution de l\'équation est un réel $x$ tel que $x^2={{a}}$.']),
        traduire('${{N}}$ est un multiple de ${{m}}$', ['Il existe un entier $k$ tel que ${{N}}={{m}}k$.', 'Pour tout entier $k$, ${{N}}={{m}}k$.', '${{N}}={{m}}k$.', 'Il existe un entier $k$ tel que ${{m}}={{N}}k$.'],
                 [TOUS, SANS, AUTRE], [('m', '6..12'), ('q', '7..15'), ('N', 'eval:m*q')], ['Être un multiple de ${{m}}$, c\'est être égal à ${{m}}$ fois un entier.', 'Cet entier existe, c\'est ${{q}}$ : « il existe ».']),
        traduire('on peut trouver un entier dont le double est égal au carré', ['Il existe un entier $n$ tel que $2n=n^2$.', 'Pour tout entier $n$, $2n=n^2$.', '$2n=n^2$.', 'Il existe un entier $n$ tel que $n=2n^2$.'],
                 [TOUS, SANS, AUTRE], [], [FIN20B, 'Le double de $n$ s\'écrit $2n$, son carré $n^2$.'])], delay=45)


def dire(proposition, options, messages, variables, etape):
    return qcm(f'Quelle phrase traduit la proposition « {proposition} » ?', options, 0, dict(enumerate(messages, 1)), variables, etape,
               '« Pour tout » veut dire « toujours » ; « il existe » veut dire « au moins un ».', melanger=True)


modele('O20c-vers-phrase', T20 % 3, 'Proposition vers phrase.', '2-215',
       [dire('pour tout réel $x$, $x^2+{{a}} > 0$', ['Le carré d\'un réel, augmenté de ${{a}}$, est toujours strictement positif.', 'Au moins un réel a un carré qui, augmenté de ${{a}}$, est strictement positif.', 'Tous les réels sont strictement positifs.', 'Le carré de la somme d\'un réel et de ${{a}}$ est toujours strictement positif.'],
             [('Il existe', '« Pour tout » parle de tous les réels.'), ('Propriété oubliée', 'La propriété porte sur le carré augmenté, pas sur le réel lui-même.'), ('Ordre des opérations', 'On calcule d\'abord le carré, puis on ajoute.')],
             [('a', '1..9')], ['« Pour tout » se dit « toujours ». $x^2+{{a}}$ est le carré de $x$, augmenté de ${{a}}$.']),
        dire('il existe un entier $n$ tel que $n^2={{a}}n$', ['Au moins un entier a un carré égal à ${{a}}$ fois lui-même.', 'Tous les entiers ont un carré égal à ${{a}}$ fois eux-mêmes.', 'Exactement un entier a un carré égal à ${{a}}$ fois lui-même.', 'Le carré d\'un entier est toujours un multiple de ${{a}}$.'],
             [('Pour tout', '« Il existe » ne parle pas de tous les entiers.'), ('Un seul', '« Il existe » veut dire « au moins un » : il peut y en avoir plusieurs.'), ('Autre propriété', 'Cette phrase dit autre chose, et elle parle de tous les entiers.')],
             [('a', '2..9')], ['« Il existe » se dit « au moins un ». Ici, $0$ et ${{a}}$ conviennent : il y en a même deux.']),
        dire('pour tout entier $n$, $n(n+1)$ est pair', ['Le produit de deux entiers consécutifs est toujours pair.', 'Il y a deux entiers consécutifs dont le produit est pair, et cela suffit.', 'La somme de deux entiers consécutifs est toujours paire.', 'Un entier multiplié par lui-même donne toujours un nombre pair.'],
             [('Il existe', '« Pour tout » parle de tous les entiers.'), ('Somme', 'L\'opération est une multiplication.'), ('Carré', 'Les deux facteurs sont différents : ils se suivent.')],
             [], ['$n$ et $n+1$ sont deux entiers consécutifs ; « pour tout » se dit « toujours ».'])], delay=50)

# --- 21. Négation ---------------------------------------------------------------------------------------------------------
NEG = QUANTI + ' > négation d\'une proposition'
H21 = 'La négation est vraie exactement quand la proposition est fausse.'
T21 = 'Écrire la négation d\'une proposition simple : cas %d'
SIGNES = [('>', '\\leqslant', '<'), ('<', '\\geqslant', '>'), ('\\geqslant', '<', '\\leqslant'), ('\\leqslant', '>', '\\geqslant')]


def nier(s, contraire, faux):
    return qcm(f'Soit $x$ un réel. Quelle est la négation de la proposition « $x {s} {{{{a}}}}$ » ?',
               [f'$x {contraire} {{{{a}}}}$', f'$x {faux} {{{{a}}}}$', f'$x {s} -{{{{a}}}}$', '$x\\neq{{a}}$'], 0,
               {1: ('Cas d\'égalité', 'Regarde le cas d\'égalité : il doit être dans une seule des deux propositions.'), 2: ('Opposé du nombre', 'On change le signe d\'inégalité, pas le nombre.'),
                3: ('Différent', 'Être différent n\'est pas la négation d\'une inégalité.')}, [('a', '2..12')],
               [f'${{{{a}}}}$ {"ne vérifie pas" if s in "<>" else "vérifie"} la proposition : il {"vérifie donc" if s in "<>" else "ne vérifie donc pas"} sa négation.', f'La négation est $x {contraire} {{{{a}}}}$.'], H21, melanger=True)


modele('O21a-nier-inegalite', T21 % 1, 'Une inégalité.', '2-211', [nier(*s) for s in SIGNES], combien=1, noeud=NEG, delay=30)


def nier_phrase(proposition, options, noms, variables, etape):
    return qcm(f'Quelle est la négation de la proposition « {proposition} » ?', options, 0, {i: (n, m) for i, (n, m) in enumerate(noms, 1)}, variables, [etape], H21, melanger=True)


PLUS = 'Cette propriété est plus précise que « ne pas être » : elle ne couvre pas tous les cas.'
modele('O21b-nier-phrase', T21 % 2, 'Une phrase.', '2-211',
       [nier_phrase('l\'entier $n$ est impair', ['L\'entier $n$ est pair.', 'L\'entier $n$ n\'est pas pair.', 'L\'entier $n$ est premier.', 'L\'entier $n$ est un multiple de $4$.'],
                    [('Même proposition', 'Un entier qui n\'est pas pair est impair : c\'est la proposition de départ.'), ('Autre propriété', 'Un nombre premier peut être impair.'), ('Trop précis', PLUS)], [], 'Un entier qui n\'est pas impair est pair.'),
        nier_phrase('l\'entier $n$ est un multiple de ${{m}}$', ['L\'entier $n$ n\'est pas un multiple de ${{m}}$.', 'L\'entier $n$ est un diviseur de ${{m}}$.', 'L\'entier $n$ est un multiple de $' + ev('m+1') + '$.', 'L\'entier $n$ est premier.'],
                    [('Diviseur', '« Diviseur » n\'est pas le contraire de « multiple ».'), ('Autre multiple', 'Un entier peut être un multiple des deux nombres à la fois.'), ('Trop précis', PLUS)], [('m', '4..9')], 'La négation dit seulement que $n$ n\'a pas cette propriété.'),
        nier_phrase('le quadrilatère $ABCD$ est un rectangle', ['Le quadrilatère $ABCD$ n\'est pas un rectangle.', 'Le quadrilatère $ABCD$ est un losange.', 'Le quadrilatère $ABCD$ n\'a aucun angle droit.', 'Aucun quadrilatère n\'est un rectangle.'],
                    [('Autre propriété', 'Un quadrilatère peut être à la fois un losange et un rectangle.'), ('Trop précis', PLUS), ('Tous les quadrilatères', 'La proposition ne parle que d\'un seul quadrilatère.')], [], 'La négation dit seulement que $ABCD$ n\'est pas un rectangle : il peut avoir un ou deux angles droits.'),
        nier_phrase('les droites $d$ et $d\'$ sont perpendiculaires', ['Les droites $d$ et $d\'$ ne sont pas perpendiculaires.', 'Les droites $d$ et $d\'$ sont parallèles.', 'Les droites $d$ et $d\'$ sont sécantes.', 'Les droites $d$ et $d\'$ ne se coupent pas.'],
                    [('Parallèles', PLUS), ('Autre propriété', 'Deux droites perpendiculaires sont sécantes elles aussi.'), ('Trop précis', PLUS)], [], 'Deux droites qui ne sont pas perpendiculaires peuvent être parallèles, ou se couper sans angle droit.')],
       combien=1, noeud=NEG, delay=40)

# --- 22. Vraie ou fausse ------------------------------------------------------------------------------------------------------
Q22 = 'Coche toutes les propositions vraies.'


def faux(message):
    return ('Proposition fausse', message)


H22 = 'Pour chaque proposition, cherche un nombre qui la rendrait fausse : essaie $0$, $1$, un négatif, un nombre entre $0$ et $1$.'
T22 = 'Dire si une proposition est vraie : cas %d'
modele('O22a-pour-tout', T22 % 1, 'Quatre « pour tout ».', '2-215',
       [cocher(Q22, ['Pour tout réel $x$, $x^2+{{a}} > 0$.', 'Pour tout entier $n$, $' + ev('2*b') + 'n$ est pair.', 'Pour tout réel $x$, $x^2 > 0$.', 'Pour tout entier $n$, $n+{{a}}$ est pair.'], [0, 1],
               {2: faux('Elle est fausse pour 0 : son carré est nul.'), 3: faux('Essaie avec deux entiers qui se suivent : un des deux résultats est impair.')}, [('a', '1..9'), ('b', '2..6')],
               ['Un carré est positif ou nul : $x^2+{{a}}$ est au moins égal à ${{a}}$. $' + ev('2*b') + 'n=2\\times{{b}}n$ est pair.', 'Contre-exemples : $0^2=0$ n\'est pas strictement positif ; pour $n=' + ev('a+1') + '$, $n+{{a}}=' + ev('2*a+1') + '$ est impair.'], H22),
        cocher(Q22, ['Pour tout réel $x$, $(x+{{a}})^2=x^2+' + ev('2*a') + 'x+' + ev('a^2') + '$.', 'Pour tout entier $n$, $3n+' + ev('3*b') + '$ est un multiple de $3$.', 'Pour tout réel $x$, $2x\\geqslant x$.', 'Pour tout entier naturel $n$, $n^2 > n$.'], [0, 1],
               {2: faux('Elle est fausse pour les nombres négatifs.'), 3: faux('Elle est fausse pour 0 et pour 1.')}, [('a', '2..9'), ('b', '2..6')],
               ['L\'égalité avec $(x+{{a}})^2$ est une identité remarquable. $3n+' + ev('3*b') + '=3(n+{{b}})$ est un multiple de $3$.', 'Contre-exemples : $2\\times(-1)=-2$ est plus petit que $-1$ ; $1^2=1$ n\'est pas strictement supérieur à $1$.'], H22),
        cocher(Q22, ['Pour tout entier naturel $n$, $n^2\\geqslant n$.', 'Pour tout réel $x$, $x < x+{{a}}$.', 'Pour tout réel $x$, $x^2\\geqslant x$.', 'Pour tout réel $x$, $-x\\leqslant0$.'], [0, 1],
               {2: faux('Elle est fausse pour les nombres strictement compris entre 0 et 1.'), 3: faux('L\'opposé d\'un nombre négatif est positif.')}, [('a', '1..9')],
               ['Pour $n=0$, $0\\geqslant0$ ; pour $n\\geqslant1$, multiplier $n$ par lui-même ne le diminue pas. Ajouter ${{a}}$ donne toujours un nombre plus grand.', 'Contre-exemples : $0{,}5^2=0{,}25$ est plus petit que $0{,}5$ ; pour $x=-1$, $-x=1$ est positif.'], H22)], delay=75)
H22B = 'Pour chaque proposition, cherche un nombre qui convient : un seul suffit.'
modele('O22b-il-existe', T22 % 2, 'Quatre « il existe ».', '2-412',
       [cocher(Q22, ['Il existe un réel $x$ tel que $x^2={{p}}$.', 'Il existe un entier à la fois pair et premier.', 'Il existe un réel $x$ tel que $x^2=-{{a}}$.', 'Il existe un entier $n$ tel que $2n=' + ev('2*b+1') + '$.'], [0, 1],
               {2: faux('Le carré d\'un réel n\'est jamais négatif.'), 3: faux('Le double d\'un entier est pair.')}, [('p', '2|3|5|7'), ('a', '1..9'), ('b', '3..12')],
               ['$\\sqrt{ {{p}} }$ a pour carré ${{p}}$. $2$ est pair et premier.', 'Un carré n\'est jamais négatif ; $' + ev('2*b+1') + '$ est impair, ce n\'est pas le double d\'un entier.'], H22B),
        cocher(Q22, ['Il existe un réel $x$ tel que $x^2 < x$.', 'Il existe un entier $n$ tel que $n^2=n$.', 'Il existe un entier $n$ tel que $n^2={{p}}$.', 'Il existe un réel $x$ tel que $x=x+{{a}}$.'], [0, 1],
               {2: faux('Ce nombre n\'est pas le carré d\'un entier.'), 3: faux('Ajouter un nombre non nul change toujours le résultat.')}, [('p', '3|5|7|11|13'), ('a', '1..9')],
               ['$0{,}5^2=0{,}25$ est plus petit que $0{,}5$. $1^2=1$.', '${{p}}$ n\'est pas le carré d\'un entier ; $x+{{a}}$ est toujours plus grand que $x$.'], H22B),
        cocher(Q22, ['Il existe un entier $n$ tel que ${{a}}n=' + ev('a*b') + '$.', 'Il existe un réel $x$ tel que $2x+{{c}}=0$.', 'Il existe un multiple de $4$ impair.', 'Il existe un entier strictement compris entre ${{a}}$ et $' + ev('a+1') + '$.'], [0, 1],
               {2: faux('Un multiple de 4 est toujours pair.'), 3: faux('Ces deux entiers se suivent : il n\'y a aucun entier entre eux.')}, [('a', '3..9'), ('b', '4..12'), ('c', '1|3|5|7')],
               ['$n={{b}}$ convient. $x=-' + ev('c/2', 'd') + '$ convient : ce n\'est pas un entier, mais c\'est un réel.', '$4k=2\\times2k$ est toujours pair ; ${{a}}$ et $' + ev('a+1') + '$ se suivent.'], H22B)], delay=75)
