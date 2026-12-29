"""Écrit les 7 modèles neufs des objectifs « Dans une base orthonormée » (10 à 12), 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-1spe-prodscal-base.py scripts/questions/1spe-objectifs-produit-scalaire-base
"""
import sys

from objectifs_1spe_prodscal_commun import (COULEUR, EXPR, F, U, UV, V, carre, carres, case, co, dot, e, err, figure, fr, groupe, liste, moins, norme, par, produits, ps, racine, reponse,
                                            var, variation, vec, vides)

modele = groupe(sys.argv[1], EXPR)

# --- Objectif 10 : produit scalaire avec des coordonnées --------------------------------------------------------------
T10 = 'Calculer un produit scalaire avec des coordonnées dans le plan : cas %d'
BASE = 'Dans une base orthonormée, on considère '
REP = 'Dans un repère orthonormé, on considère les points '
H10 = 'Multiplie les abscisses entre elles, les ordonnées entre elles, puis ajoute.'


def erreurs10(u, v):
    return [(fr(u[0] * v[0] - u[1] * v[1]), 'Produits soustraits', 'Les deux produits s\'ajoutent.'), (fr(u[0] * v[1] + u[1] * v[0]), 'Produits croisés', 'Multiplie l\'abscisse par l\'abscisse et l\'ordonnée par l\'ordonnée.'),
            (fr(u[0] * v[1] - u[1] * v[0]), 'Déterminant', 'Tu as calculé le déterminant, qui sert à la colinéarité.')]


def donnes(u, v):
    u, v = (tuple(map(F, x)) for x in (u, v))
    return variation(f'{BASE}{co(U, u)} et {co(V, v)}.\n\n${UV}=?$', [], [reponse(fr(dot(u, v)), *erreurs10(u, v))], [f'${UV}={produits(u, v)}={COULEUR % fr(dot(u, v))}$.'], H10)


V10A = [donnes((3, -2), (4, 5)), donnes((-1, 6), (-3, 2)), donnes((5, 4), (-2, 3)), donnes((-7, 2), (3, -4)), donnes((F(1, 2), 3), (4, -1)), donnes((2, F(-3, 4)), (-5, 8)), donnes((0, -6), (5, 2))]
modele('O10a-deux-vecteurs', T10 % 1, 'Deux vecteurs donnés par leurs coordonnées.', '1SPE-313', V10A, vides(V10A), delay=45)


def entre_points(points, pq, rs):
    points = {n: tuple(map(F, p)) for n, p in points.items()}
    u, v = moins(points[pq[1]], points[pq[0]]), moins(points[rs[1]], points[rs[0]])
    a, b = (tuple(x + y for x, y in zip(points[z[0]], points[z[1]])) for z in (pq, rs))
    juste = dot(u, v)
    erreurs = [(fr(dot(a, b)), 'Coordonnées ajoutées', 'Les coordonnées d\'un vecteur sont des différences : arrivée moins départ.'), (fr(-juste), 'Signe', 'Vérifie le sens de chaque vecteur : arrivée moins départ.'), *erreurs10(u, v)[:1]]
    return variation(f'{REP}{liste(points)}.\n\n${ps(pq, rs)}=?$', [], [reponse(fr(juste), *erreurs)], [f'{co(vec(pq), u)} et {co(vec(rs), v)}.', f'${ps(pq, rs)}={produits(u, v)}={COULEUR % fr(juste)}$.'],
                     'Calcule d\'abord les coordonnées de chaque vecteur : arrivée moins départ.')


V10B = [entre_points({'A': (1, 2), 'B': (4, 3), 'C': (-1, 5)}, 'AB', 'AC'), entre_points({'A': (-2, 1), 'B': (3, -1), 'C': (0, 4)}, 'BA', 'BC'), entre_points({'A': (0, -3), 'B': (2, 1), 'C': (5, 2), 'D': (1, 4)}, 'AB', 'CD'),
        entre_points({'A': (4, 1), 'B': (-1, 2), 'C': (2, -3)}, 'AB', 'BC'), entre_points({'A': (-3, -2), 'B': (1, 3), 'C': (2, 5), 'D': (4, -1)}, 'AC', 'BD'), entre_points({'A': (6, 0), 'B': (2, 3), 'C': (1, -2)}, 'CA', 'CB')]
modele('O10b-entre-des-points', T10 % 2, 'Vecteurs entre des points donnés par leurs coordonnées.', '1SPE-313', V10B, vides(V10B), delay=75)


def lus(p, pq, rs):
    q = {**p, 'O': (0, 0)}
    u, v = (tuple(F(b - a) for a, b in zip(p[z[0]], p[z[1]])) for z in (pq, rs))
    traits = ['i = point(1, 0, visible=faux)', 'j = point(0, 1, visible=faux)', 'vecteur(O, i, couleur="noir")', 'vecteur(O, j, couleur="noir")', f'vecteur({pq[0]}, {pq[1]}, couleur="bleu")', f'vecteur({rs[0]}, {rs[1]}, couleur="rouge")']
    fig = figure(q, traits, f'Repère orthonormé d\'origine O sur un quadrillage d\'unité 1 ; vecteurs {pq} et {rs}.', grille=True, etiquettes={'O': 'bas-gauche'})
    juste = dot(u, v)
    return variation(f'Le quadrillage porte un repère orthonormé d\'origine $O$.\n\n{fig}\n\n${ps(pq, rs)}=?$', [],
                     [reponse(fr(juste), (fr(-juste), 'Signe', 'Relis le sens de chaque vecteur : de l\'origine vers la pointe de la flèche.'), *erreurs10(u, v)[:2])],
                     [f'On lit {co(vec(pq), u)} et {co(vec(rs), v)}.', f'${ps(pq, rs)}={produits(u, v)}={COULEUR % fr(juste)}$.'], 'Lis les coordonnées de chaque vecteur en comptant les carreaux, avec le signe du déplacement.')


V10C = [lus({'A': (-2, 1), 'B': (3, 2), 'C': (1, 4)}, 'AB', 'AC'), lus({'A': (-1, -2), 'B': (-3, 2), 'C': (2, -1), 'D': (4, 2)}, 'AB', 'CD'), lus({'A': (3, 3), 'B': (1, -2), 'C': (-3, 1), 'D': (-1, 3)}, 'AB', 'CD'),
        lus({'A': (2, -2), 'B': (4, 2), 'C': (-3, -1)}, 'AB', 'AC'), lus({'A': (-3, 3), 'B': (1, 1), 'C': (2, 3), 'D': (3, -2)}, 'AB', 'CD')]
modele('O10c-coordonnees-lues', T10 % 3, 'Coordonnées lues sur une figure.', '1SPE-313', V10C, vides(V10C), delay=90)

# --- Objectif 11 : norme d'un vecteur ---------------------------------------------------------------------------------------
T11 = 'Calculer la norme d\'un vecteur avec ses coordonnées dans le plan : cas %d'


def erreurs11(u):
    n = carre(u)
    diff = u[0] ** 2 - u[1] ** 2
    r = [(fr(n), 'Racine oubliée', 'C\'est le carré de la norme : prends la racine carrée.'), (fr(abs(u[0]) + abs(u[1])), 'Coordonnées ajoutées', 'Élève chaque coordonnée au carré avant d\'ajouter.')]
    if diff > 0 and u[1] < 0:
        r.append((racine(diff), 'Carré d\'un négatif', 'Le carré d\'un nombre négatif est positif : les deux carrés s\'ajoutent.'))
    return r


def suite_racine(n):
    t = racine(n)
    return f'\\sqrt{{{fr(n)}}}' + (f'={COULEUR % t}' if t != f'\\sqrt{{{fr(n)}}}' else '')


def norme11(u):
    u = tuple(map(F, u))
    return variation(f'{BASE}{co(U, u)}.\n\n${norme(U)}=?$ (valeur exacte)', [], [reponse(racine(carre(u)), *erreurs11(u))], [f'${norme(U)}=\\sqrt{{{carres(u)}}}$.', f'${norme(U)}={suite_racine(carre(u))}$.'], 'La norme est la racine carrée de la somme des carrés des coordonnées.')


V11A = [norme11(x) for x in [(3, -4), (-2, 5), (-6, -2), (-5, 12), (4, -4), (-1, -7), (6, -3), (-8, 6)]]
modele('O11a-vecteur-donne', T11 % 1, 'Vecteur donné, avec des coordonnées négatives.', '1SPE-414', V11A, vides(V11A), delay=60)


def norme_points(a, b, noms='AB'):
    a, b = tuple(map(F, a)), tuple(map(F, b))
    u = moins(b, a)
    n = tuple(x + y for x, y in zip(a, b))
    return variation(f'{REP}{liste(dict(zip(noms, (a, b))))}. Donne la valeur exacte.\n\n${norme(vec(noms))}=?$', [],
                     [reponse(racine(carre(u)), *erreurs11(u)[:1], (racine(carre(n)), 'Coordonnées des points ajoutées', 'Les coordonnées d\'un vecteur sont des différences : arrivée moins départ.'))],
                     [f'{co(vec(noms), u)}.', f'${norme(vec(noms))}=\\sqrt{{{carres(u)}}}={suite_racine(carre(u))}$.'], 'Calcule d\'abord les coordonnées du vecteur : arrivée moins départ.')


V11B = [norme_points((1, 2), (4, 6)), norme_points((-2, 3), (1, -1)), norme_points((3, -1), (-1, 1), 'CD'), norme_points((-4, -2), (-1, 4)), norme_points((0, 5), (-5, -2), 'EF'), norme_points((2, -3), (-3, 2))]
modele('O11b-entre-deux-points', T11 % 2, 'Vecteur entre deux points.', '1SPE-414', V11B, vides(V11B), delay=75)

# --- Objectif 12 : retrouver les coordonnées -----------------------------------------------------------------------------------
T12 = 'Trouver les coordonnées d\'un vecteur à partir de produits scalaires : cas %d'
I, J = '\\vec{i}', '\\vec{j}'
BIJ = f'$\\left({I},{J}\\right)$ est une base orthonormée. '
XY = [var('x', '2..9;±'), var('y', '2..9;±')]
CXY = ['x != y', 'x != -y']


def retrouver(donnees, erreurs_x, erreurs_y, etapes, variables=(), conditions=(), hint=''):
    return variation(f'{BIJ}Un vecteur ${U}$ vérifie {donnees}.\n\n${U}(?\\,;\\,?)$', [*XY, *variables], [case('{{x}}', [err(*x) for x in erreurs_x]), case('{{y}}', [err(*x) for x in erreurs_y])],
                     [*etapes, f'${U}\\left({COULEUR % "{{x}}"}\\,;{COULEUR % "{{y}}"}\\right)$.'], hint, [*CXY, *conditions])


ECH = ('Coordonnées échangées', f'Le produit scalaire avec ${I}$ donne l\'abscisse, celui avec ${J}$ donne l\'ordonnée.')
SGN = ('Signe', 'Aucun signe ne change ici : relis le produit scalaire donné.')
RAPPEL = f'${U}\\cdot{I}$ est l\'abscisse de ${U}$ et ${U}\\cdot{J}$ est son ordonnée.'
HIJ = f'Si ${U}(x\\,;y)$, que valent ${U}\\cdot{I}$ et ${U}\\cdot{J}$ ?'
simple = lambda d: retrouver(d, [('{{y}}', *ECH), (e('-x'), *SGN)], [('{{x}}', *ECH), (e('-y'), *SGN)], [RAPPEL], hint=HIJ)
V12A = [simple(f'${U}\\cdot{I}={{{{x}}}}$ et ${U}\\cdot{J}={{{{y}}}}$'), simple(f'${U}\\cdot{J}={{{{y}}}}$ et ${U}\\cdot{I}={{{{x}}}}$'), simple(f'${J}\\cdot{U}={{{{y}}}}$ et ${I}\\cdot{U}={{{{x}}}}$')]
J12 = [{'x': '3', 'y': '-5'}, {'x': '-4', 'y': '7'}]
modele('O12a-avec-i-et-j', T12 % 1, 'Produits scalaires avec les vecteurs de la base.', '1SPE-314', V12A, [J12] * 3, delay=45)
KV = [var('k', '2..5')]
DIV = ('Coefficient oublié', 'Le coefficient sort du produit scalaire : il faut diviser.')
HK = f'Développe chaque produit scalaire pour faire apparaître ${U}\\cdot{I}$ et ${U}\\cdot{J}$.'
UI, UJ = f'{U}\\cdot{I}', f'{U}\\cdot{J}'
V12B = [
    retrouver(f'${U}\\cdot\\left({{{{k}}}}{I}\\right)={{{{eval:k*x}}}}$ et ${U}\\cdot\\left(-{J}\\right)={{{{eval:-y}}}}$', [(e('k*x'), *DIV)], [(e('-y'), 'Signe', f'Le produit scalaire avec $-{J}$ est l\'opposé de l\'ordonnée.')],
              [f'${{{{k}}}}\\times{UI}={{{{eval:k*x}}}}$, donc ${UI}={{{{x}}}}$.', f'$-{UJ}={{{{eval:-y}}}}$, donc ${UJ}={{{{y}}}}$.'], KV, hint=HK),
    retrouver(f'${U}\\cdot\\left({{{{k}}}}{I}\\right)={{{{eval:k*x}}}}$ et ${U}\\cdot\\left({I}+{J}\\right)={{{{eval:x+y}}}}$', [(e('k*x'), *DIV)], [(e('x+y'), 'Somme prise pour l\'ordonnée', 'Ce produit scalaire est la somme des deux coordonnées : enlève l\'abscisse.')],
              [f'${{{{k}}}}\\times{UI}={{{{eval:k*x}}}}$, donc ${UI}={{{{x}}}}$.', f'${UI}+{UJ}={{{{eval:x+y}}}}$, donc ${UJ}={{{{eval:x+y}}}}-{{{{x;()}}}}={{{{y}}}}$.'], KV, hint=HK),
    retrouver(f'${UJ}={{{{y}}}}$ et ${U}\\cdot\\left({I}-{J}\\right)={{{{eval:x-y}}}}$', [(e('x-y'), 'Différence prise pour l\'abscisse', 'Ce produit scalaire est l\'abscisse moins l\'ordonnée : ajoute l\'ordonnée.')], [('{{x}}', *ECH)],
              [f'${UJ}={{{{y}}}}$ : c\'est l\'ordonnée.', f'${UI}-{UJ}={{{{eval:x-y}}}}$, donc ${UI}={{{{eval:x-y}}}}+{{{{y;()}}}}={{{{x}}}}$.'], hint=HK),
]
J12K = [{'x': '3', 'y': '-5', 'k': '2'}, {'x': '-4', 'y': '7', 'k': '3'}]
modele('O12b-multiple-ou-somme', T12 % 2, 'Produits scalaires avec un multiple ou une somme des vecteurs de la base.', '1SPE-314', V12B, [J12K, J12K, J12], level=2, delay=90)
