"""Écrit les 12 modèles neufs du groupe « Équations et inéquations » (objectifs 12 à 17).

Usage : python3 docs/wip/questions/objectifs-2de-fonctions/g3.py scripts/questions/2de-objectifs-fonctions-equations

`f` est écrite « ligne + écart » : la ligne est la droite y = k ou celle de g, l'écart s'annule aux solutions.
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], EQ, N)
DOM = ' définie sur $\\left[{{lo;d}}\\,;{{hi;d}}\\right]$'
DEUX = 'Les courbes $' + CF + '$ et $' + CG + '$ ci-dessous représentent deux fonctions $f$ et $g$ définies sur $\\left[{{lo;d}}\\,;{{hi;d}}\\right]$'
LIGNE = '({{a}})*x+({{b}})'
AB = [var('a', '1|-1'), var('b', '-2..2')]
XK = '{{eval:min(-1,round(lo-0.75))}} ; {{eval:max(1,round(hi+0.75))}}'
YK = fenetre_y('k', -4, 6)
BORDS = 'a*lo+b,a*hi+b,a*lo+b+%d*c,a*hi+b+%d*c,a*(lo+hi)/2+b-5*c'
YG = '{{eval:min(-1,%s)-1;d}} ; {{eval:max(1,%s)+1;d}}' % ((BORDS % (5, 5),) * 2)
SUR = ' sur [{{lo;d}} ; {{hi;d}}]'


YCUB = '{{eval:min(-1,%s)-1;d}} ; {{eval:max(1,%s)+1;d}}' % (('a*lo+b,a*hi+b,a*lo+b-6*c,a*hi+b+6*c',) * 2)


def dessin(ecart, y, ligne, corrige='', description='Deux courbes C_f et C_g tracées dans le même repère.'):
    g = f'\ng(x) = {ligne}{SUR}   rouge   nom=C_g' if ligne != '{{k}}' else ('\ng(x) = {{k}}   rouge   pointillé' if corrige else '')
    if ligne == '{{k}}':
        description = 'Courbe d\'une fonction f.'
    return courbe(XK, y, f'f(x) = {ligne}+{ecart}{SUR}   bleu   nom=C_f' + g + corrige, description)


# --- Objectif 12 : f(x) = g(x) --------------------------------------------------------------------------------------
FIN12 = '\n\nRésous graphiquement l\'équation $f(x)=g(x)$. (Écris $\\varnothing$ s\'il n\'y a aucune solution.)\n\n$S=?$'
H12 = 'Où les deux courbes se coupent-elles ? Lis les abscisses.'


def egal(ecart, solutions, variables, valeurs_erreurs, conditions=None, y=YG):
    juste = ensemble(*solutions) if solutions else VIDE
    points = '\npoints: ' + ', '.join(f'{n}({x} ; {{{{eval:a*({x[2:-2]})+b}}}})' for n, x in zip('ABC', solutions)) if solutions else ''
    fin = f'Les courbes se coupent en des points d\'abscisses {", ".join("$" + s + "$" for s in solutions)} : $S={juste}$.' if len(solutions) > 1 else (
        f'Les courbes se coupent en un seul point, d\'abscisse ${solutions[0]}$ : $S={juste}$.' if solutions else 'Les courbes ne se coupent pas : l\'équation n\'a pas de solution, $S=\\varnothing$.')
    return variation(DEUX + '.\n\n' + dessin(ecart, y, LIGNE) + FIN12, AB + variables, [ens(juste, valeurs_erreurs)], ['Les solutions sont les abscisses des points communs aux deux courbes.', dessin(ecart, y, LIGNE, points or ' '), fin], H12, conditions)


ORDO = 'Tu as lu les ordonnées des points d\'intersection : les solutions sont leurs abscisses.'
PAR = '({{c}})*(x-({{p}}))*(x-({{q}}))'
VPAR = [var('p', '-4..0'), var('d', '2..4'), var('q', 'eval:p+d'), var('c', '1|-1')]
V2 = VPAR + [var('lo', 'eval:p-1'), var('hi', 'eval:q+1')]
VCUB = [var('p', '-4..0'), var('q', 'eval:p+2'), var('r', 'eval:p+4'), var('c', '0.5|-0.5'), var('lo', 'eval:p-0.5'), var('hi', 'eval:r+0.5')]
CUB = '({{c}})*(x-({{p}}))*(x-({{q}}))*(x-({{r}}))'
VBORD = [var('p', '-3..1'), var('q', 'eval:p+3'), var('c', '1|-1'), var('lo', 'eval:p-1'), var('hi', 'eval:p+2')]
VVIDE = [var('m', '-2..2'), var('t', '1|2'), var('c', '1|-1'), var('lo', 'eval:m-2'), var('hi', 'eval:m+2')]
LOIN = '({{c}})*((x-({{m}}))^2+{{t}})'
modele('O12a-egalite-graphique', 'Équation f(x) = g(x), lue sur les courbes : cas 1', 'Deux ou trois solutions.', '2-338',
       [egal(PAR, ['{{p}}', '{{q}}'], V2, [err(ensemble('{{eval:a*p+b}}', '{{eval:a*q+b}}'), 'Ordonnées', ORDO), err('\\{ {{p}} \\}', 'Une solution oubliée', 'Les courbes se coupent plusieurs fois : il manque une solution.')], ['abs(a*p+b-p)+abs(a*q+b-q) != 0', 'abs(a*p+b-q)+abs(a*q+b-p) != 0']),
        egal(CUB, ['{{p}}', '{{q}}', '{{r}}'], VCUB, [err(ensemble('{{p}}', '{{r}}'), 'Une solution oubliée', 'Les courbes se coupent plusieurs fois : il manque une solution.')], y=YCUB)],
       [{'a': 1, 'b': 1, 'p': -2, 'd': 3, 'c': 1}, {'a': 1, 'b': 0, 'p': -2, 'c': 0.5}], delay=60)
modele('O12b-egalite-graphique', 'Équation f(x) = g(x), lue sur les courbes : cas 2', 'Une seule solution ou aucune.', '2-338',
       [egal(PAR, ['{{p}}'], VBORD, [err('\\{ {{eval:a*p+b}} \\}', 'Ordonnée', 'Tu as lu l\'ordonnée du point d\'intersection : la solution est son abscisse.')], ['a*p+b != p']),
        egal(LOIN, [], VVIDE, [err('\\{ 0 \\}', '0 pour « aucune »', '« Aucune solution » s\'écrit $\\varnothing$ : ta réponse veut dire que $0$ est solution.')])],
       [{'a': 1, 'b': 1, 'p': -1, 'c': 1}, {'a': 1, 'b': 1, 'm': 1, 't': 2, 'c': 1}], delay=60)

# --- Objectifs 13 et 14 : f(x) < k, f(x) < g(x) -------------------------------------------------------------------------
STRICT = 'Regarde le signe : aux points communs, y a-t-il égalité ? Sont-ils acceptés ?'
COTE = 'Tu as pris les abscisses où l\'inégalité est fausse : regarde quelle courbe est au-dessus.'
MOTS = ['strictement en dessous', 'en dessous ou sur', 'strictement au-dessus', 'au-dessus ou sur']
COL = {'k': ('{{k}}', YK, [var('k', '-3..3')], 'la droite d\'équation $y={{k}}$', '{{k}}'), 'g': (LIGNE, YG, AB, '$' + CG + '$', 'g(x)')}


def inequation(membre, s, ecart, variables, morceaux, autres):
    """`morceaux` : bornes (gauche, droite) avec leur crochet, None = suit le signe ; `autres` : le complémentaire."""
    ligne, y, debut, nom, droite = COL[membre]

    def ecrire(liste, large):
        dedans = []
        for g, u, v, d in liste:
            g = g or ('[' if large else ']')
            d = d or (']' if large else '[')
            dedans.append((g, u, v, d))
        return dedans

    def union(liste):
        return '\\cup'.join(f'{g}{u};{v}{d}' for g, u, v, d in liste) or VIDE

    large = s in (1, 3)
    juste, inverse, faux = ecrire(morceaux, large), ecrire(morceaux, not large), ecrire(autres, not large)
    vert = ''.join(f'\n{h}(x) = {ligne}+{ecart} sur {g}{u} ; {v}{d}   vert\n{t}(x) = 0 sur {g}{u} ; {v}{d}   vert' for h, t, (g, u, v, d) in zip('hu', 'tv', juste))
    if len(morceaux) == 1 and not autres:
        erreurs = [err('\\mathbb{R}', 'ℝ au lieu de l\'ensemble de définition', 'La fonction $f$ n\'est pas définie partout : lis son ensemble de définition dans l\'énoncé.'), err(VIDE, 'Aucune solution', COTE)]
    elif not morceaux:
        erreurs = [err(union(faux), 'Tout l\'ensemble', COTE)]
    else:
        erreurs = [err(union(inverse), 'Crochets', STRICT), err(union(faux), 'Mauvais côté', COTE)]
    intro = (LA + DOM) if membre == 'k' else DEUX
    fin = f'On garde les abscisses des points de $' + CF + f'$ situés {MOTS[s]} {"de " if s in (0, 2) else ""}{nom}'.replace('dessous ou sur', 'dessous de').replace('au-dessus ou sur', 'au-dessus de')
    fin += (', points communs compris.' if large and autres and morceaux else '.')
    if not morceaux:
        fin += ' Il n\'y en a aucun.'
    elif not autres:
        fin += ' Tous conviennent.'
    return variation(intro + '.\n\n' + dessin(ecart, y, ligne) + f'\n\nRésous graphiquement l\'inéquation $f(x){SIGNES[s]}{droite}$. (Écris $\\varnothing$ s\'il n\'y a aucune solution.)\n\n$S=?$',
                     debut + variables, [ens(union(juste), erreurs)], [fin, dessin(ecart, y, ligne, vert or ' '), f'$S={union(juste)}$'],
                     'Repère les points de $' + CF + '$ qui conviennent, puis lis leurs abscisses.' if membre == 'k' else 'Quelle courbe doit être au-dessus de l\'autre ? Repère d\'abord les points communs.')


def fixe(variables, c):
    return [dict(v, expression=c) if v['name'] == 'c' else v for v in variables]


DEDANS = [(None, '{{p}}', '{{q}}', None)]
DEHORS = [('[', '{{lo}}', '{{p}}', None), (None, '{{q}}', '{{hi}}', ']')]
GAUCHE = [('[', '{{lo}}', '{{p}}', None)]
DROITE = [(None, '{{p}}', '{{hi}}', ']')]
ENTIER = [('[', '{{lo}}', '{{hi}}', ']')]
J = {'k': {'k': 2}, 'g': {'a': 1, 'b': 1}}


def un_intervalle(m):
    sortie = [inequation(m, s, PAR, fixe(V2, '1' if s < 2 else '-1'), DEDANS, DEHORS) for s in range(4)]
    # Écart c(x-p)(x-p-3) sur [p-1 ; p+2] : positif à gauche de p, négatif à droite, si c = 1.
    return sortie + [inequation(m, s, PAR, fixe(VBORD, c), sol, autre) for s, c, sol, autre in
                     ((0, '1', DROITE, GAUCHE), (1, '-1', GAUCHE, DROITE), (2, '-1', DROITE, GAUCHE), (3, '1', GAUCHE, DROITE))]


def reunion(m):
    return [inequation(m, s, PAR, fixe(V2, '-1' if s < 2 else '1'), DEHORS, DEDANS) for s in range(4)]


J1 = [{'p': -2, 'd': 3, 'c': 1}] * 2 + [{'p': -2, 'd': 3, 'c': -1}] * 2 + [{'p': -1, 'c': c} for c in (1, -1, -1, 1)]
J2 = [{'p': -2, 'd': 3, 'c': -1}] * 2 + [{'p': -2, 'd': 3, 'c': 1}] * 2
QUATRE = 'Les quatre signes, '
T13, T14 = 'Inéquation f(x) < k, lue sur la courbe : cas ', 'Inéquation f(x) < g(x), lue sur les courbes : cas '
modele('O13a-inequation-k', T13 + '1', QUATRE + 'un intervalle.', '2-448', un_intervalle('k'), [{**J['k'], **j} for j in J1], delay=60)
modele('O13b-inequation-k', T13 + '2', QUATRE + 'une réunion d\'intervalles.', '2-448', reunion('k'), [{**J['k'], **j} for j in J2], delay=75)
modele('O13c-inequation-k', T13 + '3', QUATRE + 'aucune solution ou tout l\'ensemble de définition.', '2-448',
       [inequation('k', s, LOIN, fixe(VVIDE, c), ENTIER if (c == '1') == (s > 1) else [], [] if (c == '1') == (s > 1) else ENTIER) for s in range(4) for c in ('1', '-1')],
       [{'k': 2, 'm': 1, 't': 1, 'c': c} for _ in range(4) for c in (1, -1)], delay=60)
modele('O14a-inequation-g', T14 + '1', QUATRE + 'un intervalle.', '2-453', un_intervalle('g'), [{**J['g'], **j} for j in J1], delay=75)
modele('O14b-inequation-g', T14 + '2', QUATRE + 'une réunion d\'intervalles.', '2-453', reunion('g'), [{**J['g'], **j} for j in J2], delay=90)

# --- Objectifs 15 et 16 : tableau de valeurs -------------------------------------------------------------------------------
FCT = [('x^2+{{a}}x', '(({u})^2+10*a*({u}))/100', 'round((u^2+10*a*u)/100+0.5)', 'croissante'), ('{{c}}-x^2', 'c-({u})^2/100', 'round(c-u^2/100-0.5)', 'décroissante')]
VT = [[var('a', '1..4'), var('u', '11..34'), var('j', '1..3'), var('s', 'eval:u-j')], [var('c', '10..20'), var('u', '11..29'), var('j', '1..3'), var('s', 'eval:u-j')]]


def tableau(i):
    return '\n\nUn tableur donne ce tableau de valeurs :\n\n| $x$ | $f(x)$ |\n|---|---|\n' + ''.join('| ${{eval:(s+%d)/10;d}}$ | ${{eval:%s;d}}$ |\n' % (r, FCT[i][1].format(u=f's+{r}')) for r in range(6))


def cadre(i):
    f = FCT[i][1]
    bas, haut = f.format(u='u'), f.format(u='u+1')
    return [f'{bas} < k' if i == 0 else f'{bas} > k', f'{haut} > k' if i == 0 else f'{haut} < k', 'mod(u,10) != 0', 'mod(u+1,10) != 0']


def contexte(i):
    return f'On considère la fonction $f$ définie sur $[0\\,;+\\infty[$ par $f(x)={FCT[i][0]}$. Elle est {FCT[i][3]}. On note $\\alpha$ la solution de l\'équation $f(x)={{{{k}}}}$.' + tableau(i)


BASE = [VT[i] + [var('k', 'eval:' + FCT[i][2])] for i in range(2)]
modele('O15a-encadrer-tableau', 'Encadrer la solution de f(x) = k avec un tableau de valeurs', 'Fonction croissante ou décroissante, à 0,1 près.', '2-336',
       [variation(contexte(i) + '\nEncadre $\\alpha$ à $0{,}1$ près.\n\n$$?<\\alpha<?$$', BASE[i],
                  [deci('{{eval:u/10;d}}', [err('{{eval:%s;d}}' % FCT[i][1].format(u='u'), 'Valeur de f(x)', 'C\'est une valeur de f(x) : la solution se lit dans la colonne des x.'), err('{{eval:(u-1)/10;d}}', 'Ligne trop haute', 'Cherche les deux lignes qui se suivent entre lesquelles $f(x)$ passe par ${{k}}$.')]), deci('{{eval:(u+1)/10;d}}', [err('{{eval:%s;d}}' % FCT[i][1].format(u='u+1'), 'Valeur de f(x)', 'C\'est une valeur de f(x) : la solution se lit dans la colonne des x.'), err('{{eval:(u+2)/10;d}}', 'Ligne trop basse', 'Prends deux lignes qui se suivent : l\'encadrement doit être à $0{,}1$ près.')])],
                  ['On cherche deux lignes qui se suivent, avec ${{k}}$ entre les deux valeurs de $f(x)$.', '$f({{eval:u/10;d}})={{eval:%s;d}}$ et $f({{eval:(u+1)/10;d}})={{eval:%s;d}}$, donc ${{eval:u/10;d}}<\\alpha<{{eval:(u+1)/10;d}}$.' % (FCT[i][1].format(u='u'), FCT[i][1].format(u='u+1'))],
                  'Entre quelles lignes $f(x)$ passe-t-il par ${{k}}$ ?', cadre(i)) for i in range(2)],
       [{'a': 2, 'u': 14, 'j': 2, 'k': 5}, {'c': 12, 'u': 17, 'j': 2, 'k': 9}], delay=60)


def avec_tableau(i, s):
    gauche = (i == 0) == (s < 2)
    fermant, ouvrant = ('\\right]', '\\left[') if s in (1, 3) else ('\\right[', '\\left]')
    lo, hi = '{{eval:s/10;d}}', '{{eval:(s+5)/10;d}}'
    options = [f'$\\left[{lo}\\,;\\alpha{fermant}$', f'${ouvrant}\\alpha\\,;{hi}\\right]$', '$\\left]{{eval:u/10;d}}\\,;{{eval:(u+1)/10;d}}\\right[$', f'$\\left[{lo}\\,;{hi}\\right]$']
    juste = 0 if gauche else 1
    return qcm(contexte(i) + f'\nSur $\\left[{lo}\\,;{hi}\\right]$, l\'ensemble des solutions de l\'inéquation $f(x){SIGNES[s]}{{{{k}}}}$ est :', options, juste,
               {1 - juste: ('Mauvais côté', 'Lis une valeur de $f(x)$ dans la première ligne : l\'inégalité y est-elle vraie ?'), 2: ('Encadrement de α', 'Tu as donné l\'encadrement de la solution de l\'équation, pas les solutions de l\'inéquation.'), 3: ('Tout l\'intervalle', 'Teste la première et la dernière ligne : l\'inégalité est-elle vraie dans les deux ?')},
               BASE[i], [f'La fonction est {FCT[i][3]} et $f(\\alpha)={{{{k}}}}$ : l\'inégalité $f(x){SIGNES[s]}{{{{k}}}}$ est vraie {"avant" if gauche else "après"} $\\alpha$.',
                         f'En $\\alpha$, il y a égalité : $\\alpha$ {"convient" if s in (1, 3) else "ne convient pas"}. L\'ensemble des solutions est {options[juste]}.'],
               'Compare $f(x)$ à ${{k}}$ sur les premières lignes, puis sur les dernières.', cadre(i))


modele('O16a-inequation-tableau', 'Résoudre f(x) < k avec un tableau de valeurs', 'Fonction croissante ou décroissante, les quatre signes.', '2-448',
       [avec_tableau(i, s) for i, s in ((0, 0), (0, 3), (1, 2), (1, 1), (0, 1), (1, 0))], [{'a': 2, 'u': 14, 'j': 2, 'k': 5} if i == 0 else {'c': 12, 'u': 17, 'j': 2, 'k': 9} for i in (0, 0, 1, 1, 0, 1)], delay=60)

# --- Objectif 17 : choisir la méthode ----------------------------------------------------------------------------------------
METH = ['une lecture sur la courbe', 'un calcul : on résout l\'équation', 'un tableau de valeurs, avec un pas de plus en plus petit']
H17 = 'Que connaît-on : la courbe, la formule ? Veut-on une valeur exacte ou approchée ?'


def methode(enonce, juste, messages, variables, etape, conditions=None):
    return qcm(enonce + '\n\nLa méthode adaptée est :', METH, juste, {i: (['Courbe', 'Calcul', 'Tableau'][i], m) for i, m in messages.items()}, variables, [etape], H17, conditions)


SANS = {1: 'Il n\'y a pas de formule : quelle équation écrirait-on ?', 2: 'Il n\'y a pas de formule : comment remplir le tableau ?'}
EXACT = {0: 'Une lecture donne une valeur approchée, pas la valeur exacte.', 2: 'Un tableau donne un encadrement, pas la valeur exacte.'}
APP = {0: 'Un dessin ne permet pas de lire une valeur au centième près.', 1: 'On ne sait pas isoler $x$ dans cette équation.'}
OPT17 = {'intent': 'method'}
K = [var('k', '2..9')]
T17 = 'Choisir une méthode pour résoudre f(x) = k : cas '
CS = 'Sans formule, on ne peut ni calculer ni remplir un tableau : il reste la lecture sur la courbe, qui donne une valeur approchée.'
modele('O17a-methode-courbe', T17 + '1', 'On n\'a que la courbe.', '2-336',
       [methode('On a la courbe d\'une fonction $f$, mais pas sa formule. On veut résoudre $f(x)={{k}}$.', 0, SANS, K, CS),
        methode('Un appareil a tracé la courbe de la température d\'un four en fonction du temps. On n\'a aucune formule. On cherche quand la température a atteint ${{eval:10*k}}~\\unit{°C}$.', 0, SANS, [var('k', '8..18')], CS),
        methode('Un livre donne seulement le dessin de la courbe d\'une fonction $f$. On cherche les antécédents de ${{k}}$ par $f$.', 0, SANS, K, CS)], [{'k': 3}, {'k': 12}, {'k': 3}], options=OPT17, delay=30)
VE = ' On veut la valeur exacte de '
modele('O17b-methode-calcul', T17 + '2', 'On veut la valeur exacte et l\'équation se résout.', '2-336',
       [methode(DEFF % '{{a}}x{{b;+}}' + VE + 'la solution de $f(x)={{k}}$.', 1, EXACT, [var('a', '3..9'), var('b', '1..9;±'), var('k', '2..9')], '${{a}}x{{b;+}}={{k}}$ est une équation du premier degré : on sait la résoudre, et le calcul donne la valeur exacte.'),
        methode(DEFF % '(x{{p;+}})({{a}}x{{b;+}})' + VE + 'chaque solution de $f(x)=0$.', 1, EXACT, [var('p', '1..9;±'), var('a', '3|7'), var('b', '1|2|4|5')], 'C\'est une équation produit nul : on sait la résoudre, et le calcul donne les valeurs exactes.'),
        methode(DEFF % '\\dfrac{ {{a}} }{x{{b;+}}}' + VE + 'la solution de $f(x)={{k}}$.', 1, EXACT, [var('a', '2..9'), var('b', '1..9;±'), var('k', '2..9')], 'On sait résoudre cette équation : elle donne ${{k}}(x{{b;+}})={{a}}$, du premier degré. Le calcul donne la valeur exacte.')],
       [{'a': 7, 'b': 2, 'k': 5}, {'p': 2, 'a': 3, 'b': 4}, {'a': 5, 'b': 2, 'k': 3}], options=OPT17, delay=30)
ON17 = ' On ne sait pas résoudre l\'équation $f(x)={{k}}$ par le calcul. On veut sa solution à $0{,}01$ près.'
ET17 = 'On ne sait pas isoler $x$ et un dessin ne donne pas le centième. Un tableau de valeurs de plus en plus fin encadre la solution aussi précisément qu\'on veut.'
modele('O17c-methode-tableau', T17 + '3', 'On veut une valeur approchée et on ne sait pas résoudre.', '2-336',
       [methode(DEFF % f + ON17, 2, APP, [var('a', '2..6'), var('k', '5..19')], ET17) for f in ('x^3+{{a}}x', 'x^3+x^2+{{a}}x', '\\sqrt{x}+{{a}}x^3')], [{'a': 2, 'k': 7}] * 3, options=OPT17, delay=30)
