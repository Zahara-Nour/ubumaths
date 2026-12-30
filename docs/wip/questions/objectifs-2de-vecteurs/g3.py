"""Écrit les 11 modèles neufs du groupe « Coordonnées d'un vecteur » (objectifs 11 à 15).

Usage : python3 docs/wip/questions/objectifs-2de-vecteurs/g3.py scripts/questions/2de-objectifs-vecteurs-coordonnees
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], COORD, N)
U, W = '\\vec{u}', '\\vec{v}'
VIDE = '\\begin{pmatrix}?\\\\?\\end{pmatrix}'


def calcul(enonce, vecteur, x, y, erreurs, variables, etapes, hint, conditions=(), est_point=False):
    cases, conds = couple(x, y, erreurs)
    trou = f'$${vecteur}(?\\,;\\,?)$$' if est_point else f'$${vecteur}{VIDE}$$'
    return variation(enonce + '\n\n' + trou, variables, cases, etapes, hint, list(conditions) + conds)


# --- Objectif 11 : lire les coordonnées ---------------------------------------------------------------------
def lire(horizontal):
    a, b = ('a', '0') if horizontal else ('0', 'a')
    corps = (f'vecteur({E(a)}, {E(b)}, ancre=({{{{xa}}}}, {{{{ya}}}}))\n'
             + (f'texte({E("xa+a/2", "d")}, {E("ya+0.6", "d")}, "u⃗")' if horizontal else f'texte({E("xa+0.6", "d")}, {E("ya+a/2", "d")}, "u⃗")'))
    fig = ('```figure\nfenetre: -6 ; 6 ; -6 ; 6\naxes: oui\ngrille: 1\ntaille: moyenne\n'
           'description: Repère gradué de 1 en 1, de −6 à 6, et une flèche qui représente le vecteur u.\n---\n' + corps + '\n```')
    ech = 'Coordonnées échangées', 'La première coordonnée est le déplacement horizontal, la seconde le déplacement vertical.'
    signe = 'Signe', 'Regarde le sens de la flèche : vers la gauche ou vers le bas, la coordonnée est négative.'
    droite, haut = E('abs(a)'), 'à droite' if horizontal else 'vers le haut'
    bas = 'à gauche' if horizontal else 'vers le bas'
    return variation('Donne les coordonnées du vecteur $\\vec{u}$.\n\n' + fig + f'\n\n$${U}{VIDE}$$',
                     [var('a', '2..6;±'), var('xa', '-5..5'), var('ya', '-5..5')],
                     [nombre(E('a'), [err('0', *ech), err(E('-a'), *signe)]), nombre('0', [err(E('a'), *ech)])] if horizontal
                     else [nombre('0', [err(E('a'), *ech)]), nombre(E('a'), [err('0', *ech), err(E('-a'), *signe)])],
                     [f'De l\'origine à l\'extrémité, on avance de ${droite}$ {{{{if:a>0|{haut}|{bas}}}}}, sans {"monter ni descendre" if horizontal else "aller à droite ni à gauche"} : ${U}{col(E(a), E(b))}$.'],
                     'Pars de l\'origine de la flèche : de combien avances-tu horizontalement, puis verticalement ?',
                     ['abs(xa+a) <= 5', 'ya != 0', 'xa != 0'] if horizontal else ['abs(ya+a) <= 5', 'xa != 0', 'ya != 0'])


modele('O11a-lire-coordonnee-nulle', 'Lire les coordonnées d\'un vecteur : cas 1', 'Flèche horizontale ou verticale.', '2-299',
       [lire(True), lire(False)], [{'a': -4, 'xa': 2, 'ya': 3}, {'a': 3, 'xa': -2, 'ya': 1}], delay=30)


def base(formule, x, y, variables, erreurs_x, erreurs_y, etape):
    return variation(REPERE + f'le vecteur ${U}={formule}$.\n\nDonne ses coordonnées.\n\n$${U}{VIDE}$$', variables, [nombre(x, erreurs_x), nombre(y, erreurs_y)],
                     [etape + f' : ${U}{col(x, y)}$.'], 'La première coordonnée est le nombre devant $\\vec{i}$, la seconde le nombre devant $\\vec{j}$.')


ECH = 'Coordonnées échangées', 'La première coordonnée va avec $\\vec{i}$, la seconde avec $\\vec{j}$ : regarde l\'ordre.'
modele('O11b-lire-avec-i-et-j', 'Lire les coordonnées d\'un vecteur : cas 2', 'Vecteur écrit avec i et j.', '2-434',
       [base('{{b}}\\vec{j}', '0', '{{b}}', [var('b', '2..9;±')], [err('{{b}}', *ECH)], [err('0', *ECH)], 'Il n\'y a pas de $\\vec{i}$, sa coordonnée est $0$'),
        base('{{b}}\\vec{j}{{a;+}}\\vec{i}', '{{a}}', '{{b}}', [var('b', '2..9;±'), var('a', '2..9;±')], [err('{{b}}', *ECH), err('{{eval:-a}}', 'Signe', 'Recopie le nombre avec son signe.')],
             [err('{{a}}', *ECH), err('{{eval:-b}}', 'Signe', 'Recopie le nombre avec son signe.')], 'Le nombre devant $\\vec{i}$ est ${{a}}$, celui devant $\\vec{j}$ est ${{b}}$'),
        base('{{b}}\\vec{j}-\\vec{i}', '-1', '{{b}}', [var('b', '2..9;±')],
             [err('0', 'Nombre non écrit', 'Aucun nombre n\'est écrit devant $\\vec{i}$, mais $-\\vec{i}$ veut dire $-1$ fois $\\vec{i}$.'), err('1', 'Signe', 'Recopie le nombre avec son signe.'), err('{{b}}', *ECH)],
             [err('-1', *ECH)], 'On a $-\\vec{i}=(-1)\\,\\vec{i}$')],
       [{'b': -4}, {'b': 2, 'a': -3}, {'b': 5}], delay=30)

# --- Objectif 12 : représenter ------------------------------------------------------------------------------
P2 = [var('xa', '-4..4'), var('ya', '-4..4')]
GEN, HOR, VERT = ([var('a', '1..5;±'), var('b', '1..5;±')], ['abs(a) != abs(b)']), ([var('a', '2..5;±'), var('b', '0')], ['ya != 0']), ([var('a', '0'), var('b', '2..5;±')], ['xa != 0'])
DESC = 'Repère gradué de 1 en 1, de −6 à 6 ; le point '


def gestes(vi, jeu, juste, fausses):
    return [spec('juste', vi, juste, 'correct', jeu)] + [spec(d, vi, r, 'incorrect', jeu) for d, r in fausses.items()]


def representer(genre, vers):
    variables, conditions = genre
    n, s = ('B', '-') if vers else ('A', '+')
    x, y = f'xa{s}a', f'ya{s}b'
    quoi = f'd\'extrémité ${n}$ du vecteur ${U}{col("{{a}}", "{{b}}")}$ : place son origine.' if vers else f'd\'origine ${n}$ du vecteur ${U}{col("{{a}}", "{{b}}")}$ : place son extrémité.'
    return variation('Trace le représentant ' + quoi + '\n\n' + repere([pt(n, 'xa', 'ya')], f'tracer: vecteur u = ({{{{a}}}} ; {{{{b}}}}) {"vers" if vers else "depuis"} {n}', DESC + n + '.'),
                     P2 + variables, [],
                     [f'La flèche arrive en ${n}$ : on fait le déplacement à l\'envers à partir de ${n}$.' if vers else f'À partir de ${n}$, on avance de ${{{{a}}}}$ horizontalement et de ${{{{b}}}}$ verticalement.',
                      f'L\'{"origine" if vers else "extrémité"} est le point de coordonnées $({E(x)}\\,;\\,{E(y)})$.'],
                     f'La flèche doit arriver en ${n}$, pas en partir : d\'où vient-elle ?' if vers else 'Le premier nombre est le déplacement horizontal, le second le déplacement vertical.',
                     conditions + dedans(x, y))


G, H0, V0 = {'xa': 1, 'ya': -1, 'a': 2, 'b': -3}, {'xa': 1, 'ya': -1, 'a': -4, 'b': 0}, {'xa': 1, 'ya': -1, 'a': 0, 'b': 4}
modele('O12a-representer-origine', 'Représenter un vecteur dont on connaît les coordonnées : cas 1', 'Origine imposée.', '2-298',
       [representer(g, False) for g in (GEN, HOR, VERT)], [G, H0, V0], delay=45,
       en_plus=gestes(0, G, '1;-1/3;-4', {'Erreur : coordonnées échangées': '1;-1/-2;1', 'Erreur : signe': '1;-1/3;2', 'Erreur : coordonnées prises pour un point': '1;-1/2;-3'})
       + gestes(1, H0, '1;-1/-3;-1', {'Erreur : vertical': '1;-1/1;-5'}) + gestes(2, V0, '1;-1/1;3', {'Erreur : horizontal': '1;-1/5;-1'}))
modele('O12b-representer-extremite', 'Représenter un vecteur dont on connaît les coordonnées : cas 2', 'Extrémité imposée.', '2-298',
       [representer(g, True) for g in (GEN, HOR, VERT)], [G, H0, {**V0, 'b': -4}], delay=45,
       en_plus=gestes(0, G, '-1;2/1;-1', {'Erreur : B pris pour origine': '1;-1/3;-4', 'Erreur : coordonnées échangées': '4;-3/1;-1'})
       + gestes(1, H0, '5;-1/1;-1', {'Erreur : B pris pour origine': '1;-1/-3;-1'}) + gestes(2, {**V0, 'b': -4}, '1;3/1;-1', {'Erreur : B pris pour origine': '1;-1/1;-5'}))

# --- Objectif 13 : coordonnées de AB ------------------------------------------------------------------------
NOMB = '-9..9'
A_, B_, C_ = point('A', '{{ax}}', '{{ay}}'), point('B', '{{bx}}', '{{by}}'), point('C', '{{cx}}', '{{cy}}')
AXY, BXY, CXY = [var('ax', NOMB), var('ay', NOMB)], [var('bx', NOMB), var('by', NOMB)], [var('cx', NOMB), var('cy', NOMB)]
ENVERS = 'Vecteur à l\'envers', 'On retranche les coordonnées de l\'origine à celles de l\'extrémité, pas le contraire.'
AJOUT = 'Coordonnées ajoutées', 'Tu as ajouté les coordonnées des deux points : il faut faire une différence.'


def entre(o, f, xo, yo, xf, yf, h):
    return calcul(REPERE + f'les points ${A_}$ et ${B_}$.\n\nDonne les coordonnées du vecteur ${v(o + f)}$.', v(o + f), f'{xf}-{xo}', f'{yf}-{yo}',
                  [(f'{xo}-{xf}', f'{yo}-{yf}', *ENVERS), (f'{xf}+{xo}', f'{yf}+{yo}', *AJOUT)], AXY + BXY,
                  [f'On retranche les coordonnées de l\'origine ${o}$ à celles de l\'extrémité ${f}$.',
                   f'${v(o + f)}{col(f"{{{{{xf}}}}}-{{{{{xo};()}}}}", f"{{{{{yf}}}}}-{{{{{yo};()}}}}")}$, donc ${v(o + f)}{col(E(xf + "-" + xo), E(yf + "-" + yo))}$.'], h, ['ax != 0', 'ay != 0', 'bx != 0', 'by != 0'])


H13 = 'Extrémité moins origine : pour l\'abscisse, puis pour l\'ordonnée. Attention aux signes « − ».'
modele('O13a-coordonnees-de-ab', 'Calculer les coordonnées du vecteur AB avec celles de A et de B', None, '2-294',
       [entre('A', 'B', 'ax', 'ay', 'bx', 'by', H13), entre('B', 'A', 'bx', 'by', 'ax', 'ay', H13 + ' Ici, l\'origine est $B$.')],
       [{'ax': -3, 'ay': 5, 'bx': 4, 'by': -2}, {'ax': 2, 'ay': -6, 'bx': -5, 'by': 1}], delay=60)

# --- Objectif 14 : somme, produit ---------------------------------------------------------------------------
UV = [var(n, '1..9;±') for n in ('a', 'b', 'c', 'd')]
DEUX = REPERE + f'les vecteurs ${U}{col("{{a}}", "{{b}}")}$ et ${W}{col("{{c}}", "{{d}}")}$.\n\nDonne les coordonnées du vecteur $'
JUV = {'a': 3, 'b': -5, 'c': -2, 'd': -4}
modele('O14a-somme-difference', 'Calculer les coordonnées d\'une somme de vecteurs ou d\'un produit par un nombre : cas 1', None, '2-300',
       [calcul(DEUX + f'{U}+{W}$.', f'{U}+{W}', 'a+c', 'b+d', [('a-c', 'b-d', 'Différence', 'Tu as fait une différence : pour une somme, on ajoute les coordonnées.')], UV,
               [f'On ajoute les coordonnées : ${U}+{W}{col("{{a}}+{{c;()}}", "{{b}}+{{d;()}}")}$, donc ${U}+{W}{col(E("a+c"), E("b+d"))}$.'], 'Ajoute les abscisses entre elles, puis les ordonnées entre elles.'),
        calcul(DEUX + f'{U}-{W}$.', f'{U}-{W}', 'a-c', 'b-d', [('a+c', 'b+d', 'Somme', 'Tu as fait une somme : ici, on retranche les coordonnées du second vecteur.'), ('c-a', 'd-b', 'Ordre', 'Tu as retranché dans l\'autre ordre : on part du premier vecteur.')], UV,
               [f'On retranche les coordonnées : ${U}-{W}{col("{{a}}-{{c;()}}", "{{b}}-{{d;()}}")}$, donc ${U}-{W}{col(E("a-c"), E("b-d"))}$.'], 'Retranche les abscisses, puis les ordonnées ; retrancher un nombre négatif, c\'est ajouter son opposé.')],
       [JUV] * 2, delay=45)
UN = REPERE + f'le vecteur ${U}{col("{{a}}", "{{b}}")}$.\n\nDonne les coordonnées du vecteur $'
SEUL = 'Une seule coordonnée multipliée', 'Il faut multiplier les deux coordonnées par le nombre.'
PLUS = 'Nombre ajouté', 'On multiplie chaque coordonnée par le nombre, on ne l\'ajoute pas.'
modele('O14b-produit', 'Calculer les coordonnées d\'une somme de vecteurs ou d\'un produit par un nombre : cas 2', None, '2-436',
       [calcul(UN + f'{{{{k}}}}{U}$.', f'{{{{k}}}}{U}', 'k*a', 'k*b', [('a', 'b', *SEUL), ('a+k', 'b+k', *PLUS), ('-k*a', '-k*b', 'Signe', 'Attention à la règle des signes.')], [var('k', '-6..-2'), *UV[:2]],
               [f'On multiplie par ${{{{k}}}}$ chaque coordonnée.', f'${{{{k}}}}{U}{col("{{k}}\\times{{a;()}}", "{{k}}\\times{{b;()}}")}$, donc ${{{{k}}}}{U}{col(E("k*a"), E("k*b"))}$.'], 'Multiplie les deux coordonnées par le nombre, avec la règle des signes.'),
        calcul(UN + f'{E("p/q")}\\,{U}$.', f'{E("p/q")}\\,{U}', 'p*a/q', 'p*b/q', [('a', 'b', *SEUL), ('q*a/p', 'q*b/p', 'Fraction renversée', 'Pour prendre une fraction d\'un nombre, on divise par le dénominateur et on multiplie par le numérateur.')],
               [var('q', '2|3|4'), var('p', '1..3;±'), var('m', '1..3;±'), var('n', '1..4;±'), var('a', 'eval:q*m'), var('b', 'eval:q*n')],
               [f'On multiplie par ${E("p/q")}$ chaque coordonnée.', f'${E("p/q")}\\times{{{{a;()}}}}={E("p*m")}$ et ${E("p/q")}\\times{{{{b;()}}}}={E("p*n")}$.'], 'Divise chaque coordonnée par le dénominateur, puis multiplie par le numérateur.', ['mod(p,q) != 0', 'q != 4 || abs(p) != 2'])],
       [{'k': -3, 'a': 4, 'b': -2}, {'q': 3, 'p': -2, 'm': 2, 'n': -1}], delay=45)
modele('O14c-combinaison', 'Calculer les coordonnées d\'une somme de vecteurs ou d\'un produit par un nombre : cas 3', None, '2-300',
       [calcul(DEUX + f'{{{{p}}}}{U}{{{{q;+}}}}{W}$.', f'{{{{p}}}}{U}{{{{q;+}}}}{W}', 'p*a+q*c', 'p*b+q*d',
               [('p*a-q*c', 'p*b-q*d', 'Signe', 'Attention au signe devant le second vecteur.'), ('p*a+c', 'p*b+d', 'Nombre oublié', 'N\'oublie pas de multiplier aussi les coordonnées du second vecteur.')], [var('p', '2..5'), var('q', '2..5;±'), *UV],
               ['Abscisse : ${{p}}\\times{{a;()}}{{q;+}}\\times{{c;()}}=' + E('p*a+q*c') + '$.', 'Ordonnée : ${{p}}\\times{{b;()}}{{q;+}}\\times{{d;()}}=' + E('p*b+q*d') + '$.'],
               'Multiplie d\'abord les coordonnées de chaque vecteur, puis ajoute.', ['abs(p) != abs(q)'])],
       [[{'p': 2, 'q': -3, **JUV}, {'p': 3, 'q': 2, **JUV}]], delay=75)

# --- Objectif 15 : point défini par une égalité -------------------------------------------------------------
CALC = '\n\nCalcule les coordonnées du point $M$ tel que ${}$.'


def cherche(donnees, egalite, x, y, erreurs, variables, etapes, hint, conditions=()):
    return calcul(REPERE + donnees + CALC.format(egalite), 'M', x, y, erreurs, variables, etapes + [f'Donc ${point("M", E(x), E(y))}$.'], hint, conditions, est_point=True)


AU = f'le point ${A_}$ et le vecteur ${U}{col("{{a}}", "{{b}}")}$.'
AM, MA, CM, AB, AC = v('AM'), v('MA'), v('CM'), v('AB'), v('AC')
modele('O15a-point-am', 'Calculer les coordonnées d\'un point défini par une égalité de vecteurs : cas 1', None, '2-294',
       [cherche(AU, f'{AM}={U}', 'ax+a', 'ay+b', [('ax-a', 'ay-b', 'Sens contraire', 'Le vecteur part de $A$ : on ajoute ses coordonnées à celles de $A$.'), ('a-ax', 'b-ay', 'Différence', 'Le vecteur part de $A$ : on ajoute ses coordonnées à celles de $A$.')], AXY + UV[:2],
                [f'Pour aller de $A$ à $M$, on suit ${U}$ : on ajoute ses coordonnées à celles de $A$.', f'$x_M={{{{ax}}}}+{{{{a;()}}}}={E("ax+a")}$.', f'$y_M={{{{ay}}}}+{{{{b;()}}}}={E("ay+b")}$.'],
                'Pars de $A$ et ajoute le déplacement du vecteur.', ['ax != 0', 'ay != 0'])],
       [[{'ax': 2, 'ay': -3, 'a': -5, 'b': 4}]], delay=60)
modele('O15b-point-ma', 'Calculer les coordonnées d\'un point défini par une égalité de vecteurs : cas 2', None, '2-294',
       [cherche(AU, f'{MA}={U}', 'ax-a', 'ay-b', [('ax+a', 'ay+b', 'Sens contraire', 'Ici, le vecteur arrive en $A$ : le point $M$ est l\'origine.'), ('a-ax', 'b-ay', 'Différence à l\'envers', 'Extrémité moins origine : ce sont les coordonnées de $A$ moins celles de $M$.')], AXY + UV[:2],
                [f'Le vecteur arrive en $A$ : on retranche ses coordonnées à celles de $A$.', f'$x_M={{{{ax}}}}-{{{{a;()}}}}={E("ax-a")}$.', f'$y_M={{{{ay}}}}-{{{{b;()}}}}={E("ay-b")}$.'],
                'Regarde l\'ordre des lettres : le vecteur part de $M$ et arrive en $A$.', ['ax != 0', 'ay != 0'])],
       [[{'ax': 2, 'ay': -3, 'a': -5, 'b': 4}]], delay=60)
PET = '-6..6'
ABC = [var(n, PET) for n in ('ax', 'ay', 'bx', 'by', 'cx', 'cy')]
TROIS = f'les points ${A_}$, ${B_}$ et ${C_}$.'
OUBLI = 'Point de départ oublié', 'Ce sont les coordonnées du vecteur, pas celles du point : ajoute celles du point de départ.'
JP = {'ax': 1, 'ay': -2, 'bx': 3, 'by': 1, 'cx': -4, 'cy': 2}
DAB = f'${AB}{col(E("bx-ax"), E("by-ay"))}$'
modele('O15c-point-combinaison', 'Calculer les coordonnées d\'un point défini par une égalité de vecteurs : cas 3', None, '2-300',
       [cherche(TROIS, f'{CM}={{{{k}}}}{AB}', 'cx+k*(bx-ax)', 'cy+k*(by-ay)', [('k*(bx-ax)', 'k*(by-ay)', *OUBLI), ('ax+k*(bx-ax)', 'ay+k*(by-ay)', 'Mauvais point de départ', 'Le vecteur part de $C$, pas de $A$.')], [var('k', '-3|-2|2|3'), *ABC],
                [DAB + f', donc ${{{{k}}}}{AB}{col(E("k*(bx-ax)"), E("k*(by-ay)"))}$.', f'On ajoute ces coordonnées à celles de $C$.'],
                'Calcule d\'abord les coordonnées de $\\overrightarrow{AB}$, puis multiplie, puis pars de $C$.', ['ax != bx', 'ay != by']),
        cherche(TROIS, f'{AM}={{{{k}}}}{AB}-{AC}', 'ax+k*(bx-ax)-(cx-ax)', 'ay+k*(by-ay)-(cy-ay)', [('k*(bx-ax)-(cx-ax)', 'k*(by-ay)-(cy-ay)', *OUBLI), ('ax+k*(bx-ax)+(cx-ax)', 'ay+k*(by-ay)+(cy-ay)', 'Signe', 'Le second vecteur est enlevé, pas ajouté.')], [var('k', '2|3'), *ABC],
                [DAB + f' et ${AC}{col(E("cx-ax"), E("cy-ay"))}$.', f'${{{{k}}}}{AB}-{AC}{col(E("k*(bx-ax)-(cx-ax)"), E("k*(by-ay)-(cy-ay)"))}$ ; on ajoute ces coordonnées à celles de $A$.'],
                'Calcule les coordonnées des deux vecteurs, puis celles de la combinaison ; enfin, pars de $A$.', ['ax != bx', 'ay != by'])],
       [{'k': 2, **JP}, {'k': 2, **JP}], delay=120)
