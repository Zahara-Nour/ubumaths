"""Écrit les 13 modèles neufs du groupe « Inéquations » (objectifs 15 à 19).

Usage : python3 docs/wip/questions/objectifs-2de-reference/g4.py scripts/questions/2de-objectifs-reference-inequations

Un signe = une variation. `dedans`, `dehors` : crochets d'une borne selon que l'inégalité est large ou stricte.
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], CARRE + ' > x² = k, x² < k', N)
R = {'consigne': 'Résous.'}
MOTS = ['strictement en dessous de', 'en dessous de', 'strictement au-dessus de', 'au-dessus de']
ECHANGE = 'Tu as pris l\'autre côté : teste un nombre de ta réponse dans l\'inéquation.'


def crochets(s):
    """(ouvre, ferme) : crochets d'une borne comprise si l'inégalité est large, exclue sinon."""
    return ('[', ']') if s in (1, 3) else (']', '[')


def entre(a, b, s):
    o, f = crochets(s)
    return [(o, a, b, f)]


def hors(a, b, s):
    o, f = crochets(s)
    return [(']', '-' + OO, a, f), (o, b, '+' + OO, '[')]


def avant(a, s):
    return [(']', '-' + OO, a, crochets(s)[1])]


def apres(a, s):
    return [(crochets(s)[0], a, '+' + OO, '[')]


def inverser(s):
    """Même sens, crochets inversés."""
    return s ^ 1


def bords(m):
    return err(union(m), 'Crochets', '')


def ineq(gauche, s, k, variables, juste, erreurs, etapes, dessin, hint, cond=None):
    erreurs = [dict(e, message=LARGE if s in (1, 3) else STRICT) if not e['message'] else e for e in erreurs]
    fin = f'$S={union(juste) if isinstance(juste, list) else juste}$'
    return equation(f'{gauche}{SIGNES[s]}{k}', variables, union(juste) if isinstance(juste, list) else juste, erreurs, etapes + ([dessin] if dessin else []) + [fin], hint, cond)


def lecture(s):
    return f'On garde les abscisses des points de la courbe situés {MOTS[s]} la droite{", points communs compris" if s in (1, 3) else ""}.'


# --- Objectifs 15 et 16 : x² < k et |x| < k ------------------------------------------------------------------------------
LOIN = 100
NEGA = 'Pense aux nombres négatifs : teste −100 dans l\'inéquation.'


def symetrique(f, s, borne, plan, k, y, variables, cond=None, faux=None):
    """`borne` : solution positive de f(x) = k ; `plan` : la même pour le dessin."""
    dedans = s < 2
    a = '-' + borne
    juste = entre(a, borne, s) if dedans else hors(a, borne, s)
    autre = hors(a, borne, s) if dedans else entre(a, borne, s)
    moitie = avant(borne, s) if dedans else apres(borne, s)
    inverses = entre(a, borne, inverser(s)) if dedans else hors(a, borne, inverser(s))
    erreurs = [err(union(moitie), 'Nombres négatifs oubliés', NEGA), err(union(autre), 'Mauvais côté', ECHANGE), bords(inverses)]
    if faux:
        erreurs.append(err(union(entre('-' + faux, faux, s) if dedans else hors('-' + faux, faux, s)), 'Racine carrée oubliée', 'Les bornes sont les nombres dont le carré est le second membre : prends la racine carrée.'))
    vert = [(crochets(s)[0], f'-({plan})', plan, crochets(s)[1])] if dedans else [('[', f'-{LOIN}', f'-({plan})', crochets(s)[1]), (crochets(s)[0], plan, str(LOIN), ']')]
    gauche, formule, nom = ('x^2', 'x^2', 'carré') if f == 'carre' else (AX, 'abs(x)', 'valeur absolue')
    large = f'{{{{eval:-ceil({plan})-2}}}} ; {{{{eval:ceil({plan})+2}}}}'
    return ineq(gauche, s, k.replace('\\frac', '\\dfrac'), variables, juste, erreurs,
                [f'L\'équation ${gauche}={k.replace(chr(92) + "frac", chr(92) + "dfrac")}$ a deux solutions : ${a.replace(chr(92) + "frac", chr(92) + "dfrac")}$ et ${borne.replace(chr(92) + "frac", chr(92) + "dfrac")}$.', lecture(s)],
                graphique(formule, large, y, k if '\\' not in k else '{{p}}/{{q}}', vert, f'Courbe de la fonction {nom}, droite y = k en pointillés, partie cherchée en vert.'),
                'Imagine la courbe et la droite horizontale $y=k$ : quels points de la courbe conviennent ?', cond)


VC, VR = [var('n', '2..5')], [var('k', '2|3|5|6|7|10|11|13|14|15')]
YC, YR = '-3 ; {{eval:n^2+6}}', '-2 ; {{eval:k+5}}'


def carres(signes):
    return [symetrique('carre', s, '{{n}}', '{{n}}', '{{eval:n^2}}', YC, VC, faux='{{eval:n^2}}') for s in signes] + [symetrique('carre', s, '\\sqrt{ {{k}} }', 'sqrt({{k}})', '{{k}}', YR, VR, faux='{{k}}') for s in signes]


JC = [{'n': 3}] * 2 + [{'k': 5}] * 2
T = 'Résoudre une inéquation x² < k : cas '
modele('O15a-carre-entre', T + '1', 'k positif, signe < ou ⩽ : un intervalle.', '2-463', carres((0, 1)), JC, delay=45, **R)
modele('O15b-carre-dehors', T + '2', 'k positif, signe > ou ⩾ : deux intervalles.', '2-463', carres((2, 3)), JC, delay=60, **R)
PRIVE = '\\mathbb{R}\\setminus\\{ 0 \\}'


def jamais(f, s, borne, variables, k='{{k}}'):
    """Second membre strictement négatif : ∅ ou ℝ."""
    un = 'Un carré' if f == 'carre' else 'Une valeur absolue'
    fem = '' if f == 'carre' else 'e'
    neg = 'négatif' if f == 'carre' else 'négative'
    gauche = 'x^2' if f == 'carre' else AX
    juste, autre = (VIDE, '\\mathbb{R}') if s < 2 else ('\\mathbb{R}', VIDE)
    return ineq(gauche, s, '-' + k, variables, juste, [err(autre, 'Tous les réels et aucun échangés', f'{un} n\'est jamais {neg} : teste l\'inéquation avec x = 0, puis avec x = 10.'), err(union(entre('-' + borne, borne, s) if s < 2 else hors('-' + borne, borne, s)), 'Signe du second membre oublié', 'Le second membre est négatif : regarde bien son signe.')],
                [f'{un} est toujours positi{"f" if f == "carre" else "ve"} ou nul{"" if not fem else "le"}, donc strictement plus grand{fem} que $-{k}$.', 'Aucun nombre ne convient.' if s < 2 else 'Tous les nombres conviennent.'], None,
                f'{un} peut-{"il" if not fem else "elle"} être {neg} ?')


def zero(f, s):
    gauche, un, o = ('x^2', 'Un carré', '') if f == 'carre' else (AX, 'Une valeur absolue', 'e')
    rep = [VIDE, '\\{ 0 \\}', PRIVE, '\\mathbb{R}']
    m = [('0 accepté', '\\{ 0 \\}', 'Pour x = 0, y a-t-il égalité ? L\'inégalité stricte est-elle vraie ?'), ('0 oublié', VIDE, 'Teste x = 0 : l\'inégalité est-elle vraie ?'),
         ('0 accepté', '\\mathbb{R}', 'Teste x = 0 : l\'inégalité stricte est-elle vraie ?'), ('0 oublié', PRIVE, 'Teste x = 0 : l\'inégalité est-elle vraie ?')][s]
    moitie = [union(x) for x in ([(']', '-' + OO, '0', '[')], [(']', '-' + OO, '0', ']')], [(']', '0', '+' + OO, '[')], [('[', '0', '+' + OO, '[')])][s]
    fin = ['Il n\'est jamais strictement négatif', 'Le seul nombre qui convient est $0$', 'Tous les nombres conviennent, sauf $0$', 'Tous les nombres conviennent'][s]
    if o and s == 0:
        fin = 'Elle n\'est jamais strictement négative'
    return ineq(gauche, s, '0', [], rep[s], [err(m[1], m[0], m[2]), err(moitie, 'Signe de x', 'Un nombre négatif convient-il ? Teste −1, puis 1.')],
                [f'{un} est toujours positi{"ve" if o else "f"} ou nul{"le" if o else ""}, et nul{"le" if o else ""} seulement pour $x=0$. {fin}.'], None, 'Teste l\'inéquation avec $x=0$, puis avec un nombre positif et un nombre négatif.')


K9 = [var('k', '1..9')]
JN = [{'k': 5}] * 4 + [{}] * 4
modele('O15c-carre-negatif-ou-nul', T + '3', 'k négatif ou nul.', '2-463', [jamais('carre', s, '\\sqrt{ {{k}} }', K9) for s in range(4)] + [zero('carre', s) for s in range(4)], JN, delay=45, **R)
NA, T = ABS + ' > équations et inéquations', 'Résoudre une inéquation |x| < k : cas '
VA, VF = [var('k', '1..8')], [var('p', '1..9'), var('q', '2..9')]
YA, YF = '-2 ; {{eval:k+3}}', '-1 ; {{eval:ceil(p/q)+2}}'
FQ = '\\frac{ {{p}} }{ {{q}} }'


def absolues(signes):
    return [symetrique('abs', s, '{{k}}', '{{k}}', '{{k}}', YA, VA) for s in signes] + [symetrique('abs', s, FQ, '{{p}}/{{q}}', FQ, YF, VF, ['gcd(p,q) == 1']) for s in signes]


JA = [{'k': 3}] * 2 + [{'p': 5, 'q': 2}] * 2
modele('O16a-valeur-absolue-entre', T + '1', 'k positif, signe < ou ⩽ : un intervalle.', '2-460', absolues((0, 1)), JA, noeud=NA, delay=45, **R)
modele('O16b-valeur-absolue-dehors', T + '2', 'k positif, signe > ou ⩾ : deux intervalles.', '2-460', absolues((2, 3)), JA, noeud=NA, delay=60, **R)
modele('O16c-valeur-absolue-negatif-ou-nul', T + '3', 'k négatif ou nul.', '2-460', [jamais('abs', s, '{{k}}', K9) for s in range(4)] + [zero('abs', s) for s in range(4)], JN, noeud=NA, delay=45, **R)

# --- Objectif 17 : 1/x < k -------------------------------------------------------------------------------------------------
NI, T = INV + ' > 1/x = k, 1/x < k', 'Résoudre une inéquation 1/x < k : cas '
V17 = [var('k', '2..5')]
B, HINV = '\\frac{1}{ {{k}} }', 'Imagine les deux branches de la courbe et la droite horizontale $y=k$. Que se passe-t-il pour $x<0$ ? Pour $x>0$ ?'
ZEXC = '0 n\'a pas d\'inverse : il n\'est jamais solution.'


def inv_un(s, neg):
    """1/x > k ou 1/x < -k (k > 0) : un seul intervalle, collé à 0."""
    o, f = crochets(s)
    m = '-' if neg else ''
    b = m + B
    juste = [(o, b, '0', '[')] if neg else [(']', '0', b, f)]
    inclus = [(o, b, '0', ']')] if neg else [('[', '0', b, f)]
    loin = avant(b, s) if neg else apres(b, s)
    zinv = [(crochets(inverser(s))[0], b, '0', '[')] if neg else [(']', '0', b, crochets(inverser(s))[1])]
    faux = [(o, '-{{k}}', '0', '[')] if neg else [(']', '0', '{{k}}', f)]
    vert = [(o, '-1/{{k}}', '0', '[')] if neg else [(']', '0', '1/{{k}}', f)]
    cote = 'positif' if neg else 'négatif'
    return ineq(IX, s, m + '{{k}}', V17, juste, [err(union(loin), 'Mauvais côté', ECHANGE), err(union(inclus), '0 compris', ZEXC), bords(zinv), err(union(faux), 'Inverse oublié', 'La borne est l\'inverse du second membre.')],
                [f'Si $x$ est {cote}, son inverse est {cote} : il ne convient pas.', f'Si $x$ est {"négatif" if neg else "positif"} : la fonction inverse est décroissante et $\\dfrac{{1}}{{x}}={m}{{{{k}}}}$ pour $x={m}\\dfrac{{1}}{{ {{{{k}}}} }}$. {lecture(s)}'],
                graphique('1/x', '-3 ; 3', '-7 ; 7', m + '{{k}}', vert, 'Hyperbole de la fonction inverse, droite y = k en pointillés, partie cherchée en vert.'), HINV)


def inv_zero(s):
    neg = s < 2
    juste = [(']', '-' + OO, '0', '[')] if neg else [(']', '0', '+' + OO, '[')]
    autre = [(']', '0', '+' + OO, '[')] if neg else [(']', '-' + OO, '0', '[')]
    inclus = [(']', '-' + OO, '0', ']')] if neg else [('[', '0', '+' + OO, '[')]
    return ineq(IX, s, '0', [], juste, [err(union(autre), 'Mauvais côté', 'Un nombre et son inverse ont le même signe.'), err(union(inclus), '0 compris', ZEXC)],
                [f'Un nombre et son inverse ont le même signe : il faut que $x$ soit {"négatif" if neg else "positif"}. $0$ n\'a pas d\'inverse, il est exclu.'], None, 'Un nombre et son inverse ont-ils le même signe ? Et le nombre $0$ ?')


modele('O17a-inverse-un-intervalle', T + '1', 'Un seul intervalle.', '2-466', [inv_un(2, False), inv_un(3, False), inv_un(0, True), inv_un(1, True)] + [inv_zero(s) for s in range(4)], [{'k': 2}] * 4 + [{}] * 4, noeud=NI, delay=60, **R)


def inv_deux(s, neg):
    """1/x < k ou 1/x > -k (k > 0) : deux intervalles."""
    o, f = crochets(s)
    m = '-' if neg else ''
    b = m + B

    def morceaux(sens):
        oo, ff = crochets(sens)
        return [(']', '-' + OO, b, ff), (']', '0', '+' + OO, '[')] if neg else [(']', '-' + OO, '0', '['), (oo, b, '+' + OO, '[')]

    seul = avant(b, s) if neg else apres(b, s)
    autre = [(o, b, '0', '[')] if neg else [(']', '0', b, f)]
    vert = [('[', '-100', '-1/{{k}}', f), (']', '0', '100', ']')] if neg else [('[', '-100', '0', '['), (o, '1/{{k}}', '100', ']')]
    tout = 'positif' if neg else 'négatif'
    return ineq(IX, s, m + '{{k}}', V17, morceaux(s), [err(union(seul), 'Nombres ' + tout + 's oubliés', f'Teste un nombre {tout} dans l\'inéquation : convient-il ?'), err(union(autre), 'Mauvais côté', ECHANGE), bords(morceaux(inverser(s)))],
                [f'Si $x$ est {tout}, son inverse est {tout} : tous les nombres {tout}s conviennent.', f'Si $x$ est {"négatif" if neg else "positif"} : la fonction inverse est décroissante et $\\dfrac{{1}}{{x}}={m}{{{{k}}}}$ pour $x={m}\\dfrac{{1}}{{ {{{{k}}}} }}$. {lecture(s)}'],
                graphique('1/x', '-3 ; 3', '-7 ; 7', m + '{{k}}', vert, 'Hyperbole de la fonction inverse, droite y = k en pointillés, partie cherchée en vert.'), HINV)


modele('O17b-inverse-deux-intervalles', T + '2', 'Deux intervalles.', '2-466', [inv_deux(0, False), inv_deux(1, False), inv_deux(2, True), inv_deux(3, True)], [{'k': 2}] * 4, noeud=NI, delay=75, **R)

# --- Objectif 18 : √x < k --------------------------------------------------------------------------------------------------
NR, T = RAC + ' > √x = k, √x < k', 'Résoudre une inéquation √x < k : cas '
V18 = [var('k', '2..6')]
K2 = '{{eval:k^2}}'
H18 = 'Pour quels nombres $\\sqrt{x}$ existe-t-elle ? Quel nombre a pour racine carrée le second membre ?'


def rac(s):
    o, f = crochets(s)
    dedans = s < 2
    juste = [('[', '0', K2, f)] if dedans else apres(K2, s)
    inverse = [('[', '0', K2, crochets(inverser(s))[1])] if dedans else apres(K2, inverser(s))
    racine = [('[', '0', '\\sqrt{ {{k}} }', f)] if dedans else apres('\\sqrt{ {{k}} }', s)
    erreurs = [err(union(avant(K2, s)), 'x ⩾ 0 oublié', 'Un nombre négatif n\'a pas de racine carrée : il n\'est pas solution.')] if dedans else [err(union([('[', '0', K2, f)]), 'Mauvais côté', ECHANGE)]
    vert = [('[', '0', '{{k}}^2', f)] if dedans else [(o, '{{k}}^2', '200', ']')]
    return ineq(RX, s, '{{k}}', V18, juste, erreurs + [bords(inverse), err(union(racine), 'Racine au lieu du carré', 'La borne est le nombre dont la racine carrée est le second membre : c\'est un carré.')],
                ['$\\sqrt{x}$ existe seulement si $x\\geqslant 0$.', f'La fonction racine carrée est croissante et $\\sqrt{{ {K2} }}={{{{k}}}}$. {lecture(s)}'],
                graphique('sqrt(x)', '-2 ; {{eval:k^2+5}}', '-1 ; {{eval:k+2}}', '{{k}}', vert, 'Courbe de la fonction racine carrée, droite y = k en pointillés, partie cherchée en vert.'), H18)


def rac_neg(s):
    juste, autre = (VIDE, '[0;+\\infty[') if s < 2 else ('[0;+\\infty[', VIDE)
    second = err('\\mathbb{R}', 'x ⩾ 0 oublié', 'Un nombre négatif n\'a pas de racine carrée.') if s > 1 else err(union([('[', '0', K2, crochets(s)[1])]), 'Signe du second membre oublié', 'Le second membre est négatif : regarde bien son signe.')
    return ineq(RX, s, '-{{k}}', [var('k', '1..9')], juste, [err(autre, 'Tous et aucun échangés', 'Une racine carrée n\'est jamais négative : teste l\'inéquation avec x = 4.'), second],
                ['Une racine carrée est toujours positive ou nulle, donc plus grande que $-{{k}}$.', 'Aucun nombre ne convient.' if s < 2 else 'Tous les nombres qui ont une racine carrée conviennent : ceux qui vérifient $x\\geqslant 0$.'], None, 'Une racine carrée peut-elle être négative ? Pour quels nombres existe-t-elle ?')


modele('O18a-racine-plus-petit', T + '1', 'k positif, signe < ou ⩽.', '2-469', [rac(0), rac(1)], [{'k': 3}] * 2, noeud=NR, delay=45, **R)
modele('O18b-racine-plus-grand', T + '2', 'k positif, signe > ou ⩾.', '2-469', [rac(2), rac(3)], [{'k': 3}] * 2, noeud=NR, delay=45, **R)
modele('O18c-racine-negatif', T + '3', 'k négatif.', '2-469', [rac_neg(s) for s in range(4)], [{'k': 3}] * 4, noeud=NR, delay=45, **R)

# --- Objectif 19 : x³ < k --------------------------------------------------------------------------------------------------
NC, T = CUBE + ' > x³ = k, x³ < k', 'Résoudre une inéquation x³ < k : cas '


def cub(s, neg):
    m, a3 = ('-' if neg else ''), '{{eval:a^3}}'
    b = m + '{{a}}'
    gauche = s < 2
    cote = avant if gauche else apres
    if neg:
        faux = err(VIDE if gauche else '\\mathbb{R}', 'Comme un carré', 'Contrairement au carré, le cube d\'un nombre négatif est négatif.')
    else:
        faux = err(union(entre('-{{a}}', '{{a}}', s) if gauche else hors('-{{a}}', '{{a}}', s)), 'Comme un carré', 'Contrairement au carré, le cube d\'un nombre négatif est négatif.')
    vert = [('[', '-100', b, crochets(s)[1])] if gauche else [(crochets(s)[0], b, '100', ']')]
    return ineq('x^3', s, m + a3, [var('a', '2..4')], cote(b, s), [faux, err(union((apres if gauche else avant)(b, s)), 'Mauvais côté', ECHANGE), bords(cote(b, inverser(s))), err(union(cote(('' if neg else '-') + '{{a}}', s)), 'Signe de la borne', 'Le cube d\'un nombre a le même signe que ce nombre.')],
                [f'La fonction cube est croissante sur $\\mathbb{{R}}$, et ${"(-{{a}})" if neg else "{{a}}"}^3={m}{a3}$. {lecture(s)}'],
                graphique('x^3', '{{eval:-a-2}} ; {{eval:a+2}}', '{{eval:-a^3-10}} ; {{eval:a^3+10}}', m + a3, vert, 'Courbe de la fonction cube, droite y = k en pointillés, partie cherchée en vert.'),
                'Quel nombre a pour cube le second membre ? La fonction cube est-elle croissante ?')


modele('O19a-cube-positif', T + '1', 'k positif.', '2-472', [cub(s, False) for s in range(4)], [{'a': 2}] * 4, noeud=NC, delay=45, **R)
modele('O19b-cube-negatif', T + '2', 'k négatif.', '2-472', [cub(s, True) for s in range(4)], [{'a': 2}] * 4, noeud=NC, delay=45, **R)
