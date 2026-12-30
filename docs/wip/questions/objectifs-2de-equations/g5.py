"""Écrit les 11 modèles neufs du groupe « Problèmes » (objectifs 21 à 24).

Usage : python3 docs/wip/questions/objectifs-2de-equations/g5.py scripts/questions/2de-objectifs-equations-problemes
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], AXCX, N)

# --- Énoncés ------------------------------------------------------------------------------------------------------------
SALLE = 'Une salle d\'escalade propose deux tarifs.\n\n- Tarif A : une carte à ${{a}}$ €, puis ${{p}}$ € par séance.\n- Tarif B : une carte à ${{b}}$ €, puis ${{q}}$ € par séance.\n\n'
CUVES = 'Une cuve contient ${{b}}$ L d\'eau et se vide de ${{p}}$ L par minute. Une autre contient ${{a}}$ L et se remplit de ${{q}}$ L par minute.\n\n'
SPECTACLE = 'Pour un spectacle, on a vendu ${{t}}$ places : des places enfant à ${{p}}$ € et des places adulte à ${{q}}$ €. La recette est de ${{s}}$ €.\n\n'
PARKING = 'Un parking contient ${{t}}$ véhicules : des motos à $2$ roues et des voitures à $4$ roues. On compte ${{s}}$ roues.\n\n'
# tarifs : B a la carte la plus chère et la séance la moins chère ; ils se valent pour n séances
V_TARIFS = [var('q', '4..7'), var('h', '2..4'), var('p', 'eval:q+h'), var('n', '5..12'), var('a', '5..15'), var('b', 'eval:a+h*n')]
V_CUVES = [var('p', '3..9'), var('q', '2..8'), var('n', '5..15'), var('a', '10..50'), var('b', 'eval:a+(p+q)*n')]
V_SPEC = [var('p', '4..8'), var('q', '9..15'), var('n', '15..60'), var('m', '20..70'), var('t', 'eval:n+m'), var('s', 'eval:p*n+q*m')]
V_PARK = [var('n', '5..20'), var('m', '10..40'), var('t', 'eval:n+m'), var('s', 'eval:2*n+4*m')]
J_TARIFS, J_CUVES = {'q': 5, 'h': 3, 'n': 7, 'a': 10}, {'p': 6, 'q': 4, 'n': 8, 'a': 30}
J_SPEC, J_PARK = {'p': 6, 'q': 10, 'n': 30, 'm': 45}, {'n': 8, 'm': 22}

# --- 21. Choisir l'équation ---------------------------------------------------------------------------------------------
H21 = 'Écris avec $x$ chaque quantité de l\'énoncé, puis cherche les deux qui sont égales.'
FIXE = ('Partie fixe multipliée', 'La quantité de départ ne dépend pas de $x$ : elle ne se multiplie pas par $x$.')


def traduire(enonce, x, juste, fausses, variables, etapes, conditions=None):
    """`fausses` : trois (équation, nom, message)."""
    return qcm(f'{enonce}{x} Quelle équation traduit ce problème ?', [f'${juste}$'] + [f'${f[0]}$' for f in fausses], 0, {i + 1: (n, m) for i, (_, n, m) in enumerate(fausses)}, variables,
               etapes + [f'L\'équation est ${juste}$.'], H21, conditions, melanger=True)


modele('O21a-deux-quantites', 'Choisir l\'équation qui traduit un problème : cas 1', 'Deux quantités qui évoluent et deviennent égales.', '2-279',
       [traduire(SALLE, 'On cherche le nombre $x$ de séances pour lequel les deux tarifs reviennent au même prix.', '{{a}}+{{p}}x={{b}}+{{q}}x',
                 [('({{a}}+{{p}})x=({{b}}+{{q}})x', *FIXE), ('{{a}}x+{{p}}={{b}}x+{{q}}', 'Rôles échangés', 'C\'est le prix d\'une séance qui se multiplie par le nombre de séances.'), ('{{p}}x={{q}}x', 'Carte oubliée', 'Tu as oublié le prix de la carte dans chaque tarif.')],
                 V_TARIFS, ['Pour $x$ séances, le tarif A revient à ${{a}}+{{p}}x$ euros.', 'Le tarif B revient à ${{b}}+{{q}}x$ euros.']),
        traduire(CUVES, 'On cherche au bout de combien de minutes, $x$, les deux cuves contiennent autant d\'eau.', '{{b}}-{{p}}x={{a}}+{{q}}x',
                 [('{{b}}+{{p}}x={{a}}+{{q}}x', 'Signe', 'La première cuve se vide : son contenu diminue.'), ('({{b}}-{{p}})x=({{a}}+{{q}})x', *FIXE), ('{{b}}x-{{p}}={{a}}x+{{q}}', 'Rôles échangés', 'C\'est le débit qui se multiplie par le nombre de minutes.')],
                 V_CUVES, ['Au bout de $x$ minutes, la première cuve contient ${{b}}-{{p}}x$ litres.', 'La seconde contient ${{a}}+{{q}}x$ litres.'])],
       [J_TARIFS, J_CUVES], delay=75)
RESTE = 'On ne connaît pas le nombre des autres : exprime-le avec le total et $x$.'
modele('O21b-total-reparti', 'Choisir l\'équation qui traduit un problème : cas 2', 'Un total réparti en deux sortes.', '2-279',
       [traduire(SPECTACLE, 'On note $x$ le nombre de places enfant.', '{{p}}x+{{q}}({{t}}-x)={{s}}',
                 [('{{p}}x+{{q}}x={{s}}', 'Même nombre pour les deux', RESTE), ('{{p}}({{t}}-x)+{{q}}x={{s}}', 'Sortes échangées', '$x$ est le nombre de places enfant : quel est leur prix ?'), ('{{p}}x+{{q}}(x-{{t}})={{s}}', 'Différence inversée', 'Le nombre des autres places est le total moins $x$, pas l\'inverse.')],
                 V_SPEC, ['Il y a $x$ places enfant et ${{t}}-x$ places adulte.', 'Elles rapportent ${{p}}x$ euros et ${{q}}({{t}}-x)$ euros.']),
        traduire(PARKING, 'On note $x$ le nombre de motos.', '2x+4({{t}}-x)={{s}}',
                 [('2x+4x={{s}}', 'Même nombre pour les deux', RESTE), ('2({{t}}-x)+4x={{s}}', 'Sortes échangées', '$x$ est le nombre de motos : combien de roues a une moto ?'), ('2x+4(x-{{t}})={{s}}', 'Différence inversée', 'Le nombre de voitures est le total moins $x$, pas l\'inverse.')],
                 V_PARK, ['Il y a $x$ motos et ${{t}}-x$ voitures.', 'Elles ont $2x$ roues et $4({{t}}-x)$ roues.'])],
       [J_SPEC, J_PARK], delay=75)
VR = [var('l', '3..12'), var('k', '2..9')]
modele('O21c-figure', 'Choisir l\'équation qui traduit un problème : cas 3', 'Le périmètre ou l\'aire d\'une figure.', '2-265',
       [traduire('La longueur d\'un rectangle mesure ${{k}}$ cm de plus que sa largeur. Son périmètre est ${{s}}$ cm.\n\n', 'On note $x$ sa largeur, en cm.', '2(x+x+{{k}})={{s}}',
                 [('x+x+{{k}}={{s}}', 'Demi-périmètre', 'Le périmètre compte deux largeurs et deux longueurs.'), ('x(x+{{k}})={{s}}', 'Aire', 'C\'est l\'aire que tu as écrite, pas le périmètre.'), ('2x+x+{{k}}={{s}}', 'Côté oublié', 'Le périmètre compte deux largeurs et deux longueurs.')],
                 VR + [var('s', 'eval:4*l+2*k')], ['La largeur est $x$ et la longueur est $x+{{k}}$.', 'Le périmètre est le double de leur somme.']),
        traduire('La longueur d\'un rectangle mesure ${{k}}$ cm de plus que sa largeur. Son aire est ${{s}}$ cm².\n\n', 'On note $x$ sa largeur, en cm.', 'x(x+{{k}})={{s}}',
                 [('2(x+x+{{k}})={{s}}', 'Périmètre', 'C\'est le périmètre que tu as écrit, pas l\'aire.'), ('x^2+{{k}}={{s}}', 'Parenthèse oubliée', 'La largeur multiplie toute la longueur.'), ('x\\times {{k}}={{s}}', 'Longueur mal traduite', '${{k}}$ cm est l\'écart entre les deux côtés, pas la longueur.')],
                 VR + [var('s', 'eval:l*(l+k)')], ['La largeur est $x$ et la longueur est $x+{{k}}$.', 'L\'aire est leur produit.']),
        traduire('On augmente de ${{k}}$ cm le côté d\'un carré. Le nouveau carré a pour aire ${{s}}$ cm².\n\n', 'On note $x$ le côté du premier carré, en cm.', '(x+{{k}})^2={{s}}',
                 [('x^2+{{k}}={{s}}', 'Aire augmentée', 'C\'est le côté qui augmente, pas l\'aire.'), ('x^2+{{k}}^2={{s}}', 'Carré d\'une somme', 'Il faut élever au carré tout le nouveau côté, pas chaque terme.'), ('4(x+{{k}})={{s}}', 'Périmètre', 'C\'est le périmètre que tu as écrit, pas l\'aire.')],
                 VR + [var('s', 'eval:(l+k)^2')], ['Le nouveau côté est $x+{{k}}$.', 'L\'aire est le carré du nouveau côté.'])],
       [{'l': 5, 'k': 3}] * 3, noeud=AXB, delay=75)

# --- 22. Résoudre un problème par une équation --------------------------------------------------------------------------
H22 = 'Choisis l\'inconnue, écris l\'équation, résous-la, puis vérifie avec l\'énoncé.'


def probleme(enonce, attendu, erreurs, variables, etapes, hint, conditions=None):
    return variation(enonce, variables, [case(attendu, [err(*e) for e in erreurs])], etapes, hint, conditions)


modele('O22a-deux-quantites', 'Résoudre un problème par une équation : cas 1', 'Deux quantités qui deviennent égales.', '2-279',
       [probleme(SALLE + 'Les deux tarifs reviennent au même prix pour $?$ séances.', '{{n}}', [('{{eval:a+p*n}}', 'Prix au lieu du nombre', 'C\'est le prix payé, pas le nombre de séances.'), ('{{eval:b-a}}', 'Calcul incomplet', 'C\'est l\'écart entre les cartes : il reste à le comparer à l\'écart entre les prix d\'une séance.')],
                 V_TARIFS, ['On note $x$ le nombre de séances : ${{a}}+{{p}}x={{b}}+{{q}}x$.', 'On regroupe : ${{h}}x={{eval:b-a}}$, donc $x={{n}}$.'], H22),
        probleme(CUVES + 'Les deux cuves contiennent autant d\'eau au bout de $?$ minutes.', '{{n}}', [('{{eval:a+q*n}}', 'Volume au lieu de la durée', 'C\'est le volume d\'eau dans chaque cuve, pas la durée.'), ('{{eval:b-a}}', 'Calcul incomplet', 'C\'est l\'écart au départ : de combien diminue-t-il chaque minute ?')],
                 V_CUVES, ['On note $x$ la durée en minutes : ${{b}}-{{p}}x={{a}}+{{q}}x$.', 'On regroupe : ${{eval:b-a}}={{eval:p+q}}x$, donc $x={{n}}$.'], H22)],
       [J_TARIFS, J_CUVES], delay=150)
modele('O22b-total-reparti', 'Résoudre un problème par une équation : cas 2', 'Un total réparti en deux sortes.', '2-279',
       [probleme(SPECTACLE + 'On a vendu $?$ places enfant.', '{{n}}', [('{{m}}', 'Autre sorte', 'C\'est le nombre de places adulte.'), ('{{eval:p*n}}', 'Recette au lieu du nombre', 'C\'est la recette des places enfant, pas leur nombre.')],
                 V_SPEC, ['On note $x$ le nombre de places enfant : ${{p}}x+{{q}}({{t}}-x)={{s}}$.', 'On développe : ${{eval:p-q}}x+{{eval:q*t}}={{s}}$.', 'Donc ${{eval:p-q}}x={{eval:s-q*t}}$ et $x={{n}}$.'], H22, ['n != m', 'p*n != m']),
        probleme(PARKING + 'Il y a $?$ motos.', '{{n}}', [('{{m}}', 'Autre sorte', 'C\'est le nombre de voitures.'), ('{{eval:2*n}}', 'Roues au lieu des motos', 'C\'est le nombre de roues des motos, pas le nombre de motos.')],
                 V_PARK, ['On note $x$ le nombre de motos : $2x+4({{t}}-x)={{s}}$.', 'On développe : $-2x+{{eval:4*t}}={{s}}$.', 'Donc $-2x={{eval:s-4*t}}$ et $x={{n}}$.'], H22, ['n != m', '2*n != m'])],
       [J_SPEC, J_PARK], delay=150)
modele('O22c-aire', 'Résoudre un problème par une équation : cas 3', 'Une aire : une des deux solutions est à écarter.', '2-281',
       [probleme('On augmente de ${{k}}$ cm le côté d\'un carré. Le nouveau carré a pour aire ${{eval:(l+k)^2}}$ cm².\n\nLe côté du premier carré mesure $?$ cm.', '{{l}}',
                 [('{{eval:l+k}}', 'Nouveau côté', 'C\'est le côté du nouveau carré : on demande celui du premier.'), ('{{eval:-l-2*k}}', 'Solution négative', 'Une longueur n\'est pas négative : garde l\'autre solution.')],
                 VR, ['On note $x$ le côté : $(x+{{k}})^2={{eval:(l+k)^2}}$.', 'Donc $x+{{k}}={{eval:l+k}}$ ou $x+{{k}}=-{{eval:l+k}}$, c\'est-à-dire $x={{l}}$ ou $x={{eval:-l-2*k}}$.', 'Une longueur est positive : le côté mesure ${{l}}$ cm.'], H22),
        probleme('Un rectangle est ${{k}}$ fois plus long que large. Son aire est ${{eval:k*l^2}}$ cm².\n\nSa largeur mesure $?$ cm.', '{{l}}',
                 [('{{eval:k*l}}', 'Longueur', 'C\'est la longueur du rectangle : on demande sa largeur.'), ('{{eval:l^2}}', 'Carré de la largeur', 'C\'est le carré de la largeur : il reste une étape.'), ('-{{l}}', 'Solution négative', 'Une longueur n\'est pas négative : garde l\'autre solution.')],
                 VR, ['On note $x$ la largeur : $x\\times {{k}}x={{eval:k*l^2}}$.', 'Donc $x^2={{eval:l^2}}$ : $x={{l}}$ ou $x=-{{l}}$.', 'Une longueur est positive : la largeur mesure ${{l}}$ cm.'], H22, ['k != l']),
        probleme('Un carré et un rectangle ont la même aire, qui n\'est pas nulle. Le rectangle a une largeur de ${{l}}$ cm, et sa longueur est ${{k}}$ fois le côté du carré.\n\nLe côté du carré mesure $?$ cm.', '{{eval:k*l}}',
                 [('0', 'Solution nulle', 'Le côté n\'est pas nul, puisque l\'aire ne l\'est pas : garde l\'autre solution.'), ('{{l}}', 'Largeur du rectangle', 'C\'est la largeur du rectangle : on demande le côté du carré.')],
                 VR, ['On note $x$ le côté : $x^2={{l}}\\times {{k}}x$, c\'est-à-dire $x^2={{eval:k*l}}x$.', 'Donc $x(x-{{eval:k*l}})=0$ : $x=0$ ou $x={{eval:k*l}}$.', 'L\'aire n\'est pas nulle : le côté mesure ${{eval:k*l}}$ cm.'], H22)],
       [{'l': 5, 'k': 3}] * 3, noeud=CARRE, delay=150)

# --- 23. Choisir l'inéquation -------------------------------------------------------------------------------------------
H23 = 'Écris avec $x$ la quantité dont parle la condition, puis choisis le symbole : la limite est-elle permise ?'
LARGE = 'La limite est permise : l\'inégalité est large.'
STRICTE = 'La limite n\'est pas permise : l\'inégalité est stricte.'
INVERSE = 'Relis la condition : la quantité doit-elle être plus petite ou plus grande que la limite ?'


def traduire_ineq(enonce, gauche, s, droite, gauche_faux, nom, message, variables, etape, droite_faux=None, conditions=None):
    """Autres choix : crochet, sens, expression fausse."""
    signe = SIGNES[s]
    juste = f'${gauche}{signe}{droite}$'
    return qcm(f'{enonce} Quelle inéquation traduit cette condition ?', [juste, f'${gauche}{SIGNES[s ^ 1]}{droite}$', f'${gauche}{SIGNES[retourne(s)]}{droite}$', f'${gauche_faux}{signe}{droite_faux or droite}$'], 0,
               {1: ('Large ou stricte', LARGE if s in (1, 3) else STRICTE), 2: ('Sens', INVERSE), 3: (nom, message)}, variables, [etape, (LARGE if s in (1, 3) else STRICTE), f'L\'inéquation est {juste}.'], H23, conditions, melanger=True)


VA = [var('a', '10..40'), var('p', '3..12'), var('n', '6..20'), var('r', '1..2'), var('s', 'eval:a+p*n+r')]
JA = {'a': 25, 'p': 8, 'n': 10, 'r': 1}
FIXE1 = ('Partie fixe multipliée', FIXE[1])
CHARIOT = 'Un chariot vide pèse ${{a}}$ kg. On y pose des cartons de ${{p}}$ kg. '
EPARGNE = 'Zoé a déjà ${{a}}$ €. Chaque semaine, Zoé met ${{p}}$ € de côté. '
BASSIN = 'Un bassin contient ${{a}}$ L d\'eau. On y verse ${{p}}$ L par minute. '
modele('O23a-une-limite', 'Choisir l\'inéquation qui traduit un problème : cas 1', 'Au plus, au moins, moins de, dépasser.', '2-278',
       [traduire_ineq(CHARIOT + 'Le tout doit peser au plus ${{s}}$ kg.\n\nOn note $x$ le nombre de cartons.', '{{a}}+{{p}}x', 1, '{{s}}', '({{a}}+{{p}})x', *FIXE1, VA, 'Avec $x$ cartons, le tout pèse ${{a}}+{{p}}x$ kg.'),
        traduire_ineq(EPARGNE + 'Il lui faut au moins ${{s}}$ €.\n\nOn note $x$ le nombre de semaines.', '{{a}}+{{p}}x', 3, '{{s}}', '({{a}}+{{p}})x', *FIXE1, VA, 'Au bout de $x$ semaines, Zoé a ${{a}}+{{p}}x$ euros.'),
        traduire_ineq(BASSIN + 'Il doit en contenir moins de ${{s}}$ L.\n\nOn note $x$ la durée en minutes.', '{{a}}+{{p}}x', 0, '{{s}}', '({{a}}+{{p}})x', *FIXE1, VA, 'Au bout de $x$ minutes, le bassin contient ${{a}}+{{p}}x$ litres.'),
        traduire_ineq('Un rectangle a une largeur de ${{l}}$ cm. Son périmètre doit dépasser ${{s}}$ cm.\n\nOn note $x$ sa longueur, en cm.', '2(x+{{l}})', 2, '{{s}}', 'x+{{l}}', 'Demi-périmètre', 'Le périmètre compte deux largeurs et deux longueurs.', [var('l', '3..12'), var('s', '40..80')], 'Le périmètre est $2(x+{{l}})$ cm.')],
       [JA, JA, JA, {'l': 5, 's': 46}], noeud=INEQ, delay=75)
A_, B_ = '{{a}}+{{p}}x', '{{b}}+{{q}}x'
ETAPE_T = 'Pour $x$ séances, le tarif A revient à $%s$ euros et le tarif B à $%s$ euros.' % (A_, B_)
AF, BF = '({{a}}+{{p}})x', '({{b}}+{{q}})x'
modele('O23b-deux-tarifs', 'Choisir l\'inéquation qui traduit un problème : cas 2', 'La comparaison de deux tarifs.', '2-278',
       [traduire_ineq(SALLE + 'On veut que le tarif B coûte moins cher que le tarif A. On note $x$ le nombre de séances.', B_, 0, A_, BF, *FIXE1, V_TARIFS, ETAPE_T, AF),
        traduire_ineq(SALLE + 'On veut que le tarif A ne coûte pas plus cher que le tarif B. On note $x$ le nombre de séances.', A_, 1, B_, AF, *FIXE1, V_TARIFS, ETAPE_T, BF),
        traduire_ineq(SALLE + 'On veut que le tarif A coûte plus cher que le tarif B. On note $x$ le nombre de séances.', A_, 2, B_, AF, *FIXE1, V_TARIFS, ETAPE_T, BF)],
       [J_TARIFS] * 3, noeud=INEQ, delay=75)

# --- 24. Résoudre un problème par une inéquation ------------------------------------------------------------------------
H24 = 'Écris l\'inéquation et résous-la. La réponse est un nombre entier : lequel convient ?'
TROP = 'Vérifie avec l\'énoncé : avec ce nombre, la limite est dépassée.'
PAS_ASSEZ = 'Vérifie avec l\'énoncé : avec ce nombre, la condition n\'est pas encore remplie.'
VP = [var('a', '10..40'), var('p', '4..12'), var('n', '6..20')]
RESTES = VP + [var('r', '1..3'), var('s', 'eval:a+p*n+r')]
EXACT = VP + [var('s', 'eval:a+p*n')]
JR, JE = {'a': 25, 'p': 8, 'n': 10, 'r': 3}, {'a': 25, 'p': 8, 'n': 10}
BORNE = '{{eval:(s-a)/p}}'
FIN_R = 'Cette fraction est comprise entre ${{n}}$ et ${{eval:n+1}}$'
modele('O24a-plus-grand-entier', 'Résoudre un problème par une inéquation : cas 1', 'Le plus grand entier qui convient.', '2-278',
       [probleme(CHARIOT + 'Le tout doit peser au plus ${{s}}$ kg.\n\nOn peut y poser au maximum $?$ cartons.', '{{n}}', [('{{eval:n+1}}', 'Un de trop', TROP), ('{{eval:n-1}}', 'Un de moins', 'On peut encore en ajouter un : vérifie avec l\'énoncé.')],
                 RESTES, ['On note $x$ le nombre de cartons : ${{a}}+{{p}}x\\leqslant {{s}}$.', 'Donc $x\\leqslant %s$.' % BORNE, FIN_R + ' : on peut poser au maximum ${{n}}$ cartons.'], H24),
        probleme(BASSIN + 'Il doit en contenir moins de ${{s}}$ L.\n\nOn peut verser pendant au maximum $?$ minutes entières.', '{{eval:n-1}}', [('{{n}}', 'Limite atteinte', 'Avec ce nombre, on atteint exactement la limite, qui n\'est pas permise.'), ('{{eval:n+1}}', 'Trop grand', TROP)],
                 EXACT, ['On note $x$ la durée en minutes : ${{a}}+{{p}}x<{{s}}$.', 'Donc $x<{{n}}$.', 'Le plus grand entier strictement inférieur à ${{n}}$ est ${{eval:n-1}}$.'], H24)],
       [JR, JE], noeud=INEQ, delay=150)
modele('O24b-plus-petit-entier', 'Résoudre un problème par une inéquation : cas 2', 'Le plus petit entier qui convient.', '2-278',
       [probleme(EPARGNE + 'Il lui faut au moins ${{s}}$ €.\n\nIl lui faut au minimum $?$ semaines.', '{{eval:n+1}}', [('{{n}}', 'Un de moins', PAS_ASSEZ), ('{{eval:n+2}}', 'Un de trop', 'La condition est remplie une semaine plus tôt : vérifie avec l\'énoncé.')],
                 RESTES, ['On note $x$ le nombre de semaines : ${{a}}+{{p}}x\\geqslant {{s}}$.', 'Donc $x\\geqslant %s$.' % BORNE, FIN_R + ' : il faut au minimum ${{eval:n+1}}$ semaines.'], H24),
        probleme(EPARGNE + 'Zoé veut dépasser ${{s}}$ €.\n\nIl lui faut au minimum $?$ semaines.', '{{eval:n+1}}', [('{{n}}', 'Limite atteinte', 'Avec ce nombre, la somme est atteinte exactement, elle n\'est pas dépassée.'), ('{{eval:n-1}}', 'Trop petit', PAS_ASSEZ)],
                 EXACT, ['On note $x$ le nombre de semaines : ${{a}}+{{p}}x>{{s}}$.', 'Donc $x>{{n}}$.', 'Le plus petit entier strictement supérieur à ${{n}}$ est ${{eval:n+1}}$.'], H24)],
       [JR, JE], noeud=INEQ, delay=150)
Q24 = SALLE + 'Le tarif B coûte moins cher que le tarif A à partir de $?$ séances.'
modele('O24c-entre-deux-tarifs', 'Résoudre un problème par une inéquation : cas 3', 'À partir de combien un tarif devient-il plus avantageux ?', '2-278',
       [probleme(Q24, '{{eval:n+1}}', [('{{n}}', 'Égalité', 'Pour ce nombre de séances, les deux tarifs reviennent au même prix.'), ('{{eval:n-1}}', 'Trop petit', PAS_ASSEZ)],
                 V_TARIFS, ['On note $x$ le nombre de séances : ${{b}}+{{q}}x<{{a}}+{{p}}x$.', 'On regroupe : ${{eval:b-a}}<{{h}}x$, donc $x>{{n}}$.', 'Le plus petit entier strictement supérieur à ${{n}}$ est ${{eval:n+1}}$.'], H24),
        probleme(Q24, '{{eval:n+1}}', [('{{n}}', 'Un de moins', 'Pour ce nombre de séances, le tarif A est encore le moins cher.'), ('{{eval:n+2}}', 'Un de trop', 'Le tarif B est déjà moins cher une séance plus tôt : vérifie.')],
                 [var('q', '4..7'), var('h', '3..5'), var('p', 'eval:q+h'), var('n', '5..12'), var('r', '1..2'), var('a', '5..15'), var('b', 'eval:a+h*n+r')],
                 ['On note $x$ le nombre de séances : ${{b}}+{{q}}x<{{a}}+{{p}}x$.', 'On regroupe : ${{eval:b-a}}<{{h}}x$, donc $x>{{eval:(b-a)/h}}$.', FIN_R + ' : il faut ${{eval:n+1}}$ séances.'], H24)],
       [J_TARIFS, {'q': 5, 'h': 4, 'n': 7, 'a': 10, 'r': 1}], noeud=INEQ, delay=150)
