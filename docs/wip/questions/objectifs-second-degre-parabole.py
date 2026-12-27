"""Écrit les modèles neufs des objectifs « Parabole et variations » (12 à 18) du second degré de 1re spé.

Paquets validés par David le 2026-12-27 : docs/wip/objectifs-chapitre-progress.md, « Les deux paquets ».
Les modèles publiés d'où viennent les variations (56b1803f, 6ea9ece7, 7efa9e79, 87140df3, e539088a)
restent en place. L'objectif 18 n'a besoin d'aucun modèle neuf.

- Tableau de variations à compléter : cases dans l'ordre abscisse, flèche, image, flèche.
- Comparer deux images : trois propositions dans l'ordre <, =, > (`melanger: non`).

Usage : python3 docs/wip/questions/objectifs-second-degre-parabole.py scripts/questions/1spe-objectifs-second-degre-parabole
"""
import sys

from objectifs_second_degre_commun import CANONIQUE, X, case, dossier, err, spec, var, variation

SD = 'Fonctions > Second degré'
ecrire = dossier(sys.argv[1], SD + ' > parabole')
A = '{{if:a==1||{{if:a==-1|-|{{a}}}}}}'
CAN = A + '(x{{eval:-h;+}})^2{{eval:k;+}}'
FAC = A + '(x{{eval:-r;+}})(x{{eval:-s;+}})'
DEV = '{{eval:a*x^2+b*x+c}}'
VCAN = [var('a', '1..4;±'), var('h', '1..5;±'), var('k', '1..9;±')]
VFAC = [var('a', '1..3;±'), var('h', '1..4;±'), var('d', '1..4'), var('r', 'eval:h-d'), var('s', 'eval:h+d'),
        var('k', 'eval:-a*d^2')]
CFAC = ['r != 0', 's != 0']
VDEV = [X, var('a', '1..3;±'), var('h', '1..4;±'), var('k', '1..6;±'), var('b', 'eval:-2*a*h'), var('c', 'eval:a*h^2+k')]
SENS = "{{if:a>0|vers le haut|vers le bas}}"


def dec(c):
    return dict(c, acceptDecimal=True)


# --- Objectif 12 ------------------------------------------------------------------------------
SOMMET = ('La parabole représentant la fonction $f(x)=%s$ a pour sommet $S(?\\,;?)$ et pour axe de symétrie '
          "la droite d'équation $x=?$.")
M_H = 'Attention au signe : le carré est nul quand la parenthèse est nulle.'
M_KS = 'Attention au signe du second nombre.'
M_AXE = "L'axe de symétrie est vertical et passe par le sommet : regarde son abscisse."
M_IMG = "L'ordonnée du sommet est l'image de son abscisse."
AXE = "L'axe de symétrie est vertical et passe par $S$ : $x={{h}}$."


def cases_sommet(e_h, e_k):
    return [dec(case('{{h}}', e_h)), dec(case('{{k}}', e_k)), dec(case('{{h}}', [err('{{k}}', "Ordonnée du sommet", M_AXE)]))]


v = {'a': 2, 'h': 3, 'k': -5}
ecrire('O12a-sommet-canonique', 'Trouver le sommet et l\'axe : forme canonique', 'a(x − h)² + k → S(h ; k) et x = h.', '1SPE-247',
       [variation(SOMMET % CAN, VCAN, cases_sommet([err('{{eval:-h}}', 'Signe', M_H)], [err('{{eval:-k}}', 'Signe', M_KS)]),
                  ['Le carré est nul pour $x={{h}}$, et alors $f(x)={{k}}$ : $S({{h}}\\,;{{k}})$.', AXE],
                  'Pour quelle valeur de $x$ le carré est-il nul ?', ['h != k'])],
       [spec('S(3 ; −5)', 0, ['3', '-5', '3'], 'correct', v), spec('signe', 0, ['-3', '-5', '3'], 'incorrect', v, M_H),
        spec('axe pris sur l\'ordonnée', 0, ['3', '-5', '-5'], 'incorrect', v, M_AXE)], delay=45)
M_MIL = "L'abscisse du sommet est le milieu des racines : attention au signe."
M_2 = "Tu as additionné les racines sans diviser par $2$ : le sommet est au milieu."
M_FAC = 'Tu as oublié le coefficient placé devant les parenthèses.'
v = {'a': 2, 'h': 1, 'd': 2, 'r': -1, 's': 3, 'k': -8}
ecrire('O12b-sommet-factorisee', 'Trouver le sommet et l\'axe : forme factorisée', 'a(x − r)(x − s) → milieu des racines, puis son image.', '1SPE-247',
       [variation(SOMMET % FAC, VFAC,
                  cases_sommet([err('{{eval:-h}}', 'Signe', M_MIL), err('{{eval:2*h}}', 'Division par 2 oubliée', M_2)],
                               [err('{{eval:-k}}', 'Signe', M_IMG), err('{{eval:-d^2}}', 'Coefficient oublié', M_FAC),
                                err('{{eval:a*r*s}}', 'Image de 0', M_IMG)]),
                  ['Les racines sont ${{r}}$ et ${{s}}$ ; leur milieu est ${{h}}$.',
                   '$f({{h}})={{a}}\\times{{eval:h-r;()}}\\times{{eval:h-s;()}}={{k}}$ : $S({{h}}\\,;{{k}})$.', AXE],
                  'Où est le sommet par rapport aux deux racines ?', CFAC + ['h != k'])],
       [spec('S(1 ; −8)', 0, ['1', '-8', '1'], 'correct', v), spec('division oubliée', 0, ['2', '-8', '1'], 'incorrect', v, M_2),
        spec('coefficient oublié', 0, ['1', '-4', '1'], 'incorrect', v, M_FAC)], level=2, delay=90)
M_B = ["Attention au signe : l'abscisse du sommet est $-\\dfrac{b}{2a}$.", "Tu as oublié le $2$ : l'abscisse du sommet est $-\\dfrac{b}{2a}$."]
v = {'a': 2, 'h': 1, 'k': 3, 'b': -4, 'c': 5}
ecrire('O12c-sommet-developpee', 'Trouver le sommet et l\'axe : forme développée', 'ax² + bx + c → −b/(2a), puis son image.', '1SPE-247',
       [variation(SOMMET % DEV, VDEV,
                  cases_sommet([err('{{eval:-h}}', 'Signe', M_B[0]), err('{{eval:2*h}}', '2 oublié', M_B[1])],
                               [err('{{c}}', 'Image de 0', M_IMG), err('{{eval:-k}}', 'Signe', M_IMG)]),
                  ["L'abscisse du sommet est $-\\dfrac{b}{2a}=-\\dfrac{ {{b}} }{ {{eval:2*a}} }={{h}}$.",
                   'Son ordonnée est $f({{h}})={{k}}$ : $S({{h}}\\,;{{k}})$.', AXE],
                  "L'abscisse du sommet se calcule avec les coefficients ; son ordonnée est une image.", ['h != k'])],
       [spec('S(1 ; 3)', 0, ['1', '3', '1'], 'correct', v), spec('signe', 0, ['-1', '3', '1'], 'incorrect', v, M_B[0]),
        spec('2 oublié', 0, ['2', '3', '1'], 'incorrect', v, M_B[1]), spec('image de 0', 0, ['1', '5', '1'], 'incorrect', v, M_IMG)],
       level=2, delay=90)


def courbe(f, description, points=None, taille='petite', y=6):
    lignes = ['```courbe', 'x: -6 ; 6', 'y: -%d ; %d' % (y, y), 'grille: 1 ; 1', 'f(x) = ' + f + '   bleu']
    if points:
        lignes.append('points: ' + points)
    return lignes + ['taille: ' + taille, 'description: ' + description, '```']


def bloc(lignes):
    return '\n'.join(lignes)


def choix_courbes(courbes):
    out = ['````choix']
    for c in courbes:
        out += [('- ' if i == 0 else '  ') + l for i, l in enumerate(c)]
    return '\n'.join(out + ['````'])


M_ECH = ["Tu as donné l'ordonnée : l'abscisse se lit sur l'axe horizontal.", "Tu as donné l'abscisse : l'ordonnée se lit sur l'axe vertical."]
v = {'a': 1, 'h': 2, 'k': -3}
ecrire('O12d-sommet-lu-sur-la-courbe', 'Lire le sommet sur la parabole', 'Coordonnées entières, a = ±1.', '1SPE-247',
       [variation(bloc(courbe('{{a}}*(x-({{h}}))^2+({{k}})', 'Parabole dont le sommet a des coordonnées entières.', taille='moyenne', y=7))
                  + '\n\nLe sommet de cette parabole est $S(?\\,;?)$.',
                  [var('a', '1|-1'), var('h', '-4..4'), var('k', '-5..5')],
                  [case('{{h}}', [err('{{k}}', 'Coordonnées échangées', M_ECH[0])]),
                   case('{{k}}', [err('{{h}}', 'Coordonnées échangées', M_ECH[1])])],
                  ['Le sommet est le point le plus {{if:a>0|bas|haut}} de la parabole : $S({{h}}\\,;{{k}})$.'],
                  'Le sommet est le point où la parabole change de sens.', ['h != k'])],
       [spec('S(2 ; −3)', 0, ['2', '-3'], 'correct', v), spec('échangées', 0, ['-3', '2'], 'incorrect', v, M_ECH[0])], delay=30)

# --- Objectif 13 ------------------------------------------------------------------------------
# Un choix, pas une case `[_]` : `pool` n'est jamais montré à l'élève.
EXT = ('La fonction $f(x)=%s$ admet :\n\n```choix\nmelanger: non\n- un minimum\n- un maximum\n```\n\n'
       'Il est égal à $?$ et il est atteint en $x=?$.')
M_NAT = 'Regarde le signe du coefficient de $x^2$ : la parabole est-elle tournée vers le haut ou vers le bas ?'
NAT = case('{{if:a>0|0|1}}', [err('{{if:a>0|1|0}}', 'Nature inversée', M_NAT)])
M_INV = ["C'est la valeur de $x$ : ici on demande l'image du sommet.", "C'est l'image : ici on demande la valeur de $x$."]
NATURE = "Le coefficient de $x^2$ est {{if:a>0|positif : la parabole est tournée vers le haut, $f$ a un minimum|négatif : la parabole est tournée vers le bas, $f$ a un maximum}}."
HN = 'Le signe du coefficient de $x^2$ dit si la parabole est tournée vers le haut ou vers le bas.'
for nom, titre, f, vs, e_h, e_k, st, lvl, vals in [
    ('O13a-extremum-canonique', 'Trouver le maximum ou le minimum : forme canonique', CAN, VCAN, err('{{eval:-h}}', 'Signe', M_H),
     err('{{eval:-k}}', 'Signe', M_KS), 'Il est atteint quand le carré est nul, en $x={{h}}$, et vaut ${{k}}$.', 1, {'a': -2, 'h': 3, 'k': 5}),
    ('O13b-extremum-developpee', 'Trouver le maximum ou le minimum : forme développée', DEV, VDEV, err('{{eval:-h}}', 'Signe', M_B[0]),
     err('{{c}}', 'Image de 0', M_IMG), 'Il est atteint en $x=-\\dfrac{b}{2a}={{h}}$ et vaut $f({{h}})={{k}}$.', 2,
     {'a': -2, 'h': 3, 'k': 5, 'b': 12, 'c': -13})]:
    ecrire(nom, titre, 'Nature, valeur, et où il est atteint.', '1SPE-402',
           [variation(EXT % f, vs, [NAT, dec(case('{{k}}', [err('{{h}}', 'Valeur de x donnée', M_INV[0]), e_k])),
                                    dec(case('{{h}}', [err('{{k}}', 'Image donnée', M_INV[1]), e_h]))],
                      [NATURE, st], HN, ['h != k'])],
           [spec('maximum 5 en 3', 0, ['1', '5', '3'], 'correct', vals), spec('nature', 0, ['0', '5', '3'], 'incorrect', vals, M_NAT),
            spec('valeur et abscisse échangées', 0, ['1', '3', '5'], 'incorrect', vals, M_INV[0])],
           noeud=SD, level=lvl, delay=45 if lvl == 1 else 90)

# --- Objectif 14 ------------------------------------------------------------------------------
TAB = ('Complète le tableau de variations de la fonction $f(x)=%s$.\n\n```variation\nvariable: x\ndomain: -inf, ?{{h}}, +inf\n\n'
       'variation: f(x)\n  {{h}}: ?{{k}}, {{if:a>0|bottom|top}}\n  -inf,{{h}}: ?flèche\n  {{h}},+inf: ?flèche\n```')
FINI = '```variation\nvariable: x\ndomain: -inf, {{h}}, +inf\n\nvariation: f(x)\n  {{h}}: {{k}}, {{if:a>0|bottom|top}}\n```'
for nom, titre, f, vs, e_h, e_k, st, lvl, vals in [
    ('O14a-variations-canonique', 'Dresser le tableau de variations : forme canonique', CAN, VCAN, [err('{{eval:-h}}', 'Signe', M_H)],
     [err('{{eval:-k}}', 'Signe', M_KS)], 'Le sommet est $S({{h}}\\,;{{k}})$.', 2, {'a': 2, 'h': 3, 'k': -5}),
    ('O14b-variations-developpee', 'Dresser le tableau de variations : forme développée', DEV, VDEV,
     [err('{{eval:-h}}', 'Signe', M_B[0]), err('{{eval:2*h}}', '2 oublié', M_B[1])], [err('{{c}}', 'Image de 0', M_IMG)],
     "L'abscisse du sommet est $-\\dfrac{b}{2a}={{h}}$, et $f({{h}})={{k}}$.", 3, {'a': 2, 'h': 3, 'k': -5, 'b': -12, 'c': 13})]:
    ecrire(nom, titre, 'Abscisse du sommet, image, flèches.', '1SPE-287',
           [variation(TAB % f, vs, [dec(case('', e_h)), case(''), dec(case('', e_k)), case('')],
                      [st, 'Le coefficient de $x^2$ est {{if:a>0|positif : $f$ est décroissante puis croissante|négatif : $f$ est croissante puis décroissante}}.',
                       FINI], 'Trouve le sommet, puis le sens de la parabole.', ['h != k'])],
           [spec('juste', 0, ['3', '↘', '-5', '↗'], 'correct', vals), spec('flèches inversées', 0, ['3', '↗', '-5', '↘'], 'incorrect', vals),
            spec('signe', 0, ['-3', '↘', '-5', '↗'], 'incorrect', vals, e_h[0]['message'])],
           noeud=SD, level=lvl, delay=60 if lvl == 2 else 120)

# --- Objectif 15 ------------------------------------------------------------------------------
CMP = ('Soit $f(x)=' + CAN + '$. Sans calculer les images, on peut dire que :\n\n```choix\nmelanger: non\n- $f({{u}})<f({{v}})$\n'
       '- $f({{u}})=f({{v}})$\n- $f({{u}})>f({{v}})$\n```')
BON = '{{if:D<0|0|{{if:D==0|1|2}}}}'
M_ORD = "Regarde le sens de la parabole, puis lequel des deux nombres est le plus loin de l'axe."
M_EGAL = "Deux images sont égales seulement si les deux nombres sont à la même distance de l'axe."
M_SYM = "Les deux nombres sont à la même distance de l'axe : pense à la symétrie."
VC = [var('a', '1..4;±'), var('h', '1..5;±'), var('k', '1..9;±')]
DD = var('D', 'eval:a*((u-h)^2-(v-h)^2)')
ERR15 = [err('{{if:D<0|2|0}}', 'Ordre inversé', M_ORD), err('1', 'Égalité', M_EGAL)]
CONCL = 'Donc $f({{u}}){{if:D<0|<|{{if:D==0|=|>}}}}f({{v}})$.'
LOIN = "La parabole est tournée " + SENS + " : plus on s'éloigne de l'axe, plus l'image est {{if:a>0|grande|petite}}."
H15 = "Place les deux nombres par rapport à l'axe de symétrie de la parabole."
v = {'a': 2, 'h': 3, 'k': 1, 'd': 1, 'g': 2, 'w': 1, 'u': 4, 'v': 6, 'D': -16}
ecrire('O15a-comparer-meme-cote', "Comparer deux images : du même côté de l'axe", 'u et v du même côté du sommet.', '1SPE-287',
       [variation(CMP, VC + [var('d', '1..5'), var('g', '1..5'), var('w', '1|-1'), var('u', 'eval:h+w*d'), var('v', 'eval:h+w*(d+g)'), DD],
                  [case(BON, ERR15)],
                  ["L'axe de symétrie est $x={{h}}$ ; ${{u}}$ et ${{v}}$ sont tous deux {{if:w>0|à droite|à gauche}}, où $f$ est "
                   "{{if:a*w>0|croissante|décroissante}}.", CONCL], H15)],
       [spec('f(4) < f(6)', 0, '0', 'correct', v), spec('ordre inversé', 0, '2', 'incorrect', v, M_ORD),
        spec('égalité', 0, '1', 'incorrect', v, M_EGAL)], noeud=SD, level=2, delay=45)
v = {'a': 2, 'h': 3, 'k': 1, 'd': 4, 'g': 2, 'u': -1, 'v': 5, 'D': 24}
w = {'a': 2, 'h': 3, 'k': 1, 'd': 2, 'u': 1, 'v': 5, 'D': 0}
ecrire('O15b-comparer-deux-cotes', "Comparer deux images : de part et d'autre de l'axe", 'Distances différentes, puis égales.', '1SPE-287',
       [variation(CMP, VC + [var('d', '1..6'), var('g', '1..6'), var('u', 'eval:h-d'), var('v', 'eval:h+g'), DD], [case(BON, ERR15)],
                  ["L'axe de symétrie est $x={{h}}$ ; ${{u}}$ en est à la distance ${{d}}$ et ${{v}}$ à la distance ${{g}}$.", LOIN, CONCL],
                  H15, ['d != g']),
        variation(CMP, VC + [var('d', '2..9'), var('u', 'eval:h-d'), var('v', 'eval:h+d'), DD],
                  [case('1', [err('0', 'Symétrie oubliée', M_SYM), err('2', 'Symétrie oubliée', M_SYM)])],
                  ["${{u}}$ et ${{v}}$ sont à la même distance ${{d}}$ de l'axe $x={{h}}$ : leurs images sont égales.", CONCL], H15)],
       [spec('f(−1) > f(5)', 0, '2', 'correct', v), spec('ordre inversé', 0, '0', 'incorrect', v, M_ORD),
        spec('égalité', 0, '1', 'incorrect', v, M_EGAL), spec('symétriques', 1, '1', 'correct', w),
        spec('symétrie oubliée', 1, '0', 'incorrect', w, M_SYM)], noeud=SD, level=2, delay=45)

# --- Objectif 16 ------------------------------------------------------------------------------
QUELLE = 'La courbe qui représente la fonction $f(x)=%s$ est :\n\n'
M_SENS = 'Regarde le signe du coefficient de $x^2$ : il donne le sens de la parabole.'
M_COTE = 'Attention au signe dans les parenthèses.'
M_DEUX = 'Vérifie le sens de la parabole et les signes dans les parenthèses.'
E16 = [err('1', 'Sens de la parabole', M_SENS), err('2', 'Signe dans la parenthèse', M_COTE), err('3', 'Sens et signe', M_DEUX)]


def d16(sens, reste):
    return 'Parabole tournée vers {{if:a%s0|le haut|le bas}}, %s.' % (sens, reste)


def spec16(vals, vi=0, e=E16):
    return [spec('juste', vi, '0', 'correct', vals)] + [spec(x['label'], vi, x['answer'], 'incorrect', vals, x['message']) for x in e]


FR, FI = '(x-({{r}}))*(x-({{s}}))', '(x+({{r}}))*(x+({{s}}))'
DR, DI = "qui coupe l'axe des abscisses en {{r}} et {{s}}", "qui coupe l'axe des abscisses en {{eval:-r}} et {{eval:-s}}"
VR = [var('a', '1|-1'), var('r', '-4..2'), var('d', '2|4'), var('s', 'eval:r+d')]
CR = ['s <= 4', 'r + s != 0', 'r != 0', 's != 0']
v = {'a': 1, 'r': -1, 'd': 4, 's': 3}
ecrire('O16a-courbe-forme-factorisee', 'Choisir la parabole : forme factorisée', 'Expression → courbe, par les racines.', '1SPE-403',
       [variation(QUELLE % FAC + choix_courbes([courbe('{{a}}*' + FR, d16('>', DR)), courbe('-({{a}})*' + FR, d16('<', DR)),
                                                courbe('{{a}}*' + FI, d16('>', DI)), courbe('-({{a}})*' + FI, d16('<', DI))]),
                  VR, [case('0', E16)],
                  ["$f(x)=0$ pour $x={{r}}$ ou $x={{s}}$ : la courbe coupe l'axe des abscisses en ces deux nombres.",
                   'La parabole est tournée ' + SENS + '.'], "Où la courbe coupe-t-elle l'axe des abscisses ?", CR)], spec16(v), level=2, delay=45)
AI = '{{if:a==1|-|}}'
FACI = '(x{{eval:r;+}})(x{{eval:s;+}})'
FACR = '(x{{eval:-r;+}})(x{{eval:-s;+}})'
ecrire('O16b-expression-de-la-courbe', "Choisir l'expression d'une parabole", 'Courbe → forme factorisée.', '1SPE-403',
       [variation(bloc(courbe('{{a}}*' + FR, d16('>', DR), taille='moyenne')) + '\n\nCette parabole représente la fonction :\n\n```choix\n'
                  + ''.join('- $f(x)=%s$\n' % e for e in [A + FACR, AI + FACR, A + FACI, AI + FACI]) + '```', VR, [case('0', E16)],
                  ["La courbe coupe l'axe des abscisses en ${{r}}$ et ${{s}}$ : $f(x)=a" + FACR + '$.',
                   'La parabole est tournée ' + SENS + ' : $a={{a}}$.'], "Lis d'abord les racines sur l'axe des abscisses.", CR)],
       spec16(v), level=2, delay=45)
SR, SI = '(x-({{h}}))^2+({{k}})', '(x+({{h}}))^2+({{k}})'
v = {'a': 1, 'h': 2, 'k': -3}
ecrire('O16c-courbe-forme-canonique', 'Choisir la parabole : forme canonique', 'Expression → courbe, par le sommet.', '1SPE-403',
       [variation(QUELLE % CAN + choix_courbes([courbe('{{a}}*' + SR, d16('>', 'de sommet ({{h}} ; {{k}})')),
                                                courbe('-({{a}})*' + SR, d16('<', 'de sommet ({{h}} ; {{k}})')),
                                                courbe('{{a}}*' + SI, d16('>', 'de sommet ({{eval:-h}} ; {{k}})')),
                                                courbe('-({{a}})*' + SI, d16('<', 'de sommet ({{eval:-h}} ; {{k}})'))]),
                  [var('a', '1|-1|2|-2'), var('h', '1..4;±'), var('k', '1..3;±')], [case('0', E16)],
                  ['Le sommet est $S({{h}}\\,;{{k}})$.', 'La parabole est tournée ' + SENS + '.'], 'Où est le sommet ?')],
       spec16(v), level=2, delay=45)
M_T = ['Regarde le sens de la parabole : le signe du coefficient de $x^2$ le donne.', "Calcule l'image de $1$ pour départager les courbes de même sens.",
       "Le sens et l'ouverture de la parabole sont à revoir.", "Le terme constant est l'image de $0$ : lis-le sur l'axe des ordonnées.",
       "Le sens de la parabole et l'image de $0$ sont à revoir."]
E1 = [err('1', 'Sens', M_T[0]), err('2', 'Ouverture', M_T[1]), err('3', 'Sens et ouverture', M_T[2])]
E2 = [err('1', 'Sens', M_T[0]), err('2', 'Terme constant', M_T[3]), err('3', 'Sens et terme constant', M_T[4])]
P1, S0 = 'passant par le point (1 ; {{%s}})', 'de sommet (0 ; {{%s}})'
w1, w2 = {'g': 1, 't': 1, 'a': 1, 'm': 2}, {'a': -1, 'c': 3}
ecrire('O16d-courbe-ax2-plus-c', 'Choisir la parabole : ax² et ax² + c', 'Sens, ouverture, terme constant.', '1SPE-403',
       [variation(QUELLE % (A + 'x^2') + choix_courbes([courbe('{{a}}*x^2', d16('>', P1 % 'a')), courbe('-({{a}})*x^2', d16('<', P1 % 'eval:-a')),
                                                        courbe('{{m}}*x^2', d16('>', P1 % 'm')), courbe('-({{m}})*x^2', d16('<', P1 % 'eval:-m'))]),
                  [var('g', '1|-1'), var('t', '1|2'), var('a', 'eval:g*t'), var('m', 'eval:g*(3-t)')], [case('0', E1)],
                  ['La parabole est tournée ' + SENS + ' et passe par le point $(1\\,;{{a}})$.'], "Regarde le sens, puis l'image de $1$."),
        variation(QUELLE % (A + 'x^2{{eval:c;+}}') + choix_courbes([courbe('{{a}}*x^2+({{c}})', d16('>', S0 % 'c')), courbe('-({{a}})*x^2+({{c}})', d16('<', S0 % 'c')),
                                                                    courbe('{{a}}*x^2-({{c}})', d16('>', S0 % 'eval:-c')), courbe('-({{a}})*x^2-({{c}})', d16('<', S0 % 'eval:-c'))]),
                  [var('a', '1..2;±'), var('c', '1..4;±')], [case('0', E2)],
                  ["La parabole est tournée " + SENS + " et coupe l'axe des ordonnées en ${{c}}$, l'image de $0$."], "Regarde le sens, puis l'image de $0$.")],
       spec16(w1, 0, E1) + spec16(w2, 1, E2), delay=45)

# --- Objectif 17 ------------------------------------------------------------------------------
ecrire = dossier(sys.argv[1], SD + ' > formes')
M_SA = 'Attention au signe dans la parenthèse : elle doit être nulle au sommet.'
M_AC = "Il manque le coefficient de $x^2$ : utilise le point $A$ pour le trouver."
M_RA = "Attention aux signes : chaque parenthèse s'annule en une racine."


def e17(coef):
    return [err(coef + '(x{{eval:h;+}})^2{{eval:k;+}}', "Signe de l'abscisse", M_SA), err('(x{{eval:-h;+}})^2{{eval:k;+}}', 'Coefficient non cherché', M_AC)]


FQ = '{{if:n<0|-|}}\\dfrac{ {{eval:abs(n)}} }{4}'
LU = 'La forme canonique de la fonction représentée par cette parabole est $f(x)=?$.'
v = {'a': 2, 'h': 1, 'k': -3, 't': 1, 'c': 2, 'y': -1}
ecrire('O17a-expression-sommet-et-point-lus', 'Retrouver une fonction : sommet lu sur la parabole', 'Sommet et point A à lire, a entier.', '1SPE-246',
       [variation(bloc(courbe('{{a}}*' + SR, 'Parabole qui passe par le point A, à coordonnées entières.', 'A({{c}} ; {{y}})', 'moyenne', 7)) + '\n\n' + LU,
                  [X, var('a', '1..3;±'), var('h', '1..3;±'), var('k', '1..3;±'), var('t', '-1|1'), var('c', 'eval:h+t'), var('y', 'eval:k+a')],
                  [case(CAN, e17(A), CANONIQUE)],
                  ['Le sommet est $S({{h}}\\,;{{k}})$ : $f(x)=a(x{{eval:-h;+}})^2{{eval:k;+}}$.',
                   'Le point $A({{c}}\\,;{{y}})$ donne $a{{eval:k;+}}={{y}}$, donc $a={{a}}$.', 'Donc $f(x)=' + CAN + '$.'],
                  'Lis le sommet, puis utilise le point $A$.')],
       [spec('2(x−1)²−3', 0, '2(x-1)^2-3', 'correct', v), spec('signe', 0, '2(x+1)^2-3', 'incorrect', v, M_SA),
        spec('coefficient non cherché', 0, '(x-1)^2-3', 'incorrect', v, M_AC)], level=3, delay=120)
v = {'a': -2, 'h': 3, 'k': 4, 'd': 2}
ecrire('O17c-expression-sommet-et-point-donnes', 'Retrouver une fonction : sommet et point donnés', 'Sans courbe.', '1SPE-246',
       [variation('Une parabole a pour sommet $S({{h}}\\,;{{k}})$ et passe par le point $A({{eval:h+d}}\\,;{{eval:k+a*d^2}})$.\n\n'
                  'La forme canonique de la fonction représentée est $f(x)=?$.',
                  [X, var('a', '2..3;±'), var('h', '1..4;±'), var('k', '1..6;±'), var('d', '1..3;±')], [case(CAN, e17(A), CANONIQUE)],
                  ['Le sommet donne $f(x)=a(x{{eval:-h;+}})^2{{eval:k;+}}$.',
                   'Le point $A$ donne $a\\times{{d;()}}^2{{eval:k;+}}={{eval:k+a*d^2}}$, donc $a={{a}}$.', 'Donc $f(x)=' + CAN + '$.'],
                  "Le sommet donne deux nombres de la forme canonique ; le point $A$ donne le dernier.")],
       [spec('−2(x−3)²+4', 0, '-2(x-3)^2+4', 'correct', v), spec('signe', 0, '-2(x+3)^2+4', 'incorrect', v, M_SA),
        spec('coefficient non cherché', 0, '(x-3)^2+4', 'incorrect', v, M_AC)], level=2, delay=120)
v = {'n': -1, 'h': 2, 'k': 3, 't': 1, 'c': 4, 'y': 2}
ecrire('O17d-expression-coefficient-fraction', 'Retrouver une fonction : coefficient en fraction', 'Sommet et point A à lire, a = ±1/4 ou ±3/4.', '1SPE-246',
       [variation(bloc(courbe('({{n}})/4*' + SR, 'Parabole qui passe par le point A, à coordonnées entières.', 'A({{c}} ; {{y}})', 'moyenne', 7)) + '\n\n' + LU,
                  [X, var('n', '1|3|-1|-3'), var('h', '1..3;±'), var('k', '1..3;±'), var('t', '-1|1'), var('c', 'eval:h+2*t'), var('y', 'eval:k+n')],
                  [case(FQ + '(x{{eval:-h;+}})^2{{eval:k;+}}', e17(FQ), CANONIQUE)],
                  ['Le sommet est $S({{h}}\\,;{{k}})$ : $f(x)=a(x{{eval:-h;+}})^2{{eval:k;+}}$.',
                   'Le point $A({{c}}\\,;{{y}})$ donne $4a{{eval:k;+}}={{y}}$, donc $a={{eval:n/4}}$.',
                   'Donc $f(x)=' + FQ + '(x{{eval:-h;+}})^2{{eval:k;+}}$.'], 'Lis le sommet, puis utilise le point $A$.')],
       [spec('−1/4(x−2)²+3', 0, '-\\frac{1}{4}(x-2)^2+3', 'correct', v), spec('signe', 0, '-\\frac{1}{4}(x+2)^2+3', 'incorrect', v, M_SA),
        spec('coefficient non cherché', 0, '(x-2)^2+3', 'incorrect', v, M_AC)], level=3, delay=120)
ecrire = dossier(sys.argv[1], SD + ' > racines')
v = {'a': 2, 'r': -2, 'd': 3, 's': 1, 'c': -1, 'y': -4}
ecrire('O17b-expression-racines-et-point-lus', 'Retrouver une fonction : racines lues sur la parabole', 'Racines et point A à lire, a entier.', '1SPE-252',
       [variation(bloc(courbe('{{a}}*' + FR, "Parabole qui coupe l'axe des abscisses en deux nombres entiers et passe par le point A.",
                              'A({{c}} ; {{y}})', 'moyenne', 9)) + '\n\nLa forme factorisée de la fonction représentée par cette parabole est $f(x)=?$.',
                  [X, var('a', '1|2|-1|-2'), var('r', '-5..1'), var('d', '3|4'), var('s', 'eval:r+d'), var('c', 'eval:r+1'), var('y', 'eval:a*(1-d)')],
                  [case(FAC, [err(A + FACI, 'Signes des racines', M_RA), err(FACR, 'Coefficient non cherché', M_AC)], {'pattern': 'u*($x+v)*($x+w)'})],
                  ["La courbe coupe l'axe des abscisses en ${{r}}$ et ${{s}}$ : $f(x)=a" + FACR + '$.',
                   'Le point $A({{c}}\\,;{{y}})$ donne $a\\times1\\times{{eval:1-d;()}}={{y}}$, donc $a={{a}}$.', 'Donc $f(x)=' + FAC + '$.'],
                  'Lis les racines, puis utilise le point $A$.', ['r != 0', 's != 0'])],
       [spec('2(x+2)(x−1)', 0, '2(x+2)(x-1)', 'correct', v), spec('signes', 0, '2(x-2)(x+1)', 'incorrect', v, M_RA),
        spec('coefficient non cherché', 0, '(x+2)(x-1)', 'incorrect', v, M_AC)], level=3, delay=120)
