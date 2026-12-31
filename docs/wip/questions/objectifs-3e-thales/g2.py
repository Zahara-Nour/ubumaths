"""Écrit les 8 modèles neufs du groupe « Calculer une longueur » (objectifs 5 à 8).

Usage : python3 docs/wip/questions/objectifs-3e-thales/g2.py scripts/questions/3-objectifs-thales-longueur
Côtés du petit triangle : p, r (r porté par l'autre droite, ou le côté parallèle) ; côtés du grand : g, s ; p/g = r/s.
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], LONG, G)


def noms_cotes(noms, para):
    """(petit, grand) sur (AB), puis (petit, grand) du second quotient : côtés parallèles ou droite (AC)."""
    a, b, c, m, n = noms
    return (a + m, a + b), ((m + n, b + c) if para else (a + n, a + c))


def deux_dec(expr):
    """Résultat exact à deux décimales au plus."""
    return f'round(100*({expr})) == 100*({expr})'


def erreur(expr, label, message):
    return err(E(f'round(100*({expr}))/100', 'd'), label, message)


def credible(s, g):
    """Le second côté du grand triangle reste proche du dessin (sinon la figure contredit les longueurs)."""
    return [f'({s})/({g}) >= 0.5', f'({s})/({g}) <= 1.3']


def loin(juste, *fausses):
    return [f'abs(({a})-({b})) > 0.02' for i, a in enumerate((juste, *fausses)) for b in (juste, *fausses)[i + 1:]]


H = 'Écris d\'abord l\'égalité de Thalès avec les longueurs connues et celle que tu cherches, puis fais un produit en croix.'
RENVERSE_P = ('Quotient retourné', 'Un des deux quotients est à l\'envers : le résultat devrait être plus petit que le côté correspondant du grand triangle.')
RENVERSE_G = ('Quotient retourné', 'Un des deux quotients est à l\'envers : le résultat devrait être plus grand que le côté correspondant du petit triangle.')
DIFF = ('Différence au lieu d\'un quotient', 'Tu as gardé le même écart entre les côtés : dans le théorème de Thalès, ce sont les quotients qui sont égaux, pas les différences.')


def tete(noms, positions, papillon, k):
    return situation(noms, papillon) + ' ' + paralleles(noms) + '\n\n' + figure(noms, positions, k, papillon) + '\n\n'


def thales(noms, para, c1, c2):
    a, b, c, m, n = noms
    return f'D\'après le théorème de Thalès : ${q(*c1)} = {q(*c2)}$ (les droites $({m}{n})$ et $({b}{c})$ sont parallèles).'


def petit(noms, positions, papillon, para):
    """On cherche r = s*p/g, un côté du petit triangle."""
    (P, Gd), (R, S) = noms_cotes(noms, para)
    x = 's*p/g'
    v = variation(tete(noms, positions, papillon, '{{p}}/{{g}}') + donnees((P, '{{p}}'), (Gd, '{{g}}'), (S, '{{s}}')) + f'\n\n${R}=?~\\unit{{cm}}$',
                  [var('g', '5..12'), var('p', '2..9'), var('s', '4..15')],
                  [case(E(x, 'd'), [erreur('s*g/p', *RENVERSE_P), erreur('s-(g-p)', *DIFF), erreur('p*g/s', 'Mauvais produit en croix', 'Vérifie le produit en croix : on multiplie les deux longueurs placées en diagonale, puis on divise par la troisième.')])],
                  [thales(noms, para, (P, Gd), (R, S)), f'On remplace : ${q("{{p}}", "{{g}}")} = {q(R, "{{s}}")}$.',
                   f'Produit en croix : ${R}={q("{{p}}" + chr(92) + "times{{s}}", "{{g}}")}={E(x, "d")}~\\unit{{cm}}$.'],
                  H, ['p < g', 'p/g >= 0.3', 'p/g <= 0.8', 's != g', 's != p', 's-(g-p) > 0', *credible('s', 'g'), deux_dec(x), *loin(x, 's*g/p', 's-(g-p)', 'p*g/s')])
    return v


def grand(noms, positions, papillon, para):
    """On cherche s = r*g/p, un côté du grand triangle."""
    (P, Gd), (R, S) = noms_cotes(noms, para)
    x = 'r*g/p'
    return variation(tete(noms, positions, papillon, '{{p}}/{{g}}') + donnees((P, '{{p}}'), (Gd, '{{g}}'), (R, '{{r}}')) + f'\n\n${S}=?~\\unit{{cm}}$',
                     [var('g', '5..12'), var('p', '2..9'), var('r', '2..12')],
                     [case(E(x, 'd'), [erreur('r*p/g', *RENVERSE_G), erreur('r+(g-p)', *DIFF), erreur('p*g/r', 'Mauvais produit en croix', 'Vérifie le produit en croix : on multiplie les deux longueurs placées en diagonale, puis on divise par la troisième.')])],
                     [thales(noms, para, (P, Gd), (R, S)), f'On remplace : ${q("{{p}}", "{{g}}")} = {q("{{r}}", S)}$.',
                      f'Produit en croix : ${S}={q("{{r}}" + chr(92) + "times{{g}}", "{{p}}")}={E(x, "d")}~\\unit{{cm}}$.'],
                     H, ['p < g', 'p/g >= 0.3', 'p/g <= 0.8', 'r != g', 'r != p', 'r*g/p <= 20', *credible('r', 'p'), deux_dec(x), *loin(x, 'r*p/g', 'r+(g-p)', 'p*g/r')])


JP = [{'g': 10, 'p': 4, 's': 7}, {'g': 8, 'p': 6, 's': 10}, {'g': 5, 'p': 3, 's': 6}, {'g': 12, 'p': 6, 's': 9}]
JG = [{'g': 9, 'p': 6, 'r': 5}, {'g': 10, 'p': 4, 'r': 3}, {'g': 7, 'p': 5, 'r': 4}, {'g': 12, 'p': 8, 'r': 7}]
modele('O5a-petit-cote-emboites', 'Calculer une longueur, triangles emboîtés : cas 1', 'Un côté du petit triangle.', '3-060',
       [petit(L1, EMB[0], False, True), petit(L2, EMB[2], False, False), petit(L3, EMB[1], False, True), petit(L4, EMB[3], False, False)], JP, delay=90)
modele('O5b-grand-cote-emboites', 'Calculer une longueur, triangles emboîtés : cas 2', 'Un côté du grand triangle.', '3-060',
       [grand(L1, EMB[2], False, True), grand(L2, EMB[1], False, False), grand(L3, EMB[3], False, True), grand(L4, EMB[0], False, False)], JG, delay=90)
modele('O6a-petit-cote-papillon', 'Calculer une longueur, papillon : cas 1', 'Un côté du petit triangle.', '3-060',
       [petit(L1, PAP[0], True, True), petit(L2, PAP[2], True, False), petit(L3, PAP[1], True, True), petit(L4, PAP[3], True, False)], JP, delay=90)
modele('O6b-grand-cote-papillon', 'Calculer une longueur, papillon : cas 2', 'Un côté du grand triangle.', '3-060',
       [grand(L1, PAP[3], True, True), grand(L2, PAP[1], True, False), grand(L3, PAP[2], True, True), grand(L4, PAP[0], True, False)], JG, delay=90)

# --- Objectif 7 : un côté entier n'est pas donné --------------------------------------------------------------
H7 = 'Un côté du grand triangle n\'est pas donné. Commence par le calculer avec les deux longueurs portées par la même droite.'


def entier(noms, positions, papillon, para):
    """AB n'est pas donné : AM + MB (emboîtés) ou BM − AM (papillon). On cherche un côté du petit triangle."""
    a, b, c, m, n = noms
    (P, Gd), (R, S) = noms_cotes(noms, para)
    bout = m + b
    g = '(t-p)' if papillon else '(p+t)'
    x = f's*p/{g}'
    if papillon:
        autres = [('s*p/t', 'Droite entière prise pour un côté', f'{bout} n\'est pas un côté du triangle {a}{b}{c} : enlève d\'abord {P} pour trouver {Gd}.'),
                  ('s*p/(t+p)', 'Addition au lieu d\'une soustraction', f'{a} est entre {m} et {b} : pour trouver {Gd}, il faut enlever {P} à {bout}, pas l\'ajouter.')]
        premiere = f'${a}$ est entre ${m}$ et ${b}$, donc ${Gd}={bout}-{P}={{{{t}}}}-{{{{p}}}}={E("t-p")}~\\unit{{cm}}$.'
        conditions = ['t-p > p', 'p/(t-p) >= 0.3', 'p/(t-p) <= 0.8', 't <= 16']
    else:
        autres = [('s*p/t', 'Morceau pris pour un côté', f'{bout} n\'est pas un côté du triangle {a}{b}{c} : ajoute d\'abord {P} et {bout} pour trouver {Gd}.'),
                  ('s*t/(p+t)', 'Morceau pris pour le petit côté', f'{bout} n\'est pas un côté du triangle {a}{m}{n} : c\'est {P} qu\'il faut utiliser.')]
        premiere = f'${m}$ est entre ${a}$ et ${b}$, donc ${Gd}={P}+{bout}={{{{p}}}}+{{{{t}}}}={E("p+t")}~\\unit{{cm}}$.'
        conditions = ['p/(p+t) >= 0.3', 'p/(p+t) <= 0.8']
    autres.append((f's*{g}/p', *RENVERSE_P))
    return variation(tete(noms, positions, papillon, '{{p}}/' + E(g)) + donnees((P, '{{p}}'), (bout, '{{t}}'), (S, '{{s}}')) + f'\n\n${R}=?~\\unit{{cm}}$',
                     [var('p', '2..6'), var('t', '5..16' if papillon else '1..7'), var('s', '4..15')],
                     [case(E(x, 'd'), [erreur(*o) for o in autres])],
                     [premiere, thales(noms, para, (P, Gd), (R, S)), f'${R}={q("{{p}}" + chr(92) + "times{{s}}", E(g))}={E(x, "d")}~\\unit{{cm}}$.'],
                     H7, [*conditions, *credible('s', g), 's != t', 's != p', deux_dec(x), *loin(x, *(o[0] for o in autres))])


modele('O7a-cote-entier-emboites', 'Calculer une longueur quand un côté n\'est pas donné : cas 1', 'Triangles emboîtés, une addition d\'abord.', '3-060',
       [entier(L1, EMB[0], False, True), entier(L2, EMB[3], False, False), entier(L3, EMB[2], False, True), entier(L4, EMB[1], False, False)],
       [{'p': 3, 't': 2, 's': 6}, {'p': 4, 't': 6, 's': 8}, {'p': 2, 't': 3, 's': 6}, {'p': 5, 't': 3, 's': 10}], delay=120)
modele('O7b-cote-entier-papillon', 'Calculer une longueur quand un côté n\'est pas donné : cas 2', 'Papillon, une soustraction d\'abord.', '3-060',
       [entier(L1, PAP[1], True, True), entier(L2, PAP[3], True, False), entier(L3, PAP[0], True, True), entier(L4, PAP[2], True, False)],
       [{'p': 3, 't': 8, 's': 6}, {'p': 4, 't': 14, 's': 8}, {'p': 2, 't': 7, 's': 6}, {'p': 5, 't': 13, 's': 10}], delay=120)

# --- Objectif 8 : la longueur d'un morceau ---------------------------------------------------------------------
H8 = 'La longueur cherchée n\'est un côté d\'aucun des deux triangles. Calcule d\'abord un côté avec le théorème de Thalès.'


def morceau(noms, positions, papillon, cherche_petit):
    """Un côté par Thalès (AB, ou AM si `cherche_petit`), puis MB = AB − AM (emboîtés) ou BM = AB + AM (papillon)."""
    a, b, c, m, n = noms
    P, Gd, R, S, bout = a + m, a + b, m + n, b + c, m + b
    if cherche_petit:
        connu, cote, inter = 'g', P, 'g*r/s'
        lignes = donnees((Gd, '{{g}}'), (R, '{{r}}'), (S, '{{s}}'))
        variables = [var('g', '5..12'), var('r', '2..9'), var('s', '4..15')]
        fin = f'g{"+" if papillon else "-"}g*r/s'
        calcul = f'${P}={q("{{r}}" + chr(92) + "times{{g}}", "{{s}}")}={E(inter, "d")}~\\unit{{cm}}$.'
    else:
        connu, cote, inter = 'p', Gd, 'p*s/r'
        lignes = donnees((P, '{{p}}'), (R, '{{r}}'), (S, '{{s}}'))
        variables = [var('p', '2..9'), var('r', '2..9'), var('s', '4..15')]
        fin = f'p*s/r{"+" if papillon else "-"}p'
        calcul = f'${Gd}={q("{{p}}" + chr(92) + "times{{s}}", "{{r}}")}={E(inter, "d")}~\\unit{{cm}}$.'
    contraire = fin.replace('+', '§').replace('-', '+').replace('§', '-')
    if not papillon and cherche_petit is False:
        contraire = 'p*s/r+p'
    if papillon:
        op = ('Soustraction au lieu d\'une addition', f'{a} est entre {m} et {b} : pour trouver {bout}, il faut ajouter {P} et {Gd}.')
        derniere = f'${a}$ est entre ${m}$ et ${b}$, donc ${bout}={P}+{Gd}={"{{p}}" if connu == "p" else E(inter, "d")}+{E(inter, "d") if connu == "p" else "{{g}}"}={E(fin, "d")}~\\unit{{cm}}$.'
    else:
        op = ('Addition au lieu d\'une soustraction', f'{m} est entre {a} et {b} : pour trouver {bout}, il faut enlever {P} à {Gd}.')
        derniere = f'${m}$ est entre ${a}$ et ${b}$, donc ${bout}={Gd}-{P}={E(inter, "d") if connu == "p" else "{{g}}"}-{"{{p}}" if connu == "p" else E(inter, "d")}={E(fin, "d")}~\\unit{{cm}}$.'
    # Troisième erreur : Thalès écrit avec le morceau à la place du côté entier
    faux3 = f'{connu}*r/s' if connu == 'p' else 'g*s/r'
    return variation(tete(noms, positions, papillon, '{{r}}/{{s}}') + lignes + f'\n\n${bout}=?~\\unit{{cm}}$', variables,
                     [case(E(fin, 'd'), [erreur(inter, 'Calcul arrêté trop tôt', f'C\'est la longueur {cote}. Il reste à trouver {bout}.'),
                                         erreur(contraire, *op),
                                         erreur(faux3, 'Quotient retourné', f'Un des quotients est à l\'envers. De plus, le théorème donne {cote} : il reste ensuite à trouver {bout}.')])],
                     [thales(noms, True, (P, Gd), (R, S)), calcul, derniere], H8,
                     ['r < s', 'r/s >= 0.3', 'r/s <= 0.8', *(credible('s', 'g') if cherche_petit else credible('r', 'p')), deux_dec(inter), f'({fin}) <= 30', f'{connu} != r', f'{connu} != s', *loin(fin, inter, contraire, faux3)])


J8 = [{'g': 10, 'r': 3, 's': 5}, {'p': 5, 'r': 4, 's': 10}, {'g': 8, 'r': 6, 's': 10}, {'p': 6, 'r': 5, 's': 8}]
modele('O8a-morceau-emboites', 'Calculer la longueur d\'un morceau de côté : cas 1', 'Triangles emboîtés, une soustraction pour finir.', '3-060',
       [morceau(L1, EMB[1], False, True), morceau(L2, EMB[0], False, False), morceau(L3, EMB[3], False, True), morceau(L4, EMB[2], False, False)], J8, delay=120)
modele('O8b-morceau-papillon', 'Calculer la longueur d\'un morceau de côté : cas 2', 'Papillon, une addition pour finir.', '3-060',
       [morceau(L1, PAP[2], True, True), morceau(L2, PAP[0], True, False), morceau(L3, PAP[3], True, True), morceau(L4, PAP[1], True, False)], J8, delay=120)
