"""Écrit les 16 modèles neufs des objectifs « Calculer un produit scalaire » (1 à 6), 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-produit-scalaire-progress.md, « Étape 2 ».
Le titre ne dit pas le cas, la description si.

Usage : python3 docs/wip/questions/objectifs-1spe-prodscal-calculer.py scripts/questions/1spe-objectifs-produit-scalaire-calculer
"""
import sys

from objectifs_1spe_prodscal_commun import (AB_AC, COULEUR, EXPR, F, Plan, U, UV, V, au_choix, case, choix, dans_plan, distinctes, e, err, figure, fr, groupe,
                                            longueur, norme, par, polaire, ps, racine, reponse, var, variation, vec, vides)

modele = groupe(sys.argv[1], EXPR)

# --- Objectif 1 : avec un projeté orthogonal ---------------------------------------------------------------------------
T1 = 'Calculer un produit scalaire avec un projeté orthogonal : cas %d'
H1 = 'Remplace $C$ par son projeté $H$ : les deux vecteurs sont alors sur la même droite. Ont-ils le même sens ?'


def triangle(h, fenetre, place):
    """Triangle ABC, A(0 ; 0), B(c ; 0), H(h ; 0) pied de la hauteur issue de C ; `h` : expression."""
    dehors = place != 'entre'
    pos = {'entre': ('bas-gauche', 'bas-droite', 'bas'), 'avant': ('bas', 'bas-droite', 'bas-gauche'), 'apres': ('bas-gauche', 'bas', 'bas-droite')}[place]
    dit = {'entre': 'est situé entre A et B', 'avant': 'est sur la droite (AB), du côté de A, hors du segment', 'apres': 'est sur la droite (AB), du côté de B, hors du segment'}[place]
    lignes = [f'A = point(0, 0, etiquette="{pos[0]}")', f'B = point({{{{c}}}}, 0, etiquette="{pos[1]}")', f'C = point({h}, {{{{h}}}}, etiquette="haut")', f'H = point({h}, 0, etiquette="{pos[2]}")',
              'polygone(A, B, C)', 'segment(C, H, trait="tirets")']
    if dehors:
        lignes.append(f'segment({"A" if place == "avant" else "B"}, H, trait="tirets")')
    lignes.append(f'angle(C, H, {"B" if place != "apres" else "A"}, marque="carre")')
    return f'```figure\nfenetre: {fenetre} ; -1.3 ; {{{{eval:h+1.2}}}}\ntaille: moyenne\ndescription: Triangle ABC ; H, pied de la hauteur issue de C, {dit}.\n---\n' + '\n'.join(lignes) + '\n```'


CVAR, HVAR = var('c', '5..9'), var('h', '3..5')


def projete(place, donnees, pq, rs, juste, sommet, longueurs, extra, variables, conditions, etape):
    """`longueurs` : (|premier vecteur|, |projeté du second|) écrits ; `extra` : erreurs (expression, nom, message)."""
    h, fen = {'entre': ('{{p}}', '-1.3 ; {{eval:c+1.3}}'), 'avant': ('{{eval:-p}}', '{{eval:-p-1.3}} ; {{eval:c+1.3}}'), 'apres': ('{{eval:c+p}}', '-1.3 ; {{eval:c+p+1.3}}')}[place]
    neg = juste.startswith('-')
    oppose = juste[1:] if neg else '-' + juste
    hauteur = 'c*h'
    errs = [(oppose, 'Signe', 'Regarde le sens des deux vecteurs une fois $C$ remplacé par $H$.'), (hauteur, 'Hauteur utilisée', 'La hauteur $CH$ ne sert pas : c\'est la longueur entre le sommet et $H$ qu\'il faut.'), *extra]
    return variation(f'Dans le triangle $ABC$, $H$ est le pied de la hauteur issue de $C$. On donne {donnees} et $CH={{{{h}}}}$.\n\n{triangle(h, fen, place)}\n\n${ps(pq, rs)}=?$',
                     variables, [case(e(juste), [err(e(x), n, m) for x, n, m in errs])],
                     [f'$H$ est le projeté orthogonal de $C$ sur $(AB)$, donc ${ps(pq, rs)}={ps(pq, rs.replace("C", "H"))}$.', *etape,
                      f'${ps(pq, rs)}={"-" if neg else ""}{longueurs[0]}\\times{longueurs[1]}={COULEUR % e(juste)}$.'], H1,
                     [*conditions, *distinctes(juste, *(x for x, _, _ in errs))])


MEME, CONTRAIRE = 'Les vecteurs ${}$ et ${}$ sont de même sens.', 'Les vecteurs ${}$ et ${}$ sont de sens contraires.'
pv = var('p', '2..7')
V1A = [
    projete('entre', '$AB={{c}}$, $AH={{p}}$', 'AB', 'AC', 'c*p', 'A', ('{{c}}', '{{p}}'), [('p*(c-p)', 'Mauvaise longueur', 'Il faut multiplier par toute la longueur $AB$, pas par $HB$.')], [CVAR, pv, HVAR], ['p < c-1'],
            [MEME.format(vec('AB'), vec('AH'))]),
    projete('entre', '$AB={{c}}$, $AH={{p}}$', 'BA', 'BC', 'c*(c-p)', 'B', ('{{c}}', '{{eval:c-p}}'), [('c*p', 'Mauvais côté', 'Les vecteurs partent de $B$ : il faut $BH$, pas $AH$.')], [CVAR, pv, HVAR], ['p < c-1'],
            [f'$BH={{{{c}}}}-{{{{p}}}}={{{{eval:c-p}}}}$, et les vecteurs ${vec("BA")}$ et ${vec("BH")}$ sont de même sens.']),
    projete('apres', '$AB={{c}}$, $BH={{p}}$', 'AB', 'AC', 'c*(c+p)', 'A', ('{{c}}', '{{eval:c+p}}'), [('c*p', 'Mauvaise longueur', 'Les vecteurs partent de $A$ : il faut $AH$, pas $BH$.')], [CVAR, var('p', '1..3'), HVAR], [],
            [f'$AH={{{{c}}}}+{{{{p}}}}={{{{eval:c+p}}}}$, et les vecteurs ${vec("AB")}$ et ${vec("AH")}$ sont de même sens.']),
]
J1 = [{'c': '7', 'p': '2', 'h': '4'}, {'c': '9', 'p': '6', 'h': '5'}]
modele('O1a-projete-du-meme-cote', T1 % 1, 'Le projeté est du même côté : résultat positif.', '1SPE-310', V1A, [J1, J1, [{'c': '7', 'p': '2', 'h': '4'}, {'c': '6', 'p': '1', 'h': '5'}]], delay=75)

V1B = [
    projete('avant', '$AB={{c}}$, $AH={{p}}$', 'AB', 'AC', '-c*p', 'A', ('{{c}}', '{{p}}'), [('c*(c+p)', 'Mauvaise longueur', 'Les vecteurs partent de $A$ : il faut $AH$, pas $BH$.')], [CVAR, var('p', '2..4'), HVAR], [],
            [CONTRAIRE.format(vec('AB'), vec('AH'))]),
    projete('apres', '$AB={{c}}$, $BH={{p}}$', 'BA', 'BC', '-c*p', 'B', ('{{c}}', '{{p}}'), [('c*(c+p)', 'Mauvaise longueur', 'Les vecteurs partent de $B$ : il faut $BH$, pas $AH$.')], [CVAR, var('p', '2..4'), HVAR], [],
            [CONTRAIRE.format(vec('BA'), vec('BH'))]),
    projete('avant', '$AB={{c}}$, $BH={{eval:c+p}}$', 'AB', 'AC', '-c*p', 'A', ('{{c}}', '{{p}}'), [('c*(c+p)', 'Mauvaise longueur', 'Les vecteurs partent de $A$ : il faut $AH$, pas $BH$.')], [CVAR, var('p', '2..4'), HVAR], [],
            [f'$AH={{{{eval:c+p}}}}-{{{{c}}}}={{{{p}}}}$, et les vecteurs ${vec("AB")}$ et ${vec("AH")}$ sont de sens contraires.']),
]
J1B = [{'c': '7', 'p': '2', 'h': '4'}, {'c': '6', 'p': '3', 'h': '5'}]
modele('O1b-projete-de-l-autre-cote', T1 % 2, 'Le projeté est de l\'autre côté du sommet : résultat négatif.', '1SPE-310', V1B, [J1B] * 3, delay=75)


def origine(pq, rs, juste, longueurs, sens, autre):
    return projete('entre', '$AB={{c}}$, $AH={{p}}$', pq, rs, juste, '', longueurs, [autre], [CVAR, pv, HVAR], ['p < c-1', 'c != 2*p'], [f'$HB={{{{c}}}}-{{{{p}}}}={{{{eval:c-p}}}}$.' if 'c-p' in juste else '', sens.format(vec(pq), vec(rs.replace('C', 'H')))])


V1C = [origine('AB', 'CB', 'c*(c-p)', ('{{c}}', '{{eval:c-p}}'), MEME, ('c*p', 'Mauvaise longueur', 'Une fois $C$ remplacé par $H$, le second vecteur va de $H$ à $B$.')),
       origine('AB', 'BC', '-c*(c-p)', ('{{c}}', '{{eval:c-p}}'), CONTRAIRE, ('-c*p', 'Mauvaise longueur', 'Une fois $C$ remplacé par $H$, le second vecteur va de $B$ à $H$.')),
       origine('AB', 'CA', '-c*p', ('{{c}}', '{{p}}'), CONTRAIRE, ('-c*(c-p)', 'Mauvaise longueur', 'Une fois $C$ remplacé par $H$, le second vecteur va de $H$ à $A$.')),
       origine('BA', 'AC', '-c*p', ('{{c}}', '{{p}}'), CONTRAIRE, ('-c*(c-p)', 'Mauvaise longueur', 'Une fois $C$ remplacé par $H$, le second vecteur va de $A$ à $H$.'))]
for v in V1C:
    v['correction']['steps'] = [x for x in v['correction']['steps'] if x]
    v['hint'] = 'Projette sur $(AB)$ les deux extrémités du second vecteur, puis compare le sens des deux vecteurs.'
modele('O1c-origines-differentes', T1 % 3, 'Vecteurs qui ne partent pas du même point.', '1SPE-310', V1C, [J1] * 4, level=2, delay=90)

# --- Objectif 2 : avec des longueurs et un angle ---------------------------------------------------------------------------
T2 = 'Calculer un produit scalaire dans le plan avec des longueurs et un angle : cas %d'
H2 = 'Multiplie les deux normes par le cosinus de l\'angle entre les vecteurs.'
FORMULE = f'${UV}={norme(U)}\\times{norme(V)}\\times\\cos\\left({U},{V}\\right)$.'
COS = {30: (1, 3), 45: (1, 2), 60: (1, 1), 120: (-1, 1), 135: (-1, 2), 150: (-1, 3)}
RAD = {30: '\\dfrac{\\pi}{6}', 45: '\\dfrac{\\pi}{4}', 60: '\\dfrac{\\pi}{3}', 120: '\\dfrac{2\\pi}{3}', 135: '\\dfrac{3\\pi}{4}', 150: '\\dfrac{5\\pi}{6}'}


def cos_tex(t):
    s, r = COS[t]
    x = racine(r, F(s, 2))
    return x if s > 0 else '\\left(' + x + '\\right)'


def angle2(t, radians):
    s, r = COS[t]
    fin = f'\\sqrt{{{r}}}' if r > 1 else ''
    juste = e(('-' if s < 0 else '') + 'a*b/2') + fin
    oppose = e(('' if s < 0 else '-') + 'a*b/2') + fin
    erreurs = [err(oppose, 'Signe du cosinus', 'Le cosinus d\'un angle obtus est négatif.' if s < 0 else 'L\'angle est aigu : son cosinus est positif.'),
               err('{{eval:a*b}}', 'Cosinus oublié', 'Tu as multiplié les deux normes : il manque le cosinus de l\'angle.')]
    if r != 2:
        erreurs.append(err('{{eval:a*b/2}}' + {1: '\\sqrt{3}', 3: ''}[r], 'Sinus au lieu de cosinus', 'C\'est le cosinus de l\'angle qu\'il faut prendre, pas son sinus.'))
    mesure = RAD[t] if radians else f'{t}^\\circ'
    return variation(f'${norme(U)}={{{{a}}}}$, ${norme(V)}={{{{b}}}}$ et une mesure de l\'angle $\\left({U},{V}\\right)$ est ${mesure}$.\n\n${UV}=?$ (valeur exacte)',
                     [var('a', '3|5|7|9'), var('b', '4|6|8')], [case(juste, erreurs)], [FORMULE, f'${UV}={{{{a}}}}\\times{{{{b}}}}\\times{cos_tex(t)}={COULEUR % juste}$.'], H2)


AB1 = [{'a': '3', 'b': '4'}, {'a': '5', 'b': '6'}]
modele('O2a-angle-donne', T2 % 1, 'Angle donné, aigu ou obtus, en degrés ou en radians.', '1SPE-412', [angle2(60, False), angle2(135, False), angle2(120, False), angle2(30, True), angle2(120, True), angle2(135, True)], [AB1] * 6)


def colin2(contraire):
    s = '-' if contraire else ''
    sens = 'de sens contraires : le cosinus de leur angle vaut $-1$' if contraire else 'de même sens : le cosinus de leur angle vaut $1$'
    return variation(f'${U}$ et ${V}$ sont colinéaires, {"de sens contraires" if contraire else "de même sens"}, avec ${norme(U)}={{{{a}}}}$ et ${norme(V)}={{{{b}}}}$.\n\n${UV}=?$', [var('a', '2..9'), var('b', '2..9')],
                     [case(e(s + 'a*b'), [err(e(('' if contraire else '-') + 'a*b'), 'Signe', 'Regarde le sens des vecteurs : c\'est lui qui donne le signe.'),
                                          err('0', 'Confusion avec orthogonaux', 'Le produit scalaire est nul pour des vecteurs orthogonaux, pas pour des vecteurs colinéaires.')])],
                     [f'Les vecteurs sont {sens}.', f'${UV}={s}{{{{a}}}}\\times{{{{b}}}}={COULEUR % e(s + "a*b")}$.'], 'Quel est l\'angle entre deux vecteurs colinéaires ? Son cosinus est très simple.')


def multiple2(negatif):
    s = '-' if negatif else ''
    return variation(f'${norme(U)}={{{{a}}}}$ et ${V}={s}{{{{k}}}}\\,{U}$.\n\n${UV}=?$', [var('a', '3..7'), var('k', '2..5')],
                     [case(e(s + 'k*a^2'), [err(e(('' if negatif else '-') + 'k*a^2'), 'Signe', 'Vérifie le signe : regarde si les vecteurs ont le même sens.'),
                                            err(e(s + 'k*a'), 'Carré oublié', 'Le produit scalaire d\'un vecteur par lui-même est le carré de sa norme.')])],
                     [f'${UV}={U}\\cdot\\left({s}{{{{k}}}}\\,{U}\\right)={s}{{{{k}}}}\\times{norme(U)}^2$.', f'${UV}={s}{{{{k}}}}\\times{{{{a}}}}^2={COULEUR % e(s + "k*a^2")}$.'],
                     f'Les deux vecteurs sont-ils de même sens ? Quelle est la norme de ${V}$ ?')


JM = [{'a': '3', 'k': '2'}, {'a': '5', 'k': '4'}]
modele('O2b-colineaires', T2 % 2, 'Vecteurs colinéaires, de même sens ou de sens contraires.', '1SPE-412', [colin2(False), colin2(True), multiple2(False), multiple2(True)],
       [[{'a': '3', 'b': '5'}, {'a': '6', 'b': '4'}]] * 2 + [JM] * 2)


def origines2(pq, rs, s, t):
    """Triangle ABC, angle de sommet `s` donné ; PQ · RS se ramène à deux vecteurs qui partent de `s`."""
    x, y = (next(c for c in z if c != s) for z in (pq, rs))
    signe = -1 if (pq[0] != s) != (rs[0] != s) else 1
    fin = {1: '', 2: '\\sqrt{2}', 3: '\\sqrt{3}'}[COS[t][1]]
    q = signe * COS[t][0]
    juste, oppose = (e(('-' if k < 0 else '') + 'a*b/2') + fin for k in (q, -q))
    moins = '-' if signe < 0 else ''
    return variation(f'$ABC$ est un triangle tel que ${ecrit_(s + x)}={{{{a}}}}$, ${ecrit_(s + y)}={{{{b}}}}$ et $\\widehat{{{x}{s}{y}}}={t}^\\circ$. Donne la valeur exacte.\n\n${ps(pq, rs)}=?$', [var('a', '3|5|7|9'), var('b', '4|6|8')],
                     [case(juste, [err(oppose, 'Angle du triangle pris tel quel' if signe < 0 else 'Signe', 'Fais partir les deux vecteurs du même point avant de lire l\'angle.'),
                                   err(e(('-' if q < 0 else '') + 'a*b'), 'Cosinus oublié', 'Il manque la valeur du cosinus de l\'angle.')])],
                     [f'${ps(pq, rs)}={moins}{ps(s + x, s + y)}$ : les deux vecteurs partent maintenant de ${s}$.', f'${ps(pq, rs)}={moins}{{{{a}}}}\\times{{{{b}}}}\\times{cos_tex(t)}={COULEUR % juste}$.'],
                     'Les deux vecteurs partent-ils du même point ? Retourne ceux qu\'il faut : chaque retournement change le signe.')


def ecrit_(z):
    return ''.join(sorted(z))


V2C = [origines2('AB', 'BC', 'B', 60), origines2('AB', 'CA', 'A', 45), origines2('BC', 'CA', 'C', 120), origines2('BA', 'CA', 'A', 135), origines2('CB', 'AB', 'B', 30)]
modele('O2c-origines-differentes', T2 % 3, 'Vecteurs qui ne partent pas du même point : l\'angle n\'est pas celui du triangle.', '1SPE-412', V2C, [AB1] * 5, level=2, delay=75)

# --- Objectif 3 : sur un quadrillage -------------------------------------------------------------------------------------------
T3 = 'Calculer un produit scalaire sur un quadrillage : cas %d'


def dire(v):
    x, y = v
    h = f'{abs(x)} carreau{"x" if abs(x) > 1 else ""} vers la {"droite" if x > 0 else "gauche"}' if x else ''
    w = f'{abs(y)} carreau{"x" if abs(y) > 1 else ""} vers le {"haut" if y > 0 else "bas"}' if y else ''
    return ' et '.join(z for z in (h, w) if z)


def grille(p, noms, aligne):
    """Deux vecteurs sur un quadrillage ; `noms` : ('AB', 'CD')."""
    pq, rs = noms
    u, v = ((p[z[1]][0] - p[z[0]][0], p[z[1]][1] - p[z[0]][1]) for z in noms)
    juste = u[0] * v[0] + u[1] * v[1]
    n = (u[0] ** 2 + u[1] ** 2) * (v[0] ** 2 + v[1] ** 2)
    erreurs = [(str(-juste), 'Signe', 'Regarde le sens des deux vecteurs le long d\'une même direction.')] if juste else []
    erreurs.append((racine(n), 'Produit des longueurs', 'Tu as multiplié les longueurs des deux vecteurs : ils n\'ont pas la même direction.'))
    croix = u[0] * v[0] - u[1] * v[1]
    if u[0] * v[0] and u[1] * v[1]:
        erreurs.append((str(croix), 'Produits soustraits', 'Les deux produits s\'ajoutent : horizontal avec horizontal, vertical avec vertical.'))
    if aligne:
        horizontal = u[1] == 0
        w = v[0] if horizontal else v[1]
        k = u[0] if horizontal else u[1]
        sens = 'de même sens' if w * k > 0 else 'de sens contraires'
        etapes = [f'${vec(pq)}$ est {"horizontal" if horizontal else "vertical"} : on projette ${vec(rs)}$ sur cette direction.']
        if w:
            etapes += [f'${vec(pq)}$ mesure ${abs(k)}$ et le projeté de ${vec(rs)}$ mesure ${abs(w)}$ ; ils sont {sens}.', f'${ps(pq, rs)}={"-" if w * k < 0 else ""}{abs(k)}\\times{abs(w)}={COULEUR % juste}$.']
        else:
            etapes += [f'Le projeté de ${vec(rs)}$ est le vecteur nul : ${ps(pq, rs)}={COULEUR % 0}$.']
        hint = 'Un des vecteurs suit les lignes du quadrillage : projette l\'autre sur cette direction, en comptant les carreaux.'
    else:
        etapes = [f'${vec(pq)}$ : {dire(u)}. ${vec(rs)}$ : {dire(v)}.', 'On multiplie les déplacements horizontaux entre eux, les déplacements verticaux entre eux, puis on ajoute.',
                  f'${ps(pq, rs)}={u[0]}\\times{par(v[0])}+{par(u[1])}\\times{par(v[1])}={COULEUR % juste}$.']
        hint = 'Décompose chaque vecteur en un déplacement horizontal et un déplacement vertical. Que vaut le produit scalaire d\'un horizontal et d\'un vertical ?'
    traits = [f'vecteur({pq[0]}, {pq[1]}, couleur="bleu")', f'vecteur({rs[0]}, {rs[1]}, couleur="rouge")']
    bloc = figure(p, traits, f'Quadrillage ; vecteurs {pq} et {rs}.', grille=True)
    return variation(f'L\'unité est le côté d\'un carreau.\n\n{bloc}\n\n${ps(pq, rs)}=?$', [], [reponse(str(juste), *erreurs)], etapes, hint)


ABC, ABCD = ('AB', 'AC'), ('AB', 'CD')
V3A = [grille({'A': (0, 0), 'B': (5, 0), 'C': (3, 4)}, ABC, True), grille({'A': (0, 0), 'B': (4, 0), 'C': (-3, 2)}, ABC, True), grille({'A': (0, 0), 'B': (0, 4), 'C': (5, 3)}, ABC, True),
       grille({'A': (0, 0), 'B': (6, 0), 'C': (1, 2), 'D': (4, 4)}, ABCD, True), grille({'A': (0, 5), 'B': (0, 0), 'C': (2, 1), 'D': (6, 4)}, ABCD, True), grille({'A': (5, 0), 'B': (0, 0), 'C': (3, 1), 'D': (1, 4)}, ABCD, True)]
modele('O3a-un-vecteur-sur-les-lignes', T3 % 1, 'Un des vecteurs suit les lignes du quadrillage.', '1SPE-310', V3A, vides(V3A), delay=75)
V3B = [grille({'A': (0, 0), 'B': (4, 1), 'C': (2, 3)}, ABC, False), grille({'A': (0, 0), 'B': (3, 2), 'C': (-4, 1)}, ABC, False), grille({'A': (0, 0), 'B': (2, 4), 'C': (4, -1)}, ABC, False),
       grille({'A': (0, 0), 'B': (3, 1), 'C': (1, 5), 'D': (5, 2)}, ABCD, False), grille({'A': (0, 3), 'B': (2, 0), 'C': (3, 1), 'D': (6, 3)}, ABCD, False), grille({'A': (5, 4), 'B': (3, 1), 'C': (0, 0), 'D': (1, 3)}, ABCD, False)]
modele('O3b-deux-vecteurs-obliques', T3 % 2, 'Les deux vecteurs sont obliques.', '1SPE-321', V3B, vides(V3B), level=2, delay=90)

# --- Objectif 4 : dans une figure usuelle ------------------------------------------------------------------------------------------
T4 = 'Calculer un produit scalaire dans une figure usuelle : cas %d'
H4 = 'Écris chaque vecteur avec les côtés de la figure qui partent de $A$, puis développe.'
A2, L2 = [var('a', '2|4|6|8|10')], [var('a', '8|10'), var('b', '4|6')]
CARRE, RECT = ('AB', 'AD'), ('AB', 'AD')
carre = lambda *pts: Plan(CARRE, ((4, 0), (0, 4)), points=pts)
rect = lambda *pts: Plan(RECT, ((6, 0), (0, 3.4)), egaux=False, points=pts)
DC, DR = '$ABCD$ est un carré de côté ${{a}}$', '$ABCD$ est un rectangle tel que $AB={{a}}$ et $AD={{b}}$'
I_BC, I_AB, I_CD = ('I', 'BC'), ('I', 'AB'), ('I', 'CD')


def milieu(donnees, pt):
    return f'{donnees}, et ${pt[0]}$ est le milieu de $[{pt[1]}]$.'


V4A = [dans_plan(carre(), DC + '.', 'Carré ABCD.', 'AC', 'CD', H4, A2), dans_plan(carre(I_BC), milieu(DC, I_BC), 'Carré ABCD ; I est le milieu du côté BC.', 'AI', 'AC', H4, A2),
       dans_plan(rect(), DR + '.', 'Rectangle ABCD et ses diagonales.', 'AC', 'BD', H4, L2), dans_plan(rect(I_AB), milieu(DR, I_AB), 'Rectangle ABCD ; I est le milieu du côté AB.', 'IC', 'ID', H4, L2),
       dans_plan(rect(), DR + '.', 'Rectangle ABCD et sa diagonale BD.', 'DB', 'CB', H4, L2), dans_plan(carre(I_CD), milieu(DC, I_CD), 'Carré ABCD ; I est le milieu du côté CD.', 'BI', 'AB', H4, A2)]
JA, JL = [{'a': '4'}, {'a': '6'}], [{'a': '8', 'b': '6'}, {'a': '10', 'b': '4'}]
modele('O4a-carre-ou-rectangle', T4 % 1, 'Carré ou rectangle, avec diagonales et milieux.', '1SPE-321', V4A, [JA, JA, JL, JL, JL, JA], level=2, delay=120)

equi = lambda *pts: Plan(('AB', 'AC'), ((5, 0), polaire(5, 60)), angle=60, points=pts)
DE = '$ABC$ est un triangle équilatéral de côté ${{a}}$'
V4B = [dans_plan(equi(), DE + '.', 'Triangle équilatéral ABC.', 'AB', 'AC', H4, A2), dans_plan(equi(), DE + '.', 'Triangle équilatéral ABC.', 'AB', 'BC', H4, A2), dans_plan(equi(), DE + '.', 'Triangle équilatéral ABC.', 'CA', 'CB', H4, A2),
       dans_plan(equi(I_BC), milieu(DE, I_BC), 'Triangle équilatéral ABC ; I est le milieu du côté BC.', 'AI', 'BC', H4, A2), dans_plan(equi(I_AB), milieu(DE, I_AB), 'Triangle équilatéral ABC ; I est le milieu du côté AB.', 'IB', 'AC', H4, [var('a', '4|8|12')])]
modele('O4b-triangle-equilateral', T4 % 2, 'Triangle équilatéral, avec un milieu.', '1SPE-321', V4B, [JA] * 4 + [[{'a': '4'}, {'a': '8'}]], level=2, delay=90)


def para(t, losange=False):
    r = 4 if losange else 3.2
    return Plan(('AB', 'AD'), ((4 if losange else 6, 0), polaire(r, t)), angle=t, egaux=losange)


def dp(t, losange=False):
    return (f'$ABCD$ est un losange de côté ${{{{a}}}}$ tel que $\\widehat{{BAD}}={t}^\\circ$.' if losange else f'$ABCD$ est un parallélogramme tel que $AB={{{{a}}}}$, $AD={{{{b}}}}$ et $\\widehat{{BAD}}={t}^\\circ$.')


DESC = 'Parallélogramme ABCD ; l\'angle en A est marqué.'
V4C = [dans_plan(para(60), dp(60), DESC, 'AB', 'AC', H4, L2), dans_plan(para(120), dp(120), DESC, 'AB', 'BC', H4, L2), dans_plan(para(60), dp(60), DESC, 'CB', 'CD', H4, L2),
       dans_plan(para(60, True), dp(60, True), 'Losange ABCD ; l\'angle en A est marqué.', 'AC', 'BD', H4, A2), dans_plan(para(120, True), dp(120, True), 'Losange ABCD ; l\'angle en A est marqué.', 'AC', 'AD', H4, A2),
       dans_plan(para(120), dp(120), DESC, 'BD', 'AB', H4, L2)]
modele('O4c-parallelogramme-ou-losange', T4 % 3, 'Parallélogramme ou losange, avec un angle de 60° ou de 120°.', '1SPE-321', V4C, [JL, JL, JL, JA, JA, JL], level=2, delay=120)

# --- Objectif 5 : le signe ---------------------------------------------------------------------------------------------------------------
T5 = 'Donner le signe d\'un produit scalaire : %s'
O5 = ['strictement positif', 'strictement négatif', 'nul']
M5 = [('Positif', 'Un produit scalaire est positif quand l\'angle entre les vecteurs, placés au même point, est aigu.'), ('Négatif', 'Un produit scalaire est négatif quand l\'angle entre les vecteurs, placés au même point, est obtus.'),
      ('Nul', 'Un produit scalaire est nul seulement quand les vecteurs sont orthogonaux.')]
FIN5 = ['aigu : son cosinus est positif', 'obtus : son cosinus est négatif', 'droit : son cosinus est nul']


def signe(debut, produit, juste, raison, hint):
    return au_choix(f'{debut}\n\nLe produit scalaire ${produit}$ est :', O5, juste, dict(enumerate(M5)), [], [raison, f'Le produit scalaire ${produit}$ est **{O5[juste]}**.'], hint)


def tri5(p, pq, rs, juste, extra=(), nom='Triangle ABC.', polygone='A, B, C', retourne=''):
    fig = figure(p, [f'polygone({polygone})', *extra], nom)
    raison = (retourne + ' ' if retourne else '') + f'L\'angle entre les deux vecteurs placés au même point est {FIN5[juste]}.'
    return signe(f'${polygone.replace(", ", "")}$ est un {"parallélogramme" if "D" in polygone else "triangle"}{" rectangle en $A$" if extra else ""}.\n\n{fig}', ps(pq, rs), juste, raison, 'Imagine les deux vecteurs partant du même point : leur angle est-il aigu, droit ou obtus ?')


ACU, OBT, REC = {'A': (0, 0), 'B': (5, 0), 'C': (2, 3.5)}, {'A': (0, 0), 'B': (4, 0), 'C': (-2.5, 2.8)}, {'A': (0, 0), 'B': (5, 0), 'C': (0, 3.5)}
DROIT = 'angle(B, A, C, marque="carre")'
PARA = {'A': (0, 0), 'B': (5, 0), 'C': (6.5, 3), 'D': (1.5, 3)}
V5A = [tri5(ACU, 'AB', 'AC', 0), tri5(OBT, 'AB', 'AC', 1), tri5(REC, 'AB', 'AC', 2, [DROIT], 'Triangle ABC rectangle en A.'),
       tri5(ACU, 'AB', 'BC', 1, retourne=f'On retourne ${vec("AB")}$ : l\'angle entre ${vec("BA")}$ et ${vec("BC")}$ est aigu, donc celui entre ${vec("AB")}$ et ${vec("BC")}$ est obtus.'),
       tri5(OBT, 'AB', 'CA', 0, retourne=f'L\'angle entre ${vec("AB")}$ et ${vec("AC")}$ est obtus, donc celui entre ${vec("AB")}$ et ${vec("CA")}$ est aigu.'),
       tri5(PARA, 'DA', 'DC', 1, nom='Parallélogramme ABCD, avec un angle aigu en A.', polygone='A, B, C, D')]
modele('O5a-sur-une-figure', T5 % 'cas 1', 'Signe lu sur une figure.', '1SPE-310', V5A, vides(V5A), delay=45)
PROJ = 'Soit $A$, $B$ et $C$ trois points distincts et $H$ le projeté orthogonal de $C$ sur la droite $(AB)$. '
HP = 'Remplace $C$ par $H$ : les deux vecteurs ont-ils le même sens ?'
HA = 'Le signe du produit scalaire est celui du cosinus de l\'angle.'
R5 = f'${AB_AC}={ps("AB", "AH")}$. '
MESURE = f'Une mesure de l\'angle entre les vecteurs non nuls ${U}$ et ${V}$ est ${{}}$.'
V5B = [signe(MESURE.replace('{}', '110^\\circ'), UV, 1, 'L\'angle est obtus : son cosinus est négatif.', HA), signe(MESURE.replace('{}', '\\dfrac{\\pi}{5}'), UV, 0, 'L\'angle est aigu, car $\\dfrac{\\pi}{5}<\\dfrac{\\pi}{2}$ : son cosinus est positif.', HA),
       signe(PROJ + 'Le point $A$ est entre $H$ et $B$.', AB_AC, 1, R5 + 'Ces deux vecteurs sont de sens contraires.', HP), signe(PROJ + 'Le point $H$ est entre $A$ et $B$.', AB_AC, 0, R5 + 'Ces deux vecteurs sont de même sens.', HP),
       signe(PROJ + 'Les points $H$ et $A$ sont confondus.', AB_AC, 2, R5 + f'Or ${vec("AH")}$ est le vecteur nul.', HP), signe(PROJ + 'Le point $B$ est entre $A$ et $H$.', AB_AC, 0, R5 + 'Ces deux vecteurs sont de même sens.', HP)]
modele('O5b-sans-figure', T5 % 'cas 2', 'Signe à partir d\'un angle ou de la place du projeté.', '1SPE-310', V5B, vides(V5B), delay=45)
SENS5 = ['de même sens', 'de sens contraires', f'orthogonaux, car ${vec("AH")}$ est nul']


def guide5(p, juste, h):
    q = {**p, 'H': (h, 0)}
    traits = ['polygone(A, B, C)'] + ([f'segment(A, H, trait="tirets")'] if h < 0 else []) + ['segment(C, H, trait="tirets")', 'angle(C, H, B, marque="carre")']
    fig = figure(q, traits, 'Triangle ABC et H, projeté orthogonal de C sur (AB).', etiquettes={'H': 'bas-gauche' if h < 0 else 'bas', 'A': 'bas' if h < 0 else 'bas-gauche', 'B': 'bas-droite', 'C': 'haut'})
    k = 0 if juste == 0 else 1
    m1 = [('Même sens', 'Regarde où se trouve $H$ par rapport à $A$ : du côté de $B$, ou de l\'autre ?'), ('Sens contraires', 'Regarde où se trouve $H$ par rapport à $A$ : du côté de $B$, ou de l\'autre ?')]
    m2 = [('Positif', 'Le produit de deux vecteurs de sens contraires est négatif.'), ('Négatif', 'Le produit de deux vecteurs de même sens est positif.')]
    dit = ['de même sens', 'de sens contraires']
    return variation(f'$H$ est le projeté orthogonal de $C$ sur $(AB)$, donc ${AB_AC}={ps("AB", "AH")}$.\n\n{fig}\n\nLes vecteurs ${vec("AB")}$ et ${vec("AH")}$ sont :\n\n{choix(dit, melanger=False)}\n\nDonc ${AB_AC}$ est :\n\n{choix(["positif", "négatif"], melanger=False)}', [],
                     [case(str(k), [err(str(1 - k), *m1[1 - k])]), case(str(k), [err(str(1 - k), *m2[1 - k])])],
                     [f'${vec("AB")}$ et ${vec("AH")}$ sont **{dit[k]}**.', f'Donc ${AB_AC}$ est **{["positif", "négatif"][k]}**.'], 'Place $H$ par rapport à $A$ : du côté de $B$, ou de l\'autre côté ?')


G5 = [guide5(ACU, 0, 2), guide5(OBT, 1, -2.5), guide5({'A': (0, 0), 'B': (4, 0), 'C': (3, 3)}, 0, 3), guide5({'A': (0, 0), 'B': (5, 0), 'C': (-1.5, 3)}, 1, -1.5)]
modele('O5e-guide', T5 % 'pas à pas', 'Guidé : le sens des vecteurs après projection, puis le signe.', '1SPE-310', G5, vides(G5), delay=60)

# --- Objectif 6 : choisir l'expression ----------------------------------------------------------------------------------------------------------
T6 = 'Choisir l\'expression du produit scalaire dans le plan : cas %d'
O6 = ['celle avec le projeté orthogonal', 'celle avec deux normes et le cosinus d\'un angle', 'celle avec les coordonnées', 'celle avec trois normes']
M6 = [('Projeté', 'L\'énoncé ne donne pas de projeté orthogonal.'), ('Cosinus', 'L\'énoncé ne donne pas l\'angle entre les deux vecteurs.'), ('Coordonnées', 'L\'énoncé ne donne pas de coordonnées.'), ('Trois normes', 'L\'énoncé ne donne pas les trois longueurs qu\'il faudrait.')]
FIN6 = [f'On remplace un point par son projeté : ${AB_AC}={ps("AB", "AH")}$.', f'${UV}={norme(U)}\\times{norme(V)}\\times\\cos\\left({U},{V}\\right)$.', 'Les coordonnées donnent directement le produit scalaire : $xx\'+yy\'$.',
        f'On développe le carré d\'une norme : ${AB_AC}=\\dfrac{{1}}{{2}}\\left(AB^2+AC^2-BC^2\\right)$.']


def expression(donnees, produit, juste, fin=None):
    return au_choix(f'{donnees}\n\nPour calculer ${produit}$, l\'expression qui utilise directement ces données est :', O6, juste, dict(enumerate(M6)), [], [fin or FIN6[juste], f'On choisit donc **{O6[juste]}**.'],
                    'Fais la liste de ce qui est donné : un angle droit et un projeté, un angle, des coordonnées, des longueurs ?')


SOMME = f'On développe : ${norme(U + "+" + V)}^2={norme(U)}^2+2\\,{UV}+{norme(V)}^2$.'
V6A = [expression('Dans le triangle $ABC$, $H$ est le pied de la hauteur issue de $C$. On connaît $AB$ et $AH$.', AB_AC, 0), expression(f'On connaît ${norme(U)}$, ${norme(V)}$ et l\'angle entre ${U}$ et ${V}$.', UV, 1),
       expression('$ABC$ est un triangle dont on connaît $AB$, $AC$ et l\'angle $\\widehat{BAC}$.', AB_AC, 1, f'${AB_AC}=AB\\times AC\\times\\cos\\widehat{{BAC}}$.'), expression('Dans un repère orthonormé, on connaît les coordonnées de $A$, $B$ et $C$.', AB_AC, 2),
       expression(f'Dans une base orthonormée, on connaît les coordonnées de ${U}$ et de ${V}$.', UV, 2), expression('$ABC$ est un triangle dont on connaît les longueurs $AB$, $AC$ et $BC$.', AB_AC, 3), expression(f'On connaît ${norme(U)}$, ${norme(V)}$ et ${norme(U + "+" + V)}$.', UV, 3, SOMME)]
modele('O6a-sans-figure', T6 % 1, 'Données sans figure.', '1SPE-321', V6A, vides(V6A), delay=45)
T = {'A': (0, 0), 'B': (6, 0), 'C': (2, 3.6)}
G = (2.7, 1.2)
TRI = 'polygone(A, B, C)'
F0 = figure({**T, 'H': (2, 0)}, [TRI, 'segment(C, H, trait="tirets")', 'angle(C, H, B, marque="carre")', *longueur('A', 'H', '2', {**T, 'H': (2, 0)}, G), *longueur('H', 'B', '4', {**T, 'H': (2, 0)}, G)], 'Triangle ABC avec la hauteur issue de C, de pied H ; AH mesure 2 et HB mesure 4.', centre=G, etiquettes={'H': 'bas'})
F1 = figure(T, [TRI, 'angle(B, A, C)', 'k = point(1.25, 0.62, visible=faux)', 'texte(k, "61°", dx=0, dy=0, ancre="centre")', *longueur('A', 'B', '6', T, G), *longueur('A', 'C', '4,1', T, G)], 'Triangle ABC ; AB mesure 6, AC mesure 4,1 et l\'angle en A mesure 61 degrés.', centre=G)
F2 = figure({'A': (-2, -1), 'B': (4, 1), 'C': (0, 3), 'O': (0, 0)}, ['i = point(1, 0, visible=faux)', 'j = point(0, 1, visible=faux)', 'vecteur(O, i, couleur="noir")', 'vecteur(O, j, couleur="noir")', 'vecteur(A, B, couleur="bleu")', 'vecteur(A, C, couleur="rouge")'],
            'Quadrillage muni d\'un repère orthonormé d\'origine O ; vecteurs AB et AC.', grille=True, etiquettes={'O': 'gauche', 'A': 'bas', 'B': 'droite', 'C': 'haut'})
F3 = figure(T, [TRI, *longueur('A', 'B', '6', T, G), *longueur('A', 'C', '4', T, G), *longueur('B', 'C', '5', T, G)], 'Triangle ABC ; AB mesure 6, AC mesure 4 et BC mesure 5.', centre=G)
V6B = [expression('On utilise les données portées sur la figure.\n\n' + x, AB_AC, i, f'${AB_AC}=AB\\times AC\\times\\cos\\widehat{{BAC}}$.' if i == 1 else None) for i, x in enumerate((F0, F1, F2, F3))]
V6B[2] = expression('Le quadrillage porte un repère orthonormé.\n\n' + F2, AB_AC, 2)
modele('O6b-donnees-sur-une-figure', T6 % 2, 'Données lues sur une figure.', '1SPE-321', V6B, vides(V6B), delay=60)
