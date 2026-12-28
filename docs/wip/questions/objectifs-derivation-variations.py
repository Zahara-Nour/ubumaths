"""Écrit les modèles neufs des objectifs « Variations » (19 à 23) de la dérivation, 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-derivation-progress.md.
- Objectif 19, signe constant : une phrase à choisir, pas un tableau à compléter. Un tableau vide à une seule case dirait déjà
  que le signe ne change pas.
- Objectif 21 : la dérivée n'est jamais donnée.

Usage : python3 docs/wip/questions/objectifs-derivation-variations.py scripts/questions/1spe-objectifs-derivation-variations
"""
import sys

from objectifs_derivation_commun import (DERIV, ETAT, V, X, case, choix, choix_blocs, courbe, dec, err, groupe, inter, reprendre, var)

VAR, PAR = DERIV + 'variations et extremums', 'Fonctions > Généralités sur les fonctions > parité'
modele = groupe(sys.argv[1], VAR)


def tableau(domaine, *lignes):
    return '\n'.join(['```variation', 'variable: x', 'domain: ' + domaine, ''] + list(lignes) + ['```'])


P, N = '{{if:%s>0|+|-}}', '{{if:%s>0|-|+}}'
HAUT, BAS = '{{if:%s>0|top|bottom}}', '{{if:%s>0|bottom|top}}'

# --- Objectif 19 ------------------------------------------------------------------------------
SIGNE = "Une fonction $f$ a pour dérivée $f'(x)=%s$%s.\n\n"
M_ORD = "Les valeurs de $x$ se rangent dans l'ordre croissant."
M_SR = "Attention au signe : cherche la valeur de $x$ qui annule."
DEUX = ("sign: f'(x)", '  -inf,{{r}}: %s' + P % 'a', '  {{r}}: %sz', '  {{r}},{{s}}: %s' + N % 'a', '  {{s}}: %sz', '  {{s}},+inf: %s' + P % 'a')


def deux(q):
    return tableau('-inf, %s{{r}}, %s{{s}}, +inf' % (q, q), *[l % q if '%s' in l else l for l in DEUX])


v = {'a': 2, 'r': -1, 's': 3}
modele('O19a-signe-derivee-deux-racines', "Étudier le signe d'une dérivée : cas 1", 'Second degré, deux racines entières.', '1SPE-283',
       [V(SIGNE % ('{{eval:a*x^2-a*(r+s)*x+a*r*s}}', '') + "Complète le tableau de signes de $f'(x)$.\n\n" + deux('?'),
          [X, var('a', '1..3;±'), var('r', '-6..5'), var('s', '-5..6')],
          [dec(case('', [err('{{s}}', 'Ordre', M_ORD), err('{{eval:-s}}', 'Signes', M_SR)])),
           dec(case('', [err('{{r}}', 'Ordre', M_ORD), err('{{eval:-r}}', 'Signes', M_SR)]))] + [case('')] * 5,
          ["$f'(x)$ est un trinôme : ses racines sont ${{r}}$ et ${{s}}$.",
           "Il est du signe de ${{a}}$ à l'extérieur des racines, du signe contraire entre elles.", deux('')],
          'Cherche les racines, puis regarde le signe du coefficient de $x^2$.', v, ['-1', '3', '+', 'z', '-', 'z', '+'],
          {0: ['3', '-3'], 1: ['-1', '1']}, ['r < s', 'r != 0', 's != 0', 'r != -s'],
          [('signes inversés', ['-1', '3', '-', 'z', '+', 'z', '-'], 'incorrect')])], level=2, delay=150)



def signes_a_choisir(h):
    """Des phrases, pas des tableaux : sur un téléphone, un tableau dans une proposition est coupé à droite."""
    pos, neg = '{{if:a>0|positif|négatif}}', '{{if:a>0|négatif|positif}}'
    return "$f'(x)$ est :\n\n" + choix('strictement %s pour tout réel $x$' % pos, 'strictement %s pour tout réel $x$' % neg,
                                       '%s avant $%s$, %s après $%s$' % (neg, h, pos, h), '%s partout, et nul seulement en $%s$' % (pos, h))


M_COEF = "Sans racine, le trinôme garde le signe du coefficient de $x^2$."
M_RAC = "Calcule le discriminant : ce trinôme ne s'annule pas."
ERR19 = [err('1', 'Signe contraire', M_COEF), err('2', 'Change de signe', M_RAC), err('3', "S'annule", M_RAC)]
modele('O19b-signe-derivee-constant', "Étudier le signe d'une dérivée : cas 2", 'Second degré sans racine : quatre réponses proposées.', '1SPE-283',
       [V(SIGNE % ('{{eval:a*x^2-2*a*h*x+a*h^2+m}}', '') + signes_a_choisir('{{h}}'),
          [X, var('a', '1..3;±'), var('h', '1..4;±'), var('j', '1..5'), var('m', 'eval:a*j')], [case('0', ERR19)],
          ["$\\Delta={{eval:-2*a*h;()}}^2-4\\times{{a;()}}\\times{{eval:a*h^2+m;()}}={{eval:-4*a*m}}$ : il est strictement négatif, $f'(x)$ ne s'annule pas.",
           "$f'(x)$ garde le signe de ${{a}}$ : $f'(x)$ est strictement {{if:a>0|positif|négatif}} pour tout réel $x$."],
          "Ce trinôme a-t-il des racines ?", {'a': 2, 'h': 1, 'j': 1, 'm': 2}, ['0'], {0: ['1', '2', '3']}),
        V(SIGNE % ('{{eval:a*x^2+m}}', '') + signes_a_choisir('0'),
          [X, var('a', '1..5;±'), var('j', '1..4'), var('m', 'eval:a*j')], [case('0', ERR19)],
          ["$x^2\\geqslant0$ : ${{eval:a*x^2}}$ et ${{m}}$ ont le même signe, $f'(x)$ ne s'annule pas.",
           "$f'(x)$ est strictement {{if:a>0|positif|négatif}} pour tout réel $x$."],
          "Quel est le signe de $x^2$ ?", {'a': -2, 'j': 3, 'm': -6}, ['0'], {0: ['1', '2', '3']})], level=2, delay=75)

M_CARRE = "Le dénominateur est un carré : il ne fait pas changer le signe."


def quotient(q, avant):
    """avant : le zéro r est avant la valeur interdite u."""
    if avant:
        return tableau('-inf, %s{{r}}, %s{{u}}, +inf' % (q, q), "sign: f'(x)", '  -inf,{{r}}: ' + q + N % 'a', '  {{r}}: %sz' % q,
                       '  {{r}},{{u}}: ' + q + P % 'a', '  {{u}}: %s||' % q, '  {{u}},+inf: ' + q + P % 'a')
    return tableau('-inf, %s{{u}}, %s{{r}}, +inf' % (q, q), "sign: f'(x)", '  -inf,{{u}}: ' + q + N % 'a', '  {{u}}: %s||' % q,
                   '  {{u}},{{r}}: ' + q + N % 'a', '  {{r}}: %sz' % q, '  {{r}},+inf: ' + q + P % 'a')


def derivee_quotient(avant, vals, juste, faux):
    un, deux_ = ('r', 'u') if avant else ('u', 'r')
    return V(SIGNE % ('\\dfrac{ {{eval:a*x-a*r}} }{({{eval:x-u}})^2}', ' pour $x\\neq{{u}}$') + "Complète le tableau de signes de $f'(x)$.\n\n" + quotient('?', avant),
             [X, var('a', '1..4;±'), var('r', '-5..5'), var('u', '-5..5')],
             [dec(case('', [err('{{%s}}' % deux_, 'Ordre', M_ORD), err('{{eval:-%s}}' % un, 'Signe', M_SR)])),
              dec(case('', [err('{{%s}}' % un, 'Ordre', M_ORD), err('{{eval:-%s}}' % deux_, 'Signe', M_SR)]))] + [case('')] * 5,
             ["$({{eval:x-u}})^2>0$ pour $x\\neq{{u}}$ : $f'(x)$ a le signe de ${{eval:a*x-a*r}}$, qui s'annule en ${{r}}$.",
              "Le signe ne change qu'en ${{r}}$, pas en ${{u}}$.", quotient('', avant)],
             "Quel est le signe d'un carré ?", vals, juste, {0: [juste[1], str(-int(juste[0]))], 1: [juste[0], str(-int(juste[1]))]},
             ['r < u' if avant else 'u < r', 'r != 0', 'u != 0', 'r != -u'], [('changement de signe à la valeur interdite', faux, 'incorrect')])


modele('O19c-signe-derivee-quotient', "Étudier le signe d'une dérivée : cas 3", 'Quotient dont le dénominateur est un carré.', '1SPE-283',
       [derivee_quotient(True, {'a': 2, 'r': 1, 'u': 3}, ['1', '3', '-', 'z', '+', '||', '+'], ['1', '3', '-', 'z', '+', '||', '-']),
        derivee_quotient(False, {'a': 2, 'r': 4, 'u': -1}, ['-1', '4', '-', '||', '-', 'z', '+'], ['-1', '4', '+', '||', '-', 'z', '+'])],
       level=2, delay=150)

# --- Objectif 20 ------------------------------------------------------------------------------
M_NUL = "En l'un des deux zéros, $f'(x)$ ne change pas de signe : le sens de variation n'y change pas."
M_INV20 = "Regarde le signe de $f'(x)$ : positif, $f$ est croissante ; négatif, $f$ est décroissante."
M_ZERO = "Compare le signe de $f'(x)$ avant et après chacun des deux zéros."


MONTE, DESCEND = '{{if:w>0|croissante|décroissante}}', '{{if:w>0|décroissante|croissante}}'
AV_P, PQ, AP_Q, AV_Q, AP_P = ('$]-\\infty\\,;{{p}}]$', '$[{{p}}\\,;{{q}}]$', '$[{{q}}\\,;+\\infty[$', '$]-\\infty\\,;{{q}}]$', '$[{{p}}\\,;+\\infty[$')


def sens(*morceaux):
    return ', '.join('%s sur %s' % m for m in morceaux[:-1]) + ' et %s sur %s' % morceaux[-1]


# Les quatre mêmes propositions partout : change en p et en q, l'inverse, change en q seulement, en p seulement.
PROPOSITIONS = [sens((MONTE, AV_P), (DESCEND, PQ), (MONTE, AP_Q)), sens((DESCEND, AV_P), (MONTE, PQ), (DESCEND, AP_Q)),
                sens((MONTE, AV_Q), (DESCEND, AP_Q)), sens((MONTE, AV_P), (DESCEND, AP_P))]


def f20(signes, bonne, etape):
    s = [(P if c == 'P' else N) % 'w' for c in signes]
    signe = tableau('-inf, {{p}}, {{q}}, +inf', "sign: f'(x)", '  -inf,{{p}}: ' + s[0], '  {{p}}: z', '  {{p}},{{q}}: ' + s[1], '  {{q}}: z',
                    '  {{q}},+inf: ' + s[2])
    messages = [M_NUL, M_INV20, M_ZERO, M_ZERO]
    faux = [i for i in range(4) if i != bonne]
    noms = ['Change à chaque zéro', 'Sens inversé', 'Change au second zéro', 'Change au premier zéro']
    return V("Voici le signe de la dérivée d'une fonction $f$.\n\n" + signe + '\n\nLa fonction $f$ est :\n\n' + choix(*PROPOSITIONS),
             [var('p', '-5..0'), var('d', '1..5'), var('q', 'eval:p+d'), var('w', '1|-1')],
             [case(str(bonne), [err(str(i), noms[i], messages[i]) for i in faux])],
             ["Sur chaque intervalle, $f$ est croissante si $f'(x)$ est positif, décroissante si $f'(x)$ est négatif.", etape],
             "$f$ est croissante là où sa dérivée est positive.", {'p': -1, 'd': 3, 'q': 2, 'w': 1}, [str(bonne)], {0: [str(i) for i in faux]})


SANS = "En ${{%s}}$, $f'(x)$ s'annule sans changer de signe : $f$ ne change de sens de variation qu'en ${{%s}}$."
modele('O20a-variations-avec-le-signe', 'Trouver les variations avec le signe de la dérivée', 'Quatre réponses proposées, dont un zéro sans changement de signe.', '1SPE-281',
       [f20('PPN', 2, SANS % ('p', 'q')), f20('PNN', 3, SANS % ('q', 'p')),
        f20('PNP', 0, "$f'(x)$ change de signe en ${{p}}$ et en ${{q}}$ : $f$ change de sens de variation en ces deux nombres.")], level=1, delay=60)
M_FP = "C'est la courbe de $f'$ : regarde où elle est au-dessus ou au-dessous de l'axe des abscisses, pas où elle monte."
M_INV = "Regarde le signe de $f'(x)$ : positif, $f$ est croissante ; négatif, $f$ est décroissante."
SUR = "Voici la courbe de la **dérivée** $f'$ d'une fonction $f$ définie sur $[-5\\,;5]$.\n\n%s\n\n"
modele('O20b-intervalle-lu-sur-la-derivee', 'Trouver où f est croissante sur la courbe de f′', "Attention : c'est la courbe de la dérivée.", '1SPE-281',
       [V(SUR % courbe(["f(x) = ({{w}})*({{r}}-x)*(x-({{s}}))/2 sur [-5 ; 5]   bleu"], "Parabole qui coupe l'axe des abscisses en deux points.", xy=(6, 6))
          + '$f$ est {{if:w>0|croissante|décroissante}} sur l\'intervalle $?$.',
          [var('w', '1|-1'), var('r', '-4..0'), var('d', '2|4'), var('s', 'eval:r+d')],
          [inter(case('[{{r}};{{s}}]', [err('[-5;{{eval:(r+s)/2}}]', "Variations de f′", M_FP), err('[-5;{{r}}]', 'Signe contraire', M_INV)]), True)],
          ["$f$ est {{if:w>0|croissante|décroissante}} là où $f'(x)$ est {{if:w>0|positif|négatif}}, donc là où la courbe de $f'$ est {{if:w>0|au-dessus|au-dessous}} "
           "de l'axe des abscisses.", "C'est l'intervalle $[{{r}}\\,;{{s}}]$."], "Le sens de variation de $f$ dépend du signe de $f'(x)$.",
          {'w': 1, 'r': -2, 'd': 4, 's': 2}, ['[-2;2]'], {0: ['[-5;0]', '[-5;-2]']}),
        V(SUR % courbe(['f(x) = ({{w}})*(x-({{r}}))/2 sur [-5 ; 5]   bleu'], "Segment de droite qui coupe l'axe des abscisses en un point.", xy=(6, 6))
          + '$f$ est {{if:o>0|croissante|décroissante}} sur l\'intervalle $?$.',
          [var('w', '1|-1'), var('o', '1|-1'), var('r', '1..4;±')],
          [inter(case('{{if:o*w>0|[{{r}};5]|[-5;{{r}}]}}', [err('{{if:o*w>0|[-5;{{r}}]|[{{r}};5]}}', 'Signe contraire', M_INV), err('[-5;5]', "Variations de f′", M_FP)]), True)],
          ["$f$ est {{if:o>0|croissante|décroissante}} là où $f'(x)$ est {{if:o>0|positif|négatif}}, donc là où la courbe de $f'$ est {{if:o>0|au-dessus|au-dessous}} "
           "de l'axe des abscisses.", "C'est l'intervalle ${{if:o*w>0|[{{r}}\\,;5]|[-5\\,;{{r}}]}}$."], "Le sens de variation de $f$ dépend du signe de $f'(x)$.",
          {'w': 1, 'o': 1, 'r': 2}, ['[2;5]'], {0: ['[-5;2]', '[-5;5]']})], level=2, delay=60)

# --- Objectif 21 ------------------------------------------------------------------------------
DRESSE = 'Soit $f$ la fonction définie sur $%s$ par $f(x)=%s$.\n\nComplète son tableau de variations.\n\n%s'
M_F0 = "C'est l'image de $0$ : on demande celle de la valeur qui annule la dérivée."
M_ANN = "Cherche la valeur de $x$ qui annule $f'(x)$, avec son signe."
H21 = "Dérive $f$, puis étudie le signe de $f'(x)$."


def second(q):
    lignes = ["sign: f'(x)", '  {{m}},{{h}}: ' + q + N % 'a', '  {{h}}: z', '  {{h}},{{n}}: ' + q + P % 'a', '', 'variation: f(x)',
              '  {{m}}: %s{{ym}}, ' % q + HAUT % 'a', '  {{h}}: %s{{k}}, ' % q + BAS % 'a', '  {{n}}: %s{{yn}}, ' % q + HAUT % 'a']
    if q:
        lignes += ['  {{m}},{{h}}: ?flèche', '  {{h}},{{n}}: ?flèche']
    return tableau('{{m}}, %s{{h}}, {{n}}' % q, *lignes)


modele('O21a-tableau-second-degre', "Dresser un tableau de variations : cas 1", 'Second degré sur un intervalle.', '1SPE-283',
       [V(DRESSE % ('[{{m}}\\,;{{n}}]', '{{eval:a*x^2-2*a*h*x+c}}', second('?')),
          [X, var('a', '1..3;±'), var('h', '1..4;±'), var('c', '1..6;±'), var('k', 'eval:c-a*h^2'), var('l', '1..3'), var('o', '1..3'), var('m', 'eval:h-l'),
           var('n', 'eval:h+o'), var('ym', 'eval:k+a*l^2'), var('yn', 'eval:k+a*o^2')],
          [dec(case('', [err('{{eval:-h}}', 'Signe', M_ANN), err('{{eval:2*h}}', '2 oublié', 'La dérivée de $x^2$ est $2x$ : il manque le $2$.')])), case(''), case(''),
           dec(case('')), case(''), dec(case('', [err('{{c}}', 'Image de 0', M_F0)])), case(''), dec(case(''))],
          ["$f'(x)={{eval:2*a*x-2*a*h}}$ s'annule en ${{h}}$ ; $f'(x)$ est {{if:a>0|négatif puis positif|positif puis négatif}}.",
           '$f({{m}})={{ym}}$, $f({{h}})={{k}}$ et $f({{n}})={{yn}}$.', second('')], H21,
          {'a': 1, 'h': 2, 'c': 3, 'k': -1, 'l': 1, 'o': 3, 'm': 1, 'n': 5, 'ym': 0, 'yn': 8}, ['2', '-', '+', '0', '↘', '-1', '↗', '8'],
          {0: ['-2', '4'], 5: ['3']}, ['l != o', 'k != 0'], [('flèches inversées', ['2', '-', '+', '0', '↗', '-1', '↘', '8'], 'incorrect')])],
       level=2, delay=180)


def trois(q):
    lignes = ["sign: f'(x)", '  {{m}},{{p}}: ' + q + P % 'w', '  {{p}}: z', '  {{p}},{{q}}: ' + q + N % 'w', '  {{q}}: z', '  {{q}},{{n}}: ' + q + P % 'w', '',
              'variation: f(x)', '  {{m}}: {{ym}}, ' + BAS % 'w', '  {{p}}: %s{{yp}}, ' % q + HAUT % 'w', '  {{q}}: %s{{yq}}, ' % q + BAS % 'w', '  {{n}}: {{yn}}, ' + HAUT % 'w']
    if q:
        lignes += ['  {{m}},{{p}}: ?flèche', '  {{p}},{{q}}: ?flèche', '  {{q}},{{n}}: ?flèche']
    return tableau('{{m}}, %s{{p}}, %s{{q}}, {{n}}' % (q, q), *lignes)


def image(t):
    return 'eval:w*(2*{0}^3-3*(p+q)*{0}^2+6*p*q*{0})+k'.format(t)


modele('O21b-tableau-degre-trois', "Dresser un tableau de variations : cas 2", 'Degré 3 sur un intervalle.', '1SPE-283',
       [V(DRESSE % ('[{{m}}\\,;{{n}}]', '{{eval:2*w*x^3-3*w*(p+q)*x^2+6*w*p*q*x+k}}', trois('?')),
          [X, var('w', '1|-1'), var('p', '-3..2'), var('d', '1..3'), var('q', 'eval:p+d'), var('k', '1..5;±'), var('l', '1..2'), var('o', '1..2'), var('m', 'eval:p-l'),
           var('n', 'eval:q+o'), var('ym', image('m')), var('yp', image('p')), var('yq', image('q')), var('yn', image('n'))],
          [dec(case('', [err('{{q}}', 'Ordre', M_ORD), err('{{eval:-q}}', 'Signes', M_ANN)])), dec(case('', [err('{{p}}', 'Ordre', M_ORD), err('{{eval:-p}}', 'Signes', M_ANN)])),
           case(''), case(''), case(''), case(''), dec(case('', [err('{{yq}}', 'Images échangées', "C'est l'image de l'autre valeur.")])), case(''),
           dec(case('', [err('{{yp}}', 'Images échangées', "C'est l'image de l'autre valeur.")])), case('')],
          ["$f'(x)={{eval:6*w*x^2-6*w*(p+q)*x+6*w*p*q}}$ : ce trinôme a pour racines ${{p}}$ et ${{q}}$, et le signe de ${{eval:6*w}}$ à l'extérieur des racines.",
           '$f({{p}})={{yp}}$ et $f({{q}})={{yq}}$.', trois('')], H21,
          {'w': 1, 'p': 1, 'd': 1, 'q': 2, 'k': 2, 'l': 1, 'o': 1, 'm': 0, 'n': 3, 'ym': 2, 'yp': 7, 'yq': 6, 'yn': 11},
          ['1', '2', '+', '-', '+', '↗', '7', '↘', '6', '↗'], {0: ['2', '-2'], 1: ['1', '-1'], 6: ['6'], 8: ['7']},
          ['p != 0', 'q != 0', 'p + q != 0', 'q <= 3'], [('signes inversés', ['1', '2', '-', '+', '-', '↘', '7', '↗', '6', '↘'], 'incorrect')])],
       level=3, delay=300)


def hyperbole(q):
    lignes = ["sign: f'(x)", '  0,{{r}}: ' + q + N % 'a', '  {{r}}: z', '  {{r}},+inf: ' + q + P % 'a', '', 'variation: f(x)', '  0: , ' + HAUT % 'a',
              '  {{r}}: %s{{y}}, ' % q + BAS % 'a', '  +inf: , ' + HAUT % 'a']
    if q:
        lignes += ['  0,{{r}}: ?flèche', '  {{r}},+inf: ?flèche']
    return tableau(']0, [%s{{r}}, [+inf[' % q, *lignes)


modele('O21c-tableau-ax-plus-b-sur-x', "Dresser un tableau de variations : cas 3", 'ax + b/x sur ]0 ; +∞[.', '1SPE-283',
       [V(DRESSE % (']0\\,;+\\infty[', '{{a}}x{{if:a>0|+|-}}\\dfrac{ {{eval:abs(a)*r^2}} }{x}', hyperbole('?')),
          [X, var('a', '2..4;±'), var('r', '2..5'), var('y', 'eval:2*a*r')],
          [dec(case('', [err('{{eval:r^2}}', 'Racine oubliée', "Tu as trouvé $x^2$ : il reste à trouver $x$."), err('{{eval:abs(a)*r^2}}', 'Numérateur', M_ANN)])), case(''), case(''), case(''),
           dec(case('', [err('{{eval:a*r}}', 'Un terme oublié', "L'image a deux termes : ajoute-les.")])), case('')],
          ["$f'(x)={{a}}{{if:a>0|-|+}}\\dfrac{ {{eval:abs(a)*r^2}} }{x^2}=\\dfrac{ {{eval:a*x^2-a*r^2}} }{x^2}$, du signe de ${{eval:a*x^2-a*r^2}}$.",
           "Sur $]0\\,;+\\infty[$, $f'(x)$ s'annule en ${{r}}$, et $f({{r}})={{y}}$.", hyperbole('')], H21,
          {'a': 2, 'r': 3, 'y': 12}, ['3', '-', '+', '↘', '12', '↗'], {0: ['9', '18'], 4: ['6']}, None,
          [('variations inversées', ['3', '+', '-', '↗', '12', '↘'], 'incorrect')])], level=3, delay=240)

# --- Objectif 22 ------------------------------------------------------------------------------
CUB, DCUB = '({{s}})*((x-(%s))^3/6-2*(x-(%s)))', '({{s}})*((x-(%s))^2/2-2)'
PARA, DPARA = '({{s}})*((x-(%s))^2/2-2)', '({{s}})*(x-(%s))'
M_SG = "Où $f$ est croissante, $f'(x)$ est positif : compare le sens de variation et le signe."
M_ZE = "Où $f$ a un maximum ou un minimum, $f'(x)$ est nul : compare les abscisses."
M_LES = "Ni le signe ni les zéros de $f'(x)$ ne conviennent."
H22 = "Repère où la tangente à la courbe de $f$ est horizontale."


def petite(f, description):
    return courbe(['f(x) = ' + f + '   bleu'], description, xy=(6, 6), taille='petite')


def associe(phrase, donnee, reponse, dd, dr, etape, hint):
    f = lambda t, h, moins: ('-1*' if moins else '') + (t.replace('%s', h))
    return V(phrase[0] + '\n\n' + courbe(['f(x) = ' + f(donnee, '{{h}}', False) + '   bleu'], dd, xy=(6, 6)) + '\n\n' + phrase[1] + '\n\n'
             + choix_blocs(petite(f(reponse, '{{h}}', False), dr % '{{h}}'), petite(f(reponse, '{{h}}', True), dr % '{{h}}'),
                           petite(f(reponse, '{{eval:-h}}', False), dr % '{{eval:-h}}'), petite(f(reponse, '{{eval:-h}}', True), dr % '{{eval:-h}}')),
             [var('s', '1|-1'), var('h', '1..2;±')], [case('0', [err('1', 'Signe', M_SG), err('2', 'Zéros', M_ZE), err('3', 'Signe et zéros', M_LES)])],
             [etape], hint, {'s': 1, 'h': 1}, ['0'], {0: ['1', '2', '3']})


VERS = ["Voici la courbe d'une fonction $f$.", "La courbe de sa dérivée $f'$ est :"]
RETOUR = ["Voici la courbe de la **dérivée** $f'$ d'une fonction $f$.", 'La courbe de $f$ peut être :']
E_CUB = "$f$ {{if:s>0|croît, décroît puis croît|décroît, croît puis décroît}} : $f'(x)$ s'annule en ${{eval:h-2}}$ et en ${{eval:h+2}}$, et il est {{if:s>0|positif, négatif puis positif|négatif, positif puis négatif}}."
E_PAR = "$f$ {{if:s>0|décroît puis croît|croît puis décroît}} : $f'(x)$ s'annule en ${{h}}$, et il est {{if:s>0|négatif puis positif|positif puis négatif}}."
DC, DP, DA = 'Courbe avec un maximum local et un minimum local, centrée en x = %s.', 'Parabole dont le sommet a pour abscisse %s.', "Droite qui coupe l'axe des abscisses en %s."
modele('O22a-associer-courbe-de-f-a-celle-de-f-prime', "Associer une courbe à celle de la dérivée : de f à f′", 'Quatre courbes proposées.', '1SPE-281',
       [associe(VERS, CUB, DCUB, DC % '{{h}}', DP, E_CUB, H22), associe(VERS, PARA, DPARA, DP % '{{h}}', DA, E_PAR, H22)], level=2, delay=75)
H22B = "Où la courbe de $f'$ coupe l'axe des abscisses, que fait la courbe de $f$ ?"
modele('O22b-associer-courbe-de-f-prime-a-celle-de-f', "Associer une courbe à celle de la dérivée : de f′ à f", 'Quatre courbes proposées.', '1SPE-281',
       [associe(RETOUR, DCUB, CUB, DP % '{{h}}', DC, E_CUB, H22B), associe(RETOUR, DPARA, PARA, DA % '{{h}}', DP, E_PAR, H22B)], level=2, delay=75)

# --- Objectif 23 ------------------------------------------------------------------------------
PARITE = choix('paire', 'impaire', 'ni paire ni impaire', melanger=False)
CALCUL = 'Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)=%s$.\n\nSous forme réduite, $f(-x)=?$.\n\nLa fonction $f$ est :\n\n' + PARITE
M_PAIR = "Compare $f(-x)$ à $f(x)$, puis à $-f(x)$."
M_P2 = 'Une puissance paire de $-x$ est égale à la même puissance de $x$.'
M_P3 = 'Une puissance impaire de $-x$ est opposée à la même puissance de $x$.'
NOMS = ['Paire', 'Impaire', 'Ni paire ni impaire']


def parite(bonne, f, moins, erreurs, variables, vals, justes, fausses, etape):
    return V(CALCUL % ('{{eval:%s}}' % f), [X] + variables,
             [case('{{eval:%s}}' % moins, erreurs), case(str(bonne), [err(str(i), NOMS[i], M_PAIR) for i in range(3) if i != bonne])],
             ['$f(-x)={{eval:%s}}$.' % moins, etape], 'Remplace $x$ par $-x$ : que deviennent les puissances ?', vals, justes + [str(bonne)],
             {0: fausses, 1: [str(i) for i in range(3) if i != bonne]})


modele('O23a-parite-par-le-calcul', "Trouver la parité d'une fonction par le calcul", 'f(−x) sous forme réduite, puis la conclusion.', '1SPE-280',
       [parite(0, 'a*x^4+k*x^2+c', 'a*x^4+k*x^2+c', [err('{{eval:-a*x^4-k*x^2+c}}', 'Signes', M_P2), err('{{eval:a*x^4-k*x^2+c}}', 'Un signe', M_P2)],
               [var('a', '1..3;±'), var('k', '1..5;±'), var('c', '1..5;±')], {'a': 1, 'k': -3, 'c': 2}, ['x^4-3x^2+2'], ['-x^4+3x^2+2', 'x^4+3x^2+2'],
               'Pour tout réel $x$, $f(-x)=f(x)$ : $f$ est paire.'),
        parite(1, 'a*x^3+k*x', '-a*x^3-k*x', [err('{{eval:a*x^3+k*x}}', 'Signes', M_P3), err('{{eval:a*x^3-k*x}}', 'Un signe', M_P3)],
               [var('a', '1..3;±'), var('k', '1..5;±')], {'a': 1, 'k': -2}, ['-x^3+2x'], ['x^3-2x', 'x^3+2x'],
               'Pour tout réel $x$, $f(-x)=-f(x)$ : $f$ est impaire.'),
        parite(2, 'a*x^2+k*x+c', 'a*x^2-k*x+c', [err('{{eval:a*x^2+k*x+c}}', 'Signe du terme en x', M_P3), err('{{eval:-a*x^2-k*x+c}}', 'Signe du carré', M_P2)],
               [var('a', '1..3;±'), var('k', '1..5;±'), var('c', '1..5;±')], {'a': 1, 'k': 3, 'c': 2}, ['x^2-3x+2'], ['x^2+3x+2', '-x^2-3x+2'],
               "$f(-x)$ n'est égal ni à $f(x)$ ni à $-f(x)$ : $f$ n'est ni paire ni impaire."),
        parite(2, 'a*x^3+k*x^2', '-a*x^3+k*x^2', [err('{{eval:a*x^3+k*x^2}}', 'Signe du cube', M_P3), err('{{eval:-a*x^3-k*x^2}}', 'Signe du carré', M_P2)],
               [var('a', '1..3;±'), var('k', '1..5;±')], {'a': 1, 'k': 2}, ['-x^3+2x^2'], ['x^3+2x^2', '-x^3-2x^2'],
               "$f(-x)$ n'est égal ni à $f(x)$ ni à $-f(x)$ : $f$ n'est ni paire ni impaire.")], noeud=PAR, level=2, delay=75)
M_SYM = ["Une fonction paire a une courbe symétrique par rapport à l'axe des ordonnées.", "Une fonction impaire a une courbe symétrique par rapport à l'origine du repère.",
         "Regarde l'axe des ordonnées, puis l'origine du repère : la courbe a une symétrie."]


def lue(i, bonne):
    return reprendre(ETAT + '707aa89d.json', i, indice="Cherche une symétrie par rapport à l'axe des ordonnées ou à l'origine.",
                     erreurs={0: [err(str(j), NOMS[j], M_SYM[j]) for j in range(3) if j != bonne]})


modele('O23b-parite-sur-une-courbe', "Trouver la parité d'une fonction sur sa courbe", 'Symétries de la courbe.', '1SPE-399',
       [lue(0, 0), lue(1, 1), lue(2, 2), lue(3, 2)], noeud=PAR, level=1, delay=45)
