"""Groupe « Proportionnalité » : O10a, O10b, O11a, O11b, O12a, O13a.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions-lineaires/g3.py scripts/questions/3e-objectifs-fonctions-lineaires-proportionnalite
"""
import sys

from lineaire import *  # noqa: F403

modele = groupe(sys.argv[1], LIN)

# --- O10a : situations décrites en phrases -------------------------------------------------------------------------
COCHE = 'Coche les grandeurs données par une fonction linéaire de $x$.'
H10 = 'La grandeur est-elle toujours égale à un même nombre fois $x$ ? Vérifie aussi ce qu\'elle vaut pour $x=0$.'
FIXE = ('Partie fixe', 'Une partie fixe s\'ajoute : pour $x=0$, on ne trouve pas zéro.')
AIRE = ('Aire', 'Quand le côté double, l\'aire ne double pas : elle est multipliée par quatre.')
modele('O10a-situations', 'Dire si une situation se traduit par une fonction linéaire : cas 1', 'Situations décrites par une phrase.', '3-043', [
    cocher(COCHE, ['Le prix de $x$ kg de pommes à ${{a}}$ euros le kilogramme.', 'La distance parcourue en $x$ heures à ${{v}}$ kilomètres par heure.',
                   'Le prix de $x$ séances de cinéma à ${{b}}$ euros la séance, avec une carte à ${{c}}$ euros.', 'L\'aire d\'un carré de côté $x$ cm.'], [0, 1], {2: FIXE, 3: AIRE},
           [var('a', '2..5'), var('v', '60|70|80|90'), var('b', '4..7'), var('c', '10|15|20')],
           ['Le prix des pommes est ${{a}}\\times x$ et la distance est ${{v}}\\times x$ : ce sont des fonctions linéaires.', 'Le cinéma coûte ${{b}}x+{{c}}$ : la carte s\'ajoute.', 'L\'aire du carré est $x^2$, et non un nombre fixe fois $x$.'], H10),
    cocher(COCHE, ['Le périmètre d\'un carré de côté $x$ cm.', 'La masse de $x$ boîtes identiques de ${{a}}$ kg chacune.',
                   'Le prix d\'une course en taxi de $x$ km, à ${{b}}$ euros le kilomètre après ${{c}}$ euros de prise en charge.', 'L\'âge de Léa dans $x$ années, si elle a ${{g}}$ ans aujourd\'hui.'], [0, 1],
           {2: FIXE, 3: ('Âge', 'Chaque année ajoute un an à son âge, mais pour $x=0$ elle a déjà un âge.')},
           [var('a', '2..6'), var('b', '2|3'), var('c', '4..8'), var('g', '11..15')],
           ['Le périmètre est $4\\times x$ et la masse est ${{a}}\\times x$ : ce sont des fonctions linéaires.', 'Le taxi coûte ${{b}}x+{{c}}$ : la prise en charge s\'ajoute.', 'L\'âge de Léa sera $x+{{g}}$ : on ajoute, on ne multiplie pas.'], H10),
    cocher(COCHE, ['Le volume d\'eau dans une cuve vide que l\'on remplit pendant $x$ minutes, à ${{a}}$ litres par minute.', 'La distance réelle, en kilomètres, pour $x$ cm sur une carte où $1$ cm représente ${{b}}$ km.', 'Le périmètre d\'un triangle équilatéral de côté $x$ cm.',
                   'Le volume d\'eau dans une cuve qui contient ${{c}}$ litres et que l\'on remplit pendant $x$ minutes, à ${{a}}$ litres par minute.'], [0, 1, 2], {3: FIXE},
           [var('a', '8..15'), var('b', '2..5'), var('c', '50|80|100')],
           ['La cuve vide reçoit ${{a}}\\times x$ litres, la distance réelle est ${{b}}\\times x$ et le périmètre est $3\\times x$ : ce sont des fonctions linéaires.', 'L\'autre cuve contient ${{a}}x+{{c}}$ litres : l\'eau de départ s\'ajoute.'], H10),
], [{'a': 3, 'v': 80, 'b': 5, 'c': 20}, {'a': 4, 'b': 2, 'c': 6, 'g': 14}, {'a': 12, 'b': 5, 'c': 80}], delay=60)

# --- O10b : un tableau de relevés (en hauteur : la 4e valeur serait cachée sur téléphone) ------------------------------
H10B = 'Divise chaque nombre de droite par celui de gauche. Que remarques-tu ?'


def releve(contexte, gauche, droite, quotient, xs, ys, juste, variables, conditions=None):
    t = f'| {gauche} | {droite} |\n|---|---|\n' + '\n'.join(f'| ${x}$ | ${y}$ |' for x, y in zip(xs, ys))
    options = [f'Oui, car {quotient} donne toujours le même nombre', f'Oui, car {droite.split(" (")[0].lower()} augmente régulièrement', f'Non, car {quotient} ne donne pas toujours le même nombre', 'Non, car on n\'ajoute pas toujours le même nombre']
    options = [o.replace('car prix', 'car le prix').replace('car distance', 'car la distance') for o in options]
    EGAUX = ('Quotients', 'Calcule les trois quotients : ils ne sont pas tous égaux.') if juste == 2 else ('Quotients', 'Calcule les trois quotients : ils sont tous égaux.')
    AJOUTE = ('Raisonnement par addition', 'Ce n\'est pas ce qu\'on ajoute qui compte : compare les quotients.')
    erreurs = {0: EGAUX, 1: AJOUTE, 2: EGAUX, 3: AJOUTE}
    fin = 'Les trois quotients sont égaux à ${{a}}$ : c\'est une fonction linéaire, de coefficient ${{a}}$.' if juste == 0 else 'Les quotients ne sont pas tous égaux : ce n\'est pas une fonction linéaire.'
    return variation(f'{contexte}\n\n{t}\n\nCes relevés peuvent-ils venir d\'une fonction linéaire ?\n\n' + choix(options, melanger=False), variables,
                     [case(str(juste), [err(str(i), *erreurs[i]) for i in range(4) if i != juste])],
                     ['On calcule les quotients.', *['$%s\\div%s=%s$' % (y, x, q) for x, y, q in zip(xs, ys, quotients(xs, juste))], fin], H10B, conditions)


def quotients(xs, juste):
    return ['{{a}}'] * 3 if juste == 0 else QUOTIENTS[0]


QUOTIENTS = [None]
PRIX = ('Un magasin affiche ces prix.', 'Masse (kg)', 'Prix (euros)', 'le prix divisé par la masse')
TRAJET = ('On relève la distance parcourue par un cycliste.', 'Durée (h)', 'Distance (km)', 'la distance divisée par la durée')
v = [releve(*PRIX, ['2', '3', '7'], ['{{eval:2*a}}', '{{eval:3*a}}', '{{eval:7*a}}'], 0, [var('a', '3..9')]),
     releve(*TRAJET, ['2', '5', '6'], ['{{eval:2*a}}', '{{eval:5*a}}', '{{eval:6*a}}'], 0, [var('a', '14..19')])]
QUOTIENTS[0] = ['{{eval:a+b}}', '{{eval:a+b/2;d}}', '{{eval:a+b/4;d}}']
v.append(releve(*PRIX, ['1', '2', '4'], ['{{eval:a+b}}', '{{eval:2*a+b}}', '{{eval:4*a+b}}'], 2, [var('a', '2..6'), var('b', '2..5')]))
QUOTIENTS[0] = ['{{eval:a+2*b}}', '{{eval:a+b}}', '{{eval:a+b/2;d}}']
v.append(releve(*TRAJET, ['1', '2', '4'], ['{{eval:a+2*b}}', '{{eval:2*a+2*b}}', '{{eval:4*a+2*b}}'], 2, [var('a', '12..18'), var('b', '1..3')]))
modele('O10b-releves', 'Dire si une situation se traduit par une fonction linéaire : cas 2', 'Relevés dans un tableau.', '3-043', v, [{'a': 4}, {'a': 15}, {'a': 3, 'b': 2}, {'a': 15, 'b': 2}], delay=60)

# --- O11a, O11b : écrire la fonction ------------------------------------------------------------------------------------
H11 = 'Calcule la valeur pour $2$, puis pour $3$ : par quel nombre multiplies-tu à chaque fois ?'
H11B = 'Cherche d\'abord la valeur pour une seule unité, puis multiplie-la par $x$.'
PLUS = ('Addition', 'Chaque unité de plus compte autant : on multiplie, on n\'ajoute pas.')
SEUL = ('x oublié', 'Il manque $x$ : ce nombre est la valeur pour une seule unité.')
DIV = ('Division', 'Plus $x$ est grand, plus le résultat est grand : on multiplie par $x$.')


def unite(texte, co, variables, etape):
    return variation(texte + '\n\n$f(x)=?$', variables, [expression(co + 'x', [err('x+' + co, *PLUS), err(co, *SEUL), err('\\frac{ ' + co + ' }{x}', *DIV)])], [etape, 'Donc $f(x)=' + co + 'x$.'], H11)


modele('O11a-valeur-d-une-unite', 'Écrire la fonction linéaire d\'une situation : cas 1', 'Valeur donnée pour une unité.', '3-043', [
    unite('Le fromage coûte ${{eval:c/2;d}}$ euros le kilogramme. On note $f(x)$ le prix, en euros, de $x$ kg de fromage.', '{{eval:c/2;d}}', [var('c', '21|23|25|27|29|31')], 'Pour $x$ kg, on paie $x$ fois le prix d\'un kilogramme.'),
    unite('Un train roule à la vitesse constante de ${{v}}$ kilomètres par heure. On note $f(x)$ la distance, en kilomètres, qu\'il parcourt en $x$ heures.', '{{v}}', [var('v', '80|90|110|120|140|160')], 'En $x$ heures, il parcourt $x$ fois la distance parcourue en une heure.'),
    unite('Un polygone a ${{n}}$ côtés de même longueur. On note $f(x)$ son périmètre quand chaque côté mesure $x$.', '{{n}}', [var('n', '3..10')], 'Le périmètre est la somme de ${{n}}$ longueurs égales à $x$.'),
], [{'c': 25}, {'v': 90}, {'n': 5}], delay=45)


def plusieurs(texte, variables, unites):
    """{{m}} unités donnent {{t}} ; le coefficient est c/2."""
    return variation(texte + '\n\n$f(x)=?$', [*variables, var('t', 'eval:m*c/2')], [expression('{{eval:c/2;d}}x', [
        err('{{eval:t;d}}x', 'Valeur totale', 'Ce nombre est la valeur pour plusieurs unités : cherche-la pour une seule.'),
        err('\\frac{x}{ {{eval:c/2;d}} }', 'Quotient renversé', 'Tu as renversé le quotient : on divise la valeur totale par le nombre d\'unités.'),
        err('{{eval:c/2;d}}', *SEUL)])],
        ['Pour %s, on divise : ${{eval:t;d}}\\div{{m}}={{eval:c/2;d}}$.' % unites, 'Donc $f(x)={{eval:c/2;d}}x$.'], H11B)


modele('O11b-valeur-de-plusieurs-unites', 'Écrire la fonction linéaire d\'une situation : cas 2', 'Valeur donnée pour plusieurs unités.', '3-043', [
    plusieurs('${{m}}$ kg de cerises coûtent ${{eval:t;d}}$ euros, et le prix est proportionnel à la masse. On note $f(x)$ le prix, en euros, de $x$ kg de cerises.', [var('m', '3..6'), var('c', '9|11|13|15')], 'un seul kilogramme'),
    plusieurs('En ${{m}}$ minutes, un robinet au débit constant verse ${{eval:t;d}}$ litres d\'eau. On note $f(x)$ le volume, en litres, versé en $x$ minutes.', [var('m', '4..8'), var('c', '15|17|19|21|24')], 'une seule minute'),
    plusieurs('Une machine fabrique toujours le même nombre de pièces par heure. En ${{m}}$ heures, elle en fabrique ${{eval:t;d}}$. On note $f(x)$ le nombre de pièces fabriquées en $x$ heures.', [var('m', '3..8'), var('c', '60|70|80|90|110')], 'une seule heure'),
], [{'m': 3, 'c': 9}, {'m': 4, 'c': 15}, {'m': 5, 'c': 80}], delay=60)

# --- O12a : problème, formule non donnée ------------------------------------------------------------------------------------
H12 = 'Cherche la fonction linéaire de la situation : quelle est la valeur pour une seule unité ?'
ECART = ('Raisonnement par addition', 'Tu as ajouté ou retiré un écart : les deux grandeurs sont proportionnelles, on multiplie.')


def probleme(texte, q1, q2, unite_, variables, conditions=()):
    """{{m}} unités donnent {{eval:a*m}} ; on demande la valeur pour {{n}}, puis combien donnent {{eval:a*r}}."""
    return variation(f'{texte}\n\n{q1}\n\n{q2}', [var('m', '2..5'), var('n', '6..9'), var('r', '10..15'), *variables], [
        nombre('{{eval:a*n}}', [err('{{eval:a*m+n-m}}', *ECART), err('{{eval:a*m*n}}', 'Valeur totale', 'Tu as multiplié la valeur du départ : cherche d\'abord celle d\'une seule unité.')]),
        nombre('{{r}}', [err('{{eval:a*a*r}}', 'Image calculée', 'Ce nombre est déjà le résultat : il faut le diviser, pas le multiplier.'), err('{{eval:a*r-a*m+m}}', *ECART)])],
        ['Pour ' + unite_ + ', on trouve ${{eval:a*m}}\\div{{m}}={{a}}$ : la fonction est $f(x)={{a}}x$.', '$f({{n}})={{a}}\\times{{n}}={{eval:a*n}}$.', 'On résout ${{a}}x={{eval:a*r}}$ : $x={{eval:a*r}}\\div{{a}}={{r}}$.'],
        H12, list(conditions))


modele('O12a-probleme-formule-a-trouver', 'Résoudre un problème avec une fonction linéaire', 'Formule à trouver.', '3-043', [
    probleme('Pour ${{m}}$ crêpes, une recette demande ${{eval:a*m}}$ grammes de farine. La masse de farine est proportionnelle au nombre de crêpes.', 'Pour ${{n}}$ crêpes, il faut $?$ grammes de farine.', 'Avec ${{eval:a*r}}$ grammes de farine, on fait $?$ crêpes.', 'une seule crêpe', [var('a', '20|25|30|40')]),
    probleme('En ${{m}}$ minutes, une imprimante sort ${{eval:a*m}}$ pages, toujours au même rythme.', 'En ${{n}}$ minutes, elle sort $?$ pages.', 'Pour sortir ${{eval:a*r}}$ pages, il lui faut $?$ minutes.', 'une seule minute', [var('a', '12..25')]),
    probleme('Une voiture roule à vitesse constante. Avec ${{m}}$ litres d\'essence, elle parcourt ${{eval:a*m}}$ km.', 'Avec ${{n}}$ litres, elle parcourt $?$ kilomètres.', 'Pour parcourir ${{eval:a*r}}$ km, il lui faut $?$ litres.', 'un seul litre', [var('a', '12..19')]),
], [{'m': 4, 'n': 7, 'r': 12, 'a': 25}, {'m': 3, 'n': 8, 'r': 11, 'a': 15}, {'m': 5, 'n': 8, 'r': 14, 'a': 16}], delay=75)

# --- O13a : égalité de Thalès sur le graphique. H et K : pieds des verticales (pas de A′ à taper) -------------------------------
MORCEAU = ('Morceau pris pour un côté', 'Ce segment n\'est pas un côté d\'un des deux triangles. Pars toujours de l\'origine.')
COTE = ('Mauvais côté', 'Ces deux côtés ne se correspondent pas : compare deux côtés portés par la même droite, ou les deux côtés verticaux.')
TRIPLE = '$$\\dfrac{OA}{OB} = \\dfrac{OH}{OK} = \\dfrac{AH}{BK}$$'


def thales(egalite, cases):
    return variation('La droite $\\mathcal{D}$ représente une situation de proportionnalité. $A$ et $B$ sont deux de ses points. $H$ et $K$ sont sur l\'axe des abscisses, à la verticale de $A$ et de $B$.\n\n'
                     + courbe('-1 ; {{eval:r+1}}', '-1 ; {{eval:ceil(q*r/p)+1}}', 'f(x) = ({{q}})/({{p}})*x   bleu   nom=\\mathcal{D}\npoints: O(0 ; 0), A({{p}} ; {{q}}), B({{r}} ; {{q}}*{{r}}/{{p}}), H({{p}} ; 0), K({{r}} ; 0)\nasymptotes: x={{p}} ; x={{r}}',
                              'Droite D passant par l\'origine O, points A et B de D, H et K sur l\'axe des abscisses ; verticales en pointillé.')
                     + '\n\nComplète l\'égalité donnée par le théorème de Thalès.\n\n$$' + egalite + '$$',
                     [var('p', '2..4'), var('q', '2..4'), var('r', '6..8')], [case(a, [err(x, *m) for x, m in f]) for a, f in cases],
                     ['Les droites $(AH)$ et $(BK)$ sont parallèles, car elles sont perpendiculaires au même axe. Les triangles $OAH$ et $OBK$ ont donc leurs côtés proportionnels.', TRIPLE], 'Repère les deux triangles $OAH$ et $OBK$ : chaque quotient compare un côté du petit et le côté correspondant du grand.', ['q*r/p < 11'])


modele('O13a-egalite-de-thales', 'Écrire une égalité de Thalès sur un graphique de proportionnalité', 'Longueurs à écrire.', '3-037', [
    thales('\\dfrac{OA}{?} = \\dfrac{?}{OK} = \\dfrac{AH}{?}', [('OB', [('AB', MORCEAU), ('OK', COTE)]), ('OH', [('HK', MORCEAU), ('OA', COTE)]), ('BK', [('OK', COTE), ('OB', COTE)])]),
    thales('\\dfrac{?}{OB} = \\dfrac{OH}{?} = \\dfrac{?}{BK}', [('OA', [('AB', MORCEAU), ('OH', COTE)]), ('OK', [('HK', MORCEAU), ('OB', COTE)]), ('AH', [('OH', COTE), ('OA', COTE)])]),
    thales('\\dfrac{OH}{?} = \\dfrac{AH}{?}', [('OK', [('HK', MORCEAU), ('OB', COTE)]), ('BK', [('OK', COTE), ('OB', COTE)])]),
], [{'p': 2, 'q': 3, 'r': 6}, {'p': 4, 'q': 3, 'r': 8}, {'p': 3, 'q': 2, 'r': 6}], noeud=CAR, delay=60)
