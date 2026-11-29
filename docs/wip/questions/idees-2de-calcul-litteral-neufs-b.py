"""Écrit les modèles neufs N5 à N8 du chantier idees-2de-calcul-litteral dans
scripts/questions/idees-2de-calcul-litteral-neufs/ (n1 à n4 : `-neufs-a.py`, autre session).

Phase 0 validée par David le 2026-11-29 (« je te suis », journal docs/archive/wip/idees-2de-calcul-litteral/idees-2de-calcul-litteral-progress.md
§ Décisions de David) : N5 rangé SANS point ; N6 2-279 ; N7 2-280 ; N8 2-279.

Ni theme, ni domain, ni subdomain, ni id : create-questions --publier écrit l'id.

Règles suivies (couvrir-un-niveau.md § 5) : trois erreurs prévues par case d'écriture ordinaire (de
vraies erreurs d'élèves) avec message, chacune avec sa spec `incorrect` qui nomme son message ; un
coup de pouce par variation, jamais la réponse ; pas de Oui / Non au hasard ; consigne qui dit ce
qu'elle refuse ; réglages posés dès la création.

Choix d'écriture :
- Lettre x = 'x|x' (comme 834c734f), jamais de variable `e` ni `i`.
- N5 : case choix `plusieurs: oui`, choix mélangés ; une case choix n'a pas d'erreurs prévues.
- N6 : deux cases (choix de l'étape, `melanger: non`, puis S = { … } en `answerKind: 'intervalles'`).
  L'erreur (`e`) est tirée : elle fixe l'étape fausse (= réponse du choix, e = rang de l'étape − 1) et
  toutes les lignes suivantes, écrites à partir de la ligne fausse.
- N7 : case S en `answerKind: 'intervalles'`, signe de a − c tiré (le sens change ou non).
- Les specs sont calculées en Python à partir des mêmes formules que le modèle.

Écarts à la fiche (dits dans le rapport) :
- N6 v1 : l'erreur « distribution oubliée » est propre à v2 ; v1 a quatre erreurs tirées (signe gardé en
  changeant de membre, a + c au lieu de a − c, division par le mauvais nombre, signe perdu à la
  division), v2 quatre aussi (distribution oubliée, signe gardé, somme au lieu de différence, division
  par le mauvais nombre). Les cinq étapes de v1 finissent par la ligne S = { … }.
- N7 : les trois erreurs prévues (sens, borne, signe de la borne) remplacent « intervalle de g au-dessus »
  (même réponse que le sens non changé quand on divise par un nombre positif, déjà couvert par « sens »).
- N8 v3 : on demande la longueur (le 3e demande l'aire d'un rectangle dans bf8a9d2d).

Usage : python3 docs/wip/questions/idees-2de-calcul-litteral-neufs-b.py scripts/questions/idees-2de-calcul-litteral-neufs
"""
import json
import os
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
X = {'name': 'x', 'expression': 'x|x'}


# =============================================================================================
# Outils
# =============================================================================================

def spec(desc, vi, variables_, status, answers, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def modele(title, description, level, delay, variations, specs, grades=None):
    return {'title': title, 'description': description, 'grades': grades or ['2'], 'level': level,
            'delay': delay, 'status': 'draft', 'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, **reglages):
    c = {'expectedAnswer': attendue, **reglages}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def pick(nom, textes):
    """{{if:nom==0|t0|{{if:nom==1|t1|t2}}}} : un texte par valeur 0, 1, 2…"""
    if len(textes) == 1:
        return textes[0]
    return '{{if:' + nom + '==' + str(0) + '|' + textes[0] + '|' + pick_suite(nom, textes[1:], 1) + '}}'


def pick_suite(nom, textes, i):
    if len(textes) == 1:
        return textes[0]
    return '{{if:' + nom + '==' + str(i) + '|' + textes[0] + '|' + pick_suite(nom, textes[1:], i + 1) + '}}'


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


def fr(q):
    """Fraction → LaTeX (entier si possible)."""
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    signe = '-' if q < 0 else ''
    return signe + '\\frac{' + str(abs(q.numerator)) + '}{' + str(q.denominator) + '}'


def ens(q):
    return '\\{ ' + fr(q) + ' \\}'


# =============================================================================================
# N5 — sans point : ces nombres sont-ils solutions ? Case choix « coche les solutions ».
# =============================================================================================

N5_CONSIGNE = ('Coche **tous** les nombres qui sont solutions. Pour chacun, remplace $x$ par le '
               'nombre dans les **deux** membres, puis compare.')

N5_V0 = variation(
    'On considère l\'équation ${{eval:(a)*x^2+(b)*x+(c)}}={{eval:(d)*x+(k)}}$.\n\n'
    'Parmi les nombres suivants, lesquels sont solutions de cette équation ? ' + N5_CONSIGNE +
    '\n\n```choix\nplusieurs: oui\n- $x={{r1}}$\n- $x={{r2}}$\n- $x={{w1}}$\n- $x={{w2}}$\n```',
    [X, var('r1', '1..4;±'), var('r2', '-4..4'), var('a', '1..3'), var('d', '1..5;±'),
     var('k', '1..9;±'), var('b', 'eval:-(a)*((r1)+(r2))+(d)'),
     var('c', 'eval:(a)*(r1)*(r2)+(k)'), var('w1', 'eval:-(r1)'), var('w2', '-5..5')],
    [case('0;1')],
    [
        '**Principe.** Un nombre est solution si, en remplaçant $x$ par ce nombre, les deux membres '
        'de l\'équation sont **égaux**. On teste chaque nombre dans le membre de gauche **et** dans '
        'celui de droite.',
        '$x={{r1}}$ : à gauche, ${{eval:(a)*(r1)^2+(b)*(r1)+(c)}}$ ; à droite, '
        '${{eval:(d)*(r1)+(k)}}$. Les deux membres sont égaux : **solution**.',
        '$x={{r2}}$ : à gauche, ${{eval:(a)*(r2)^2+(b)*(r2)+(c)}}$ ; à droite, '
        '${{eval:(d)*(r2)+(k)}}$. Les deux membres sont égaux : **solution**.',
        '$x={{w1}}$ : à gauche, ${{eval:(a)*(w1)^2+(b)*(w1)+(c)}}$ ; à droite, '
        '${{eval:(d)*(w1)+(k)}}$. Les deux membres sont différents : **pas une solution**.',
        '$x={{w2}}$ : à gauche, ${{eval:(a)*(w2)^2+(b)*(w2)+(c)}}$ ; à droite, '
        '${{eval:(d)*(w2)+(k)}}$. Les deux membres sont différents : **pas une solution**.',
        'Les solutions parmi ces nombres sont $' + couleur('{{r1}}') + '$ et $' + couleur('{{r2}}') + '$.',
    ],
    'Pour un nombre donné, calcule le membre de gauche, puis celui de droite, en remplaçant $x$ '
    'partout. Attention au carré d\'un nombre négatif : $(-3)^2 = 9$.',
    ['r2!=r1', 'w1!=r2', 'w2!=r1', 'w2!=r2', 'w2!=w1'],
)

N5_V1 = variation(
    'On considère l\'inéquation ${{eval:(a)*x^2+(b)*x+(c)}}<{{d}}$.\n\n'
    'Parmi les nombres suivants, lesquels sont solutions de cette inéquation ? ' + N5_CONSIGNE +
    ' Rappel : l\'inégalité est **stricte**.\n\n'
    '```choix\nplusieurs: oui\n- $x={{n0}}$\n- $x={{n1}}$\n- $x={{n2}}$\n- $x={{n3}}$\n```',
    [X, var('a', '1..3'), var('d', '-5..5'), var('g', '3..6'), var('r1', '-4..1'),
     var('r2', 'eval:(r1)+(g)'), var('u', '1..{{eval:g-1}}'), var('w', '1..{{eval:g-1}}'),
     var('s', '0..1'), var('t', '0..1'),
     var('n0', 'eval:(r1)+(u)'), var('n1', 'eval:(r1)+(s)*(g)'), var('n2', 'eval:(r1)-1'),
     var('n3', 'eval:(1-(t))*((r1)+(w))+(t)*((r2)+1)'),
     var('b', 'eval:-(a)*((r1)+(r2))'), var('c', 'eval:(a)*(r1)*(r2)+(d)')],
    [case('{{if:t==0|0;3|0}}')],
    [
        '**Principe.** Un nombre est solution si, en remplaçant $x$ par ce nombre, l\'inégalité est '
        '**vraie**. L\'inégalité est stricte : si le membre de gauche est **égal** à ${{d}}$, le nombre '
        'n\'est pas solution.',
        '$x={{n0}}$ : ${{eval:(a)*(n0)^2+(b)*(n0)+(c)}}<{{d}}$ est vrai : **solution**.',
        '$x={{n1}}$ : le membre de gauche vaut ${{eval:(a)*(n1)^2+(b)*(n1)+(c)}}$, c\'est **égal** à '
        '${{d}}$ : l\'inégalité stricte est fausse, **pas une solution**.',
        '$x={{n2}}$ : le membre de gauche vaut ${{eval:(a)*(n2)^2+(b)*(n2)+(c)}}$, ce qui est '
        '**supérieur** à ${{d}}$ : **pas une solution**.',
        '$x={{n3}}$ : le membre de gauche vaut ${{eval:(a)*(n3)^2+(b)*(n3)+(c)}}$ : '
        '{{if:t==0|c\'est **inférieur** à ${{d}}$, **solution**.|c\'est **supérieur** à ${{d}}$, '
        '**pas une solution**.}}',
    ],
    'Remplace $x$ par chaque nombre dans le membre de gauche et compare le résultat à ${{d}}$. '
    'Un résultat égal à ${{d}}$ ne vérifie pas une inégalité stricte.',
    ['u!=w'],
)


def specs_n5():
    s = []
    v = {'r1': 2, 'r2': -3, 'a': 2, 'd': 3, 'k': 4, 'w1': -2, 'w2': 1}
    v['b'] = -2 * (2 + -3) + 3
    v['c'] = 2 * 2 * -3 + 4
    s += [
        spec('v0 : x = 2 et x = −3 sont solutions', 0, v, 'correct', ['0;1']),
        spec('v0 : ordre de coche différent', 0, v, 'correct', ['1;0']),
        spec('v0 : un nombre faux coché en plus', 0, v, 'incorrect', ['0;1;2']),
        spec('v0 : une solution oubliée (½)', 0, v, 'unoptimal_form', ['0']),
        spec('v0 : un seul nombre, faux', 0, v, 'incorrect', ['3']),
    ]
    v = {'r1': -1, 'r2': 0, 'a': 1, 'd': 2, 'k': 3, 'w1': 1, 'w2': 4}
    v['b'] = -1 * (-1 + 0) + 2
    v['c'] = 1 * -1 * 0 + 3
    s += [spec('v0 : x = −1 et x = 0 (racine nulle)', 0, v, 'correct', ['0;1'])]
    # v1 : t = 0 (deux solutions), puis t = 1 (une seule)
    v = {'a': 2, 'd': 1, 'g': 5, 'r1': -2, 'r2': 3, 'u': 1, 'w': 3, 's': 0, 't': 0,
         'n0': -1, 'n1': -2, 'n2': -3, 'n3': 1, 'b': -2, 'c': -12 + 1}
    s += [
        spec('v1 : 2x² − 2x − 11 < 1 sur ]−2 ; 3[ : −1 et 1 solutions', 1, v, 'correct', ['0;3']),
        spec('v1 : l\'égalité cochée à tort (−2)', 1, v, 'incorrect', ['0;1;3']),
        spec('v1 : un nombre hors de l\'intervalle coché', 1, v, 'incorrect', ['0;2;3']),
        spec('v1 : une solution oubliée (½)', 1, v, 'unoptimal_form', ['0']),
    ]
    v = {'a': 1, 'd': -3, 'g': 4, 'r1': -3, 'r2': 1, 's': 1, 't': 1, 'u': 2, 'w': 1,
         'n0': -1, 'n1': 1, 'n2': -4, 'n3': 2, 'b': 2, 'c': -3 - 3}
    s += [
        spec('v1 : x² + 2x − 6 < −3 : −1 seule solution (t = 1)', 1, v, 'correct', ['0']),
        spec('v1 : l\'égalité (x = 1) cochée à tort', 1, v, 'incorrect', ['0;1']),
    ]
    return s


N5 = modele(
    'Ces nombres sont-ils solutions ?',
    'Cocher, parmi quatre nombres, ceux qui sont solutions : équation du second degré mise sous la '
    'forme ax² + bx + c = dx + k (deux solutions), inéquation stricte ax² + bx + c < d dont un des '
    'nombres donne l\'égalité (pièges : ne tester qu\'un membre, compter l\'égalité comme solution, '
    'carré d\'un nombre négatif)',
    2, 150, [N5_V0, N5_V1], specs_n5())


# =============================================================================================
# N6 — 2-279 : trouver l'erreur dans une résolution. Deux cases : l'étape fausse (choix), puis S.
# =============================================================================================

N6_CONSIGNE = ('Un élève résout l\'équation ${{EQ}}$. Une seule de ses étapes est fausse ; les '
               'étapes suivantes sont ensuite écrites **correctement à partir de la ligne fausse**.')


def lignes(chaines):
    """Cinq lignes `- **Étape k** : $…$`, chaque ligne choisie par la valeur de `e`."""
    out = []
    for k in range(5):
        out.append('- **Étape ' + str(k + 1) + '** : $' + pick('er', [c[k] for c in chaines]) + '$')
    return '\n'.join(out)


CHOIX_ETAPES = ('```choix\nmelanger: non\n- Étape 1\n- Étape 2\n- Étape 3\n- Étape 4\n- Étape 5\n```')

N6_SUITE = ('\n\nQuelle est l\'étape fausse ? Indique la **première** ligne qui contient une erreur.\n\n'
            + CHOIX_ETAPES +
            '\n\nL\'ensemble des solutions de l\'équation est $S=?$.')


def etapes_n6(equation, chaines, explications, bonne_resolution, solution):
    return [
        '**Résolution juste.** ' + bonne_resolution,
        '**Étape fausse.** L\'erreur se trouve ici : ' + pick('er', explications),
        'Les lignes suivantes reprennent le résultat de la ligne fausse : leur solution '
        'n\'est donc pas celle de l\'équation. La bonne solution est '
        + solution + '.',
    ]


# --- Variation 1 : ax + b = cx + d ---

A_ = '{{eval:(a)*x}}{{eval:-(c)*x;+}}'
EQ1 = '{{eval:(a)*x+(b)}}={{eval:(c)*x+(d)}}'
FR = lambda num, den: 'x=\\frac{ ' + num + ' }{ ' + den + ' }'
DB = '{{eval:(d)-(b)}}'
AC = '{{eval:(a)-(c)}}'
S_ = lambda v: 'S=\\{ ' + v + ' \\}'

CH1 = [
    # e = 0 : signe gardé en changeant de membre (le terme b reste « + » à droite)
    [A_ + '={{eval:(d)+(b)}}', '{{eval:((a)-(c))*x}}={{eval:(d)+(b)}}',
     FR('{{eval:(d)+(b)}}', AC), 'x={{xf0}}', S_('{{xf0}}')],
    # e = 1 : a + c au lieu de a − c
    [A_ + '=' + DB, '{{eval:((a)+(c))*x}}=' + DB, FR(DB, '{{eval:(a)+(c)}}'), 'x={{xf1}}',
     S_('{{xf1}}')],
    # e = 2 : division par a au lieu de a − c
    [A_ + '=' + DB, '{{eval:((a)-(c))*x}}=' + DB, FR(DB, '{{a}}'), 'x={{xf2}}', S_('{{xf2}}')],
    # e = 3 : signe perdu à la division
    [A_ + '=' + DB, '{{eval:((a)-(c))*x}}=' + DB, FR(DB, AC), 'x={{xf3}}', S_('{{xf3}}')],
]
EXPL1 = [
    'à l\'étape 1, le nombre ${{b}}$ a changé de membre sans changer de signe : on doit obtenir '
    '${{eval:(d)-(b)}}$ dans le membre de droite, pas ${{eval:(d)+(b)}}$.',
    'à l\'étape 2, on a écrit ${{eval:(a)+(c)}}x$ : en regroupant ${{eval:(a)*x}}{{eval:-(c)*x;+}}$, '
    'le coefficient de $x$ est ${{eval:(a)-(c)}}$.',
    'à l\'étape 3, on a divisé par ${{a}}$ : il faut diviser par le coefficient de $x$ obtenu, '
    '${{eval:(a)-(c)}}$.',
    'à l\'étape 4, le signe a été perdu : ${{eval:(d)-(b)}}$ divisé par ${{eval:(a)-(c)}}$ vaut '
    '${{x0}}$, pas ${{xf3}}$ (le quotient de deux nombres de même signe est positif, de signes '
    'contraires négatif).',
]

N6_V0 = variation(
    N6_CONSIGNE.replace('{{EQ}}', EQ1) + '\n\n' + lignes([[l for l in c] for c in CH1]) + N6_SUITE,
    [X, var('x0', '1..6;±'), var('a', '1..6;±'), var('c', '1..6;±!a'), var('b', '1..9;±'),
     var('d', 'eval:((a)-(c))*(x0)+(b)'),
     var('xf0', 'eval:((d)+(b))/((a)-(c))'), var('xf1', 'eval:((d)-(b))/((a)+(c))'),
     var('xf2', 'eval:((d)-(b))/(a)'), var('xf3', 'eval:-(x0)'), var('er', '0..3')],
    [case('{{er}}'),
     case('\\{ {{x0}} \\}', [
         erreur(pick('er', ['\\{ {{xf0}} \\}', '\\{ {{xf1}} \\}', '\\{ {{xf2}} \\}',
                            '\\{ {{xf3}} \\}']),
                'Tu as donné la solution de la résolution de l\'élève, qui contient une erreur : '
                'repère d\'abord l\'étape fausse, puis recommence la résolution à partir de là.',
                'Solution de la résolution fausse'),
     ], answerKind='intervalles')],
    etapes_n6(EQ1, CH1, EXPL1,
              '$$\\begin{align}' + EQ1 + '&\\iff ' + A_ + '=' + DB + '\\\\&\\iff {{eval:((a)-(c))*x}}='
              + DB + '\\\\&\\iff x=\\frac{ ' + DB + ' }{ ' + AC + ' }={{x0}}\\end{align}$$',
              '$' + couleur('S=\\{ {{x0}} \\}') + '$'),
    'Refais toi-même la résolution de l\'équation, ligne par ligne, puis compare tes lignes à '
    'celles de l\'élève : la première qui diffère est la ligne fausse.',
    ['(a)+(c)!=0', '(a)-(c)!=1', '(a)-(c)!=-1', '(a)+(c)!=1', '(a)+(c)!=-1', 'a!=1', 'a!=-1', 'xf0!=x0', 'xf1!=x0', 'xf2!=x0'],
)

# --- Variation 2 : k(ux + v) = wx + z ---

EQ2 = '{{k}}({{eval:(u)*x+(v)}})={{eval:(w)*x+(z)}}'
KUX = '{{eval:(k)*(u)*x}}'
KV = '{{eval:(k)*(v);+}}'
WX = '{{eval:-(w)*x;+}}'
ZKV = '{{eval:(z)-(k)*(v)}}'
KUW = '{{eval:(k)*(u)-(w)}}'

CH2 = [
    # e = 0 : distribution oubliée sur v
    [KUX + '{{eval:(v);+}}={{eval:(w)*x+(z)}}', KUX + WX + '={{eval:(z)-(v)}}',
     '{{eval:((k)*(u)-(w))*x}}={{eval:(z)-(v)}}', FR('{{eval:(z)-(v)}}', KUW), 'x={{yf0}}'],
    # e = 1 : signe gardé en déplaçant le terme constant
    [KUX + KV + '={{eval:(w)*x+(z)}}', KUX + WX + '={{eval:(z)+(k)*(v)}}',
     '{{eval:((k)*(u)-(w))*x}}={{eval:(z)+(k)*(v)}}', FR('{{eval:(z)+(k)*(v)}}', KUW),
     'x={{yf1}}'],
    # e = 2 : k·u + w au lieu de k·u − w
    [KUX + KV + '={{eval:(w)*x+(z)}}', KUX + WX + '=' + ZKV,
     '{{eval:((k)*(u)+(w))*x}}=' + ZKV, FR(ZKV, '{{eval:(k)*(u)+(w)}}'), 'x={{yf2}}'],
    # e = 3 : division par k·u seulement
    [KUX + KV + '={{eval:(w)*x+(z)}}', KUX + WX + '=' + ZKV,
     '{{eval:((k)*(u)-(w))*x}}=' + ZKV, FR(ZKV, '{{eval:(k)*(u)}}'), 'x={{yf3}}'],
]
# Les lignes 2 (e = 0) et 5 des chaînes : ligne 5 = valeur de x ; S est demandé dans la case 2
EXPL2 = [
    'à l\'étape 1, la distribution est oubliée : ${{k}}$ multiplie ${{eval:(u)*x}}$ **et** '
    '${{v}}$, on obtient ${{eval:(k)*(v)}}$ et non ${{v}}$.',
    'à l\'étape 2, le terme ${{eval:(k)*(v)}}$ passe dans l\'autre membre **sans changer de signe**.',
    'à l\'étape 3, on a écrit ${{eval:(k)*(u)+(w)}}x$ : le coefficient de $x$ est '
    '${{eval:(k)*(u)-(w)}}$.',
    'à l\'étape 4, on a divisé par ${{eval:(k)*(u)}}$ seulement : il faut diviser par le coefficient '
    'de $x$ obtenu, ${{eval:(k)*(u)-(w)}}$.',
]

N6_V1 = variation(
    N6_CONSIGNE.replace('{{EQ}}', EQ2) + '\n\n' + lignes(CH2) + N6_SUITE,
    [X, var('x0', '1..6;±'), var('k', '2..6;±'), var('u', '1..4;±'), var('v', '1..6;±'),
     var('w', '1..9;±'), var('z', 'eval:((k)*(u)-(w))*(x0)+(k)*(v)'),
     var('yf0', 'eval:((z)-(v))/((k)*(u)-(w))'), var('yf1', 'eval:((z)+(k)*(v))/((k)*(u)-(w))'),
     var('yf2', 'eval:((z)-(k)*(v))/((k)*(u)+(w))'), var('yf3', 'eval:((z)-(k)*(v))/((k)*(u))'),
     var('er', '0..3')],
    [case('{{er}}'),
     case('\\{ {{x0}} \\}', [
         erreur(pick('er', ['\\{ {{yf0}} \\}', '\\{ {{yf1}} \\}', '\\{ {{yf2}} \\}',
                            '\\{ {{yf3}} \\}']),
                'Tu as donné la solution de la résolution de l\'élève, qui contient une erreur : '
                'repère d\'abord l\'étape fausse, puis recommence la résolution à partir de là.',
                'Solution de la résolution fausse'),
     ], answerKind='intervalles')],
    etapes_n6(EQ2, CH2, EXPL2,
              '$$\\begin{align}' + EQ2 + '&\\iff ' + KUX + KV + '={{eval:(w)*x+(z)}}\\\\&\\iff ' + KUX + WX
              + '=' + ZKV + '\\\\&\\iff ' + '{{eval:((k)*(u)-(w))*x}}=' + ZKV + '\\\\&\\iff '
              + FR(ZKV, KUW) + '={{x0}}\\end{align}$$', '$' + couleur('S=\\{ {{x0}} \\}') + '$'),
    'Commence par développer le produit du membre de gauche, puis refais toi-même la résolution : la première de tes '
    'lignes qui diffère de celle de l\'élève est la ligne fausse.',
    ['(k)*(u)-(w)!=0', '(k)*(u)+(w)!=0', '(k)*(u)-(w)!=1', '(k)*(u)-(w)!=-1', '(k)*(u)+(w)!=1', '(k)*(u)+(w)!=-1', 'yf0!=x0', 'yf1!=x0', 'yf2!=x0', 'yf3!=x0'],
)


def n6_v0(a, c, b, x0, e):
    d = (a - c) * x0 + b
    xf = [Fraction(d + b, a - c), Fraction(d - b, a + c), Fraction(d - b, a), Fraction(-x0)]
    v = {'x0': x0, 'a': a, 'c': c, 'b': b, 'd': d, 'er': e, 'xf0': fr(xf[0]), 'xf1': fr(xf[1]),
         'xf2': fr(xf[2]), 'xf3': fr(xf[3])}
    return v, xf[e]


def n6_v1(k, u, v_, w, x0, e):
    z = (k * u - w) * x0 + k * v_
    yf = [Fraction(z - v_, k * u - w), Fraction(z + k * v_, k * u - w),
          Fraction(z - k * v_, k * u + w), Fraction(z - k * v_, k * u)]
    v = {'x0': x0, 'k': k, 'u': u, 'v': v_, 'w': w, 'z': z, 'er': e, 'yf0': fr(yf[0]),
         'yf1': fr(yf[1]), 'yf2': fr(yf[2]), 'yf3': fr(yf[3])}
    return v, yf[e]


MSG_N6 = ('Tu as donné la solution de la résolution de l\'élève, qui contient une erreur : repère '
          'd\'abord l\'étape fausse, puis recommence la résolution à partir de là.')


def specs_n6():
    s = []
    noms0 = ['signe gardé', 'a + c', 'division par a', 'signe perdu']
    for e, (a, c, b, x0) in enumerate([(5, 2, 3, 4), (3, -1, -5, 2), (4, 1, 6, -3), (6, 2, -4, 3)]):
        v, xf = n6_v0(a, c, b, x0, e)
        s += [
            spec('v0 : ' + noms0[e] + ' → étape ' + str(e + 1), 0, v, 'correct',
                 [str(e), ens(x0)]),
            spec('v0 : ' + noms0[e] + ' : étape qui suit l\'erreur désignée', 0, v, 'incorrect',
                 [str(e + 1), ens(x0)]),
            spec('v0 : ' + noms0[e] + ' : bonne étape, solution de la résolution fausse', 0, v,
                 'incorrect', [str(e), ens(xf)], MSG_N6),
        ]
    noms1 = ['distribution oubliée', 'signe gardé', 'k·u + w', 'division par k·u']
    for e, (k, u, v_, w, x0) in enumerate([(3, 2, 4, 4, 2), (2, 3, -2, 4, -3), (4, 1, 3, 2, 2),
                                           (-3, 2, 2, 4, 1)]):
        v, yf = n6_v1(k, u, v_, w, x0, e)
        s += [
            spec('v1 : ' + noms1[e] + ' → étape ' + str(e + 1), 1, v, 'correct',
                 [str(e), ens(x0)]),
            spec('v1 : ' + noms1[e] + ' : étape qui suit l\'erreur désignée', 1, v, 'incorrect',
                 [str(e + 1), ens(x0)]),
            spec('v1 : ' + noms1[e] + ' : bonne étape, solution de la résolution fausse', 1, v,
                 'incorrect', [str(e), ens(yf)], MSG_N6),
        ]
    return s


N6 = modele(
    'Trouver l\'erreur dans une résolution',
    'Une résolution d\'équation du premier degré en cinq étapes contient une erreur : choisir '
    'l\'étape fausse, puis donner la bonne solution S = { … } (ax + b = cx + d : signe gardé, a + c '
    'au lieu de a − c, division par le mauvais nombre, signe perdu ; k(ux + v) = wx + z : '
    'distribution oubliée, signe gardé, somme au lieu de différence, division par le mauvais '
    'nombre ; pièges : désigner la ligne qui suit l\'erreur, donner la solution de la résolution fausse)',
    2, 240, [N6_V0, N6_V1], specs_n6())


# =============================================================================================
# N7 — 2-280 : position relative de deux droites, par le calcul (réponse en intervalle).
# f(x) = ax + b, g(x) = cx + d ; a − c = m(2s − 1) ; la borne k est entière.
# =============================================================================================

N7_VARS = [X, var('c', '1..6;±'), var('m', '1..4'), var('s', '0..1'),
           var('a', 'eval:(c)+(m)*(2*(s)-1)'), var('k', '1..6;±'), var('b', '1..9;±'),
           var('d', 'eval:(b)+(m)*(2*(s)-1)*(k)')]
N7_COND = ['a!=0', 'c!=0']
N7_ENONCE = ('Dans un repère, on considère les droites $\\mathcal{C}_f$ et $\\mathcal{C}_g$ '
             'représentant les fonctions $f(x)={{eval:(a)*x+(b)}}$ et $g(x)={{eval:(c)*x+(d)}}$.\n\n')
N7_REFUS = (' Réponds par un intervalle (ou une réunion d\'intervalles) : une inégalité '
            '($x>3$) est refusée.')

N7_V0 = variation(
    N7_ENONCE + 'Sur quel ensemble la droite $\\mathcal{C}_f$ est-elle **strictement au-dessus** de '
    '$\\mathcal{C}_g$ ?' + N7_REFUS + '\n\nOn trouve $S=?$.',
    N7_VARS,
    [case('{{if:s==1|]{{k}};+\\infty[|]-\\infty;{{k}}[}}', [
        erreur('{{if:s==1|]-\\infty;{{k}}[|]{{k}};+\\infty[}}',
               '{{if:s==1|On divise par un nombre positif : le sens de l\'inégalité ne change pas.|'
               'On divise par un nombre négatif : le sens de l\'inégalité change.}}',
               'Sens de l\'inégalité'),
        erreur('{{if:s==1|[{{k}};+\\infty[|]-\\infty;{{k}}]}}',
               '« Strictement au-dessus » : l\'inégalité est stricte, la borne est exclue (crochet '
               'ouvert).', 'Borne incluse'),
        erreur('{{if:s==1|]{{eval:-(k)}};+\\infty[|]-\\infty;{{eval:-(k)}}[}}',
               'Vérifie le signe de la borne : on divise {{eval:(d)-(b)}} par {{eval:(a)-(c)}}.', 'Signe de la borne'),
    ], answerKind='intervalles')],
    [
        '$\\mathcal{C}_f$ est strictement au-dessus de $\\mathcal{C}_g$ lorsque $f(x)>g(x)$.',
        '$$\\begin{align}{{eval:(a)*x+(b)}}&>{{eval:(c)*x+(d)}}\\\\{{eval:((a)-(c))*x}}&>{{eval:(d)-(b)}}'
        '\\end{align}$$',
        'On divise par ${{eval:(a)-(c)}}$, nombre {{if:s==1|**positif** : le sens ne change pas|'
        '**négatif** : le sens **change**}}. $x{{if:s==1|>|<}}{{k}}$.',
        '$S=' + couleur('{{if:s==1|\\left]{{k}}\\,;+\\infty\\right[|\\left]-\\infty\\,;{{k}}\\right[}}')
        + '$.',
    ],
    'Écris l\'inégalité $f(x)>g(x)$, regroupe les $x$ d\'un côté et les nombres de l\'autre, puis '
    'divise par le coefficient de $x$ : regarde son signe.',
    N7_COND + ['d!=b'],
)

N7_V1 = variation(
    N7_ENONCE + 'Sur quel ensemble la droite $\\mathcal{C}_f$ est-elle **en dessous de** '
    '$\\mathcal{C}_g$ ou **sur** $\\mathcal{C}_g$ ?' + N7_REFUS + '\n\nOn trouve $S=?$.',
    N7_VARS,
    [case('{{if:s==1|]-\\infty;{{k}}]|[{{k}};+\\infty[}}', [
        erreur('{{if:s==1|[{{k}};+\\infty[|]-\\infty;{{k}}]}}',
               '{{if:s==1|On divise par un nombre positif : le sens de l\'inégalité ne change pas.|'
               'On divise par un nombre négatif : le sens de l\'inégalité change.}}',
               'Sens de l\'inégalité'),
        erreur('{{if:s==1|]-\\infty;{{k}}[|]{{k}};+\\infty[}}',
               '« En dessous ou sur » : l\'inégalité est large, la borne est comprise (crochet '
               'fermé).', 'Borne exclue'),
        erreur('{{if:s==1|]-\\infty;{{eval:-(k)}}]|[{{eval:-(k)}};+\\infty[}}',
               'Vérifie le signe de la borne : on divise {{eval:(d)-(b)}} par {{eval:(a)-(c)}}.', 'Signe de la borne'),
    ], answerKind='intervalles')],
    [
        '$\\mathcal{C}_f$ est en dessous de $\\mathcal{C}_g$ ou sur $\\mathcal{C}_g$ lorsque '
        '$f(x)\\leqslant g(x)$.',
        '$$\\begin{align}{{eval:(a)*x+(b)}}&\\leqslant {{eval:(c)*x+(d)}}\\\\{{eval:((a)-(c))*x}}'
        '&\\leqslant {{eval:(d)-(b)}}\\end{align}$$',
        'On divise par ${{eval:(a)-(c)}}$, nombre {{if:s==1|**positif** : le sens ne change pas|'
        '**négatif** : le sens **change**}}. $x{{if:s==1|\\leqslant |\\geqslant }}{{k}}$.',
        '$S=' + couleur('{{if:s==1|\\left]-\\infty\\,;{{k}}\\right]|\\left[{{k}}\\,;+\\infty\\right[}}')
        + '$.',
    ],
    'Écris l\'inégalité $f(x)\\leqslant g(x)$, isole $x$ : quand tu divises par un nombre négatif, '
    'que devient le sens ? Et la borne est-elle comprise ?',
    N7_COND + ['d!=b'],
)


def n7_vars(c, m, s, k, b):
    a = c + m * (2 * s - 1)
    d = b + m * (2 * s - 1) * k
    return {'c': c, 'm': m, 's': s, 'a': a, 'k': k, 'b': b, 'd': d}


def iv(g, d, kk):
    """Intervalle de LaTeX : g, d ∈ {'[', ']'} ; kk = (borne gauche, borne droite)."""
    return g + kk[0] + ';' + kk[1] + d


def specs_n7():
    s = []
    for s_, c, m, k, b in [(1, 2, 3, 4, 1), (0, 3, 2, -2, 4)]:
        v = n7_vars(c, m, s_, k, b)
        K, N = str(k), str(-k)
        juste = (']' + K + ';+\\infty[') if s_ == 1 else (']-\\infty;' + K + '[')
        sens = (']-\\infty;' + K + '[') if s_ == 1 else (']' + K + ';+\\infty[')
        borne = ('[' + K + ';+\\infty[') if s_ == 1 else (']-\\infty;' + K + ']')
        signe = (']' + N + ';+\\infty[') if s_ == 1 else (']-\\infty;' + N + '[')
        msg_sens = ('On divise par un nombre positif : le sens de l\'inégalité ne change pas.'
                    if s_ == 1 else 'On divise par un nombre négatif : le sens de l\'inégalité change.')
        t = 'v0 (a−c ' + ('>' if s_ == 1 else '<') + ' 0)'
        s += [
            spec(t + ' : C_f strictement au-dessus', 0, v, 'correct', [juste]),
            spec(t + ' : sens', 0, v, 'incorrect', [sens], msg_sens),
            spec(t + ' : borne incluse', 0, v, 'incorrect', [borne],
                 '« Strictement au-dessus » : l\'inégalité est stricte, la borne est exclue '
                 '(crochet ouvert).'),
            spec(t + ' : signe de la borne', 0, v, 'incorrect', [signe],
                 'Vérifie le signe de la borne : on divise ' + str(v['d'] - v['b']) + ' par ' + str(v['a'] - v['c']) + '.'),
        ]
    for s_, c, m, k, b in [(1, -3, 2, 3, 5), (0, 4, 1, -1, -3)]:
        v = n7_vars(c, m, s_, k, b)
        K, N = str(k), str(-k)
        juste = (']-\\infty;' + K + ']') if s_ == 1 else ('[' + K + ';+\\infty[')
        sens = ('[' + K + ';+\\infty[') if s_ == 1 else (']-\\infty;' + K + ']')
        borne = (']-\\infty;' + K + '[') if s_ == 1 else (']' + K + ';+\\infty[')
        signe = (']-\\infty;' + N + ']') if s_ == 1 else ('[' + N + ';+\\infty[')
        msg_sens = ('On divise par un nombre positif : le sens de l\'inégalité ne change pas.'
                    if s_ == 1 else 'On divise par un nombre négatif : le sens de l\'inégalité change.')
        t = 'v1 (a−c ' + ('>' if s_ == 1 else '<') + ' 0)'
        s += [
            spec(t + ' : C_f en dessous ou sur', 1, v, 'correct', [juste]),
            spec(t + ' : sens', 1, v, 'incorrect', [sens], msg_sens),
            spec(t + ' : borne exclue', 1, v, 'incorrect', [borne],
                 '« En dessous ou sur » : l\'inégalité est large, la borne est comprise '
                 '(crochet fermé).'),
            spec(t + ' : signe de la borne', 1, v, 'incorrect', [signe],
                 'Vérifie le signe de la borne : on divise ' + str(v['d'] - v['b']) + ' par ' + str(v['a'] - v['c']) + '.'),
        ]
    return s


N7 = modele(
    'Position relative de deux droites',
    'Position de la droite C_f par rapport à C_g (f et g affines) par le calcul de f(x) > g(x) '
    '(strictement au-dessus) ou f(x) ⩽ g(x) (en dessous ou sur) : réponse en intervalle (pièges : '
    'sens non changé en divisant par un nombre négatif, borne incluse ou exclue à tort, signe de la borne)',
    2, 150, [N7_V0, N7_V1], specs_n7())


# =============================================================================================
# N8 — 2-279 : résoudre un problème par une équation (réponse : un nombre)
# =============================================================================================

ETAPE = '**Mise en équation.** '

N8_V0 = variation(
    'Deux salles de sport proposent chacune un abonnement, puis un prix par séance.\n\n'
    '- Salle A : abonnement de ${{a1}}~\\unit{€}$, puis ${{p1}}~\\unit{€}$ par séance.\n'
    '- Salle B : abonnement de ${{a2}}~\\unit{€}$, puis ${{p2}}~\\unit{€}$ par séance.\n\n'
    'Au bout de combien de séances les deux salles coûtent-elles exactement le même prix ?\n\n'
    '$?$ séances.',
    [X, var('n', '4..20'), var('dl', '1..4'), var('a1', '5..30'), var('a2', 'eval:(a1)+(dl)*(n)'),
     var('p2', '2..8'), var('p1', 'eval:(p2)+(dl)'), var('cout', 'eval:(a1)+(p1)*(n)')],
    [case('{{n}}', [
        erreur('{{cout}}', 'Tu as trouvé le prix payé dans chaque salle : on demande le nombre de '
               'séances.', 'Le prix au lieu du nombre de séances'),
        erreur('{{eval:((a2)-(a1))/((p1)+(p2))}}', 'Les prix par séance se retranchent : on calcule la différence des deux prix par séance, pas leur somme.',
               'Prix par séance additionnés'),
        erreur('{{eval:((a1)+(a2))/((p1)-(p2))}}', 'Les abonnements se retranchent : on calcule la différence des deux abonnements, pas leur somme.',
               'Abonnements additionnés'),
    ])],
    [
        ETAPE + 'On appelle $x$ le nombre de séances. Dans la salle A on paie ${{a1}}+{{p1}}x$, '
        'dans la salle B ${{a2}}+{{p2}}x$. Les deux prix sont égaux :',
        '$$\\begin{align}{{a1}}+{{p1}}x&={{a2}}+{{p2}}x\\\\{{p1}}x-{{p2}}x&={{a2}}-{{a1}}\\\\'
        '{{eval:(dl)*x}}&={{eval:(a2)-(a1)}}\\\\x&=' + couleur('{{n}}') + '\\end{align}$$',
        'Vérification : ${{a1}}+{{p1}}\\times{{n}}={{cout}}$ et ${{a2}}+{{p2}}\\times{{n}}={{cout}}$ '
        '(en euros) : les deux prix sont bien égaux.',
    ],
    'Appelle $x$ le nombre de séances et écris le prix de chaque salle avec $x$ : '
    'abonnement + prix par séance fois $x$. Les deux prix sont égaux.',
)

N8_V1 = variation(
    'On augmente de ${{a}}~\\unit{cm}$ le côté d\'un carré : l\'aire du carré '
    'augmente alors de ${{A}}~\\unit{cm^2}$.\n\nQuelle était la longueur du côté du carré de départ ?'
    '\n\n$?~\\unit{cm}$',
    [var('x0', '3..15'), var('a', '1..6'), var('A', 'eval:2*(a)*(x0)+(a)^2'),
     var('grand', 'eval:(x0)+(a)')],
    [case('{{x0}}', [
        erreur('{{grand}}', 'Tu as trouvé le côté du grand carré, après l\'augmentation : on demande '
               'le côté du carré de départ.', 'Côté du grand carré'),
        erreur('{{eval:((A)-(a)^2)/(a)}}', "N'oublie pas le facteur 2 du double produit quand tu développes le carré de la somme.",
               'Le double produit sans le 2'),
        erreur('{{eval:(A)/(2*(a))}}', "Développer le carré d'une somme ne donne pas seulement le double produit : le carré du nombre ajouté reste à retrancher.", 'Le carré de la constante oublié'),
    ])],
    [
        ETAPE + 'Le nouveau côté mesure $x+{{a}}$. L\'aire augmente de ${{A}}$ :',
        '$$\\begin{align}(x+{{a}})^2-x^2&={{A}}\\\\x^2+{{eval:2*a}}x+{{eval:(a)^2}}-x^2&={{A}}\\\\'
        '{{eval:2*a}}x&={{eval:(A)-(a)^2}}\\\\x&=' + couleur('{{x0}}') + '\\end{align}$$',
        'Vérification : $({{x0}}+{{a}})^2-{{x0}}^2={{eval:((x0)+(a))^2}}-{{eval:(x0)^2}}={{A}}$.',
    ],
    'Appelle $x$ le côté de départ : l\'aire de départ est $x^2$. Écris l\'aire du nouveau carré, '
    'puis la différence des deux aires. Attention : $(x+a)^2 \\neq x^2+a^2$.',
)

N8_V2 = variation(
    'Un rectangle a un périmètre de ${{P}}~\\unit{cm}$. Sa longueur dépasse sa largeur de '
    '${{a}}~\\unit{cm}$.\n\nQuelle est la longueur de ce rectangle ?\n\n$?~\\unit{cm}$',
    [var('l', '3..15'), var('a', '1..9'), var('P', 'eval:4*(l)+2*(a)'), var('L', 'eval:(l)+(a)')],
    [case('{{L}}', [
        erreur('{{l}}', 'Tu as trouvé la largeur : on demande la longueur, qui dépasse la largeur.', 'La largeur'),
        erreur('{{eval:((P)+(a))/2}}', 'Le périmètre compte deux largeurs et deux longueurs, pas une seule de chaque.', 'Périmètre compté à moitié'),
        erreur('{{eval:((P)-(a))/4+(a)}}', 'Pense à multiplier aussi par 2 le nombre dont la longueur dépasse la largeur : on distribue le 2.', 'Le 2 non distribué'),
    ])],
    [
        ETAPE + 'On appelle $x$ la largeur, en cm. La longueur mesure $x+{{a}}$ et le périmètre vaut '
        '${{P}}$ :',
        '$$\\begin{align}2x+2(x+{{a}})&={{P}}\\\\4x+{{eval:2*a}}&={{P}}\\\\4x&={{eval:(P)-2*(a)}}\\\\'
        'x&={{l}}\\end{align}$$',
        'La largeur mesure ${{l}}~\\unit{cm}$, donc la longueur mesure ${{l}}+{{a}}='
        + couleur('{{L}}') + '~\\unit{cm}$.',
    ],
    'Appelle $x$ la largeur : combien mesure la longueur ? Le périmètre est la somme des quatre '
    'côtés. Pense à répondre à la question posée.',
)


def specs_n8():
    s = []
    n, dl, a1, p2 = 8, 2, 12, 3
    a2, p1 = a1 + dl * n, p2 + dl
    cout = a1 + p1 * n
    v = {'n': n, 'dl': dl, 'a1': a1, 'a2': a2, 'p2': p2, 'p1': p1, 'cout': cout}
    s += [
        spec('v0 : 12 + 5x = 28 + 3x → 8 séances', 0, v, 'correct', [str(n)]),
        spec('v0 : le prix au lieu du nombre de séances', 0, v, 'incorrect', [str(cout)],
             'Tu as trouvé le prix payé dans chaque salle : on demande le nombre de séances.'),
        spec('v0 : prix par séance additionnés', 0, v, 'incorrect', [fr(Fraction(a2 - a1, p1 + p2))],
             'Les prix par séance se retranchent : on calcule la différence des deux prix par séance, pas leur somme.'),
        spec('v0 : abonnements additionnés', 0, v, 'incorrect', [fr(Fraction(a1 + a2, p1 - p2))],
             'Les abonnements se retranchent : on calcule la différence des deux abonnements, pas leur somme.'),
    ]
    x0, a = 6, 3
    A = 2 * a * x0 + a * a
    v = {'x0': x0, 'a': a, 'A': A, 'grand': x0 + a}
    s += [
        spec('v1 : côté +3, aire +45 → 6', 1, v, 'correct', [str(x0)]),
        spec('v1 : côté du grand carré', 1, v, 'incorrect', [str(x0 + a)],
             'Tu as trouvé le côté du grand carré, après l\'augmentation : on demande le côté du '
             'carré de départ.'),
        spec('v1 : double produit sans le 2', 1, v, 'incorrect', [fr(Fraction(A - a * a, a))],
             "N'oublie pas le facteur 2 du double produit quand tu développes le carré de la somme."),
        spec('v1 : carré de la constante oublié', 1, v, 'incorrect', [fr(Fraction(A, 2 * a))],
             "Développer le carré d'une somme ne donne pas seulement le double produit : le carré du nombre ajouté reste à retrancher."),
    ]
    l, a = 7, 4
    P = 4 * l + 2 * a
    v = {'l': l, 'a': a, 'P': P, 'L': l + a}
    s += [
        spec('v2 : périmètre 36, longueur = largeur + 4 → 11', 2, v, 'correct', [str(l + a)]),
        spec('v2 : la largeur', 2, v, 'incorrect', [str(l)],
             'Tu as trouvé la largeur : on demande la longueur, qui dépasse la largeur.'),
        spec('v2 : périmètre compté à moitié', 2, v, 'incorrect', [fr(Fraction(P + a, 2))],
             'Le périmètre compte deux largeurs et deux longueurs, pas une seule de chaque.'),
        spec('v2 : le 2 non distribué', 2, v, 'incorrect', [fr(Fraction(P - a, 4) + a)],
             'Pense à multiplier aussi par 2 le nombre dont la longueur dépasse la largeur : on distribue le 2.'),
    ]
    return s


N8 = modele(
    'Résoudre un problème par une équation',
    'Mettre en équation et résoudre jusqu\'au nombre : deux salles de sport aux tarifs égaux (au '
    'bout de combien de séances ?), carré dont le côté augmente et l\'aire aussi ((x + a)² − x² = A), '
    'longueur d\'un rectangle de périmètre donné (pièges : réponse à une autre question, '
    '(x + a)² = x² + a², périmètre compté à moitié, abonnements additionnés)',
    3, 210, [N8_V0, N8_V1, N8_V2], specs_n8())


ecrire('n5-ces-nombres-sont-ils-solutions', N5)
ecrire('n6-trouver-l-erreur-dans-une-resolution', N6)
ecrire('n7-position-relative-de-deux-droites', N7)
ecrire('n8-resoudre-un-probleme-par-une-equation', N8)
