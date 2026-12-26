"""Écrit les modèles neufs du chantier idees-2de-fonctions (N1 à N4) dans
scripts/questions/idees-2de-fonctions-neufs/.

Phase 0 validée par David (journal docs/wip/idees-2de-fonctions-progress.md, fiches N1 à N4) :
- N1 « Comparer des images avec un tableau de variations » (2-473, nœud Fonctions > Généralités
  sur les fonctions > variations) : case choix de 3 phrases, dont « on ne peut pas savoir » ;
- N2 « Encadrer le carré d'un nombre » (2-355, Fonctions > Fonction carré > variations) : deux
  cases nombre dans une double inégalité écrite dans l'énoncé ;
- N3 « Modéliser une situation par une fonction affine » (2-495, Généralités > images et
  antécédents) : f(x), une image, un antécédent, trois situations de la vie courante ;
- N4 « Calculer f(n + 1) » (même nœud, SANS point : aucun point de Seconde) : expressions
  développées réduites.

Niveaux : suivants libres des nœuds en prod (relevé MCP lecture seule du 2026-11-29) :
variations (Généralités) 1 à 6 pris → N1 = 7 ; variations (Fonction carré) 1 et 2 → N2 = 3 ;
images et antécédents 1, 2, 4 → N3 = 5, N4 = 6.

Ni theme, ni domain, ni subdomain, ni id : create-questions --publier écrit l'id.
⚠️ Le dossier contient aussi 5eec6d7d.json (brouillon d'une autre session) : ce script ne
l'écrit ni ne le supprime.

Règles suivies (couvrir-un-niveau.md § 5) : trois erreurs prévues par case d'écriture ordinaire
quand l'erreur est réelle (sans en inventer), chacune avec sa spec `incorrect` qui nomme son
message ; pas d'erreurs prévues sur une case choix ; un coup de pouce par variation, sans la
réponse.

Hasard construit :
- N1 : les valeurs du tableau sont tirées dans des plages qui rendent les encadrements
  disjoints (variation 1 : max(y2, y3) < y0) ou chevauchants (variation 2 : y0 < y3 et y2 < y1,
  donc ]y0 ; y1[ et ]y2 ; y3[ ont un intérieur commun) sur TOUS les tirages ; le sens du
  tableau (↗↘↗ ou ↘↗↘) est un signe sg = ±1 qui multiplie toutes les valeurs.
- N3 : le montant donné à la question 3 est calculé à partir d'un nombre entier de séances (de
  km, de m³) : l'antécédent est toujours entier.
- N4 : forme réduite exigée = la contrainte `form` stricte par défaut (ADR 0013) : un
  développement non réduit est `bad_form` ; la consigne dit « développée et réduite ».

Usage : python3 docs/wip/questions/idees-2de-fonctions-neufs.py scripts/questions/idees-2de-fonctions-neufs
"""
import json
import os
import re
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
GENERALITES = 'Fonctions > Généralités sur les fonctions'
X = {'name': 'x', 'expression': 'x|x'}
N = {'name': 'n', 'expression': 'n|n'}

# Le message est réécrit à la résolution (couvrir-un-niveau.md § 5) : la spec le nomme sous sa
# forme réécrite. Le modèle garde l'écriture lisible.
REECRITURES = []


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    # (-5)^2 est réécrit \left( -5 \right)^2
    return re.sub(r'\((-\d+)\)\^2', r'\\left( \1 \\right)^2', texte)


def resoudre(texte, v):
    """Remplace les {{nom}} simples d'un message par leur valeur (pour les specs)."""
    return rw(re.sub(r'\{\{(\w+)\}\}', lambda mo: str(v[mo.group(1)]), texte))


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = resoudre(message, variables_)
    if violations is not None:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def modele(title, description, level, delay, variations, specs, rangement, shared=None,
           options=None):
    m = {'rangement': rangement, 'title': title, 'description': description, 'grades': ['2'],
         'level': level, 'delay': delay, 'status': 'draft'}
    if shared:
        m['shared'] = shared
    if options:
        m['options'] = options
    m['variations'] = variations
    m['testSpecs'] = specs
    return m


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def si(cond, oui, non):
    return '{{if:' + cond + '|' + oui + '|' + non + '}}'


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(lignes):
    return bloc('choix', 'melanger: non', *['- ' + l for l in lignes])


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


def intervalle(a, b):
    return '\\left[' + a + '\\,;' + b + '\\right]'


# =============================================================================================
# N1 — 2-473 : comparer deux images avec un tableau de variations.
# =============================================================================================
# Tableau à 4 valeurs de x : x0 < x1 < x2 < x3, sens ↗↘↗ si sg = 1, ↘↗↘ si sg = −1 ; les
# valeurs y_i = sg × b_i. Choix (ordre fixe) : 0 « f(u) < f(v) », 1 « f(u) > f(v) »,
# 2 « on ne peut pas savoir ». Dans les variations 0 et 1, sg = 1 donne f(u) > f(v) (choix 1),
# sg = −1 donne f(u) < f(v) (choix 0) : réponse (1 + sg)/2.

HAUT = si('sg==1', 'top', 'bottom')
BAS = si('sg==1', 'bottom', 'top')
TABLEAU_N1 = bloc('variation',
                  'variable: x',
                  'domain: {{x0}}, {{x1}}, {{x2}}, {{x3}}',
                  '',
                  'variation: f(x)',
                  '  {{x0}}: {{y0}}, ' + BAS,
                  '  {{x1}}: {{y1}}, ' + HAUT,
                  '  {{x2}}: {{y2}}, ' + BAS,
                  '  {{x3}}: {{y3}}, ' + HAUT)
ENONCE_N1 = ('Voici le tableau de variations d\'une fonction $f$ définie sur '
             '$' + intervalle('{{x0}}', '{{x3}}') + '$.\n\n' + TABLEAU_N1 + '\n\n'
             'Que peut-on dire de $f({{u}})$ et $f({{v}})$ ?\n\n'
             + choix(['$f({{u}}) < f({{v}})$', '$f({{u}}) > f({{v}})$',
                      'On ne peut pas savoir avec ce tableau.']))
HINT_N1 = ('Regarde d\'abord si ${{u}}$ et ${{v}}$ sont dans un même intervalle où $f$ garde le '
           'même sens de variation. Sinon, encadre $f({{u}})$ et $f({{v}})$ avec les valeurs '
           'du tableau.')
# Longueurs g = x1 − x0 et h = x3 − x2 de 4 ou 5 : u = x0 + d1 et v = x2 + d2 (d1, d2 de 1 à 3)
# sont toujours strictement dans leurs intervalles (3 positions chacun).
X_N1 = [var('x0', '-9..-7'), var('g', '4..5'), var('x1', 'eval:x0+g'), var('x2', '2..3'),
        var('h', '4..5'), var('x3', 'eval:x2+h'), var('k', '0..1'), var('sg', 'eval:2*k-1')]


def valeurs(plages):
    vs = []
    for i, p in enumerate(plages):
        vs += [var('b' + str(i), p), var('y' + str(i), 'eval:sg*b' + str(i))]
    return vs


def n1_vars(plages, u, v):
    return X_N1 + valeurs(plages) + [var('d', '1..2'), var('d1', '1..3'), var('d2', '1..3'),
                                     var('u', u), var('v', v)]


def n1_spec_vars(x0, g, x2, h, k, b, d, d1, d2, u, v):
    sg = 2 * k - 1
    r = {'x0': x0, 'g': g, 'x1': x0 + g, 'x2': x2, 'h': h, 'x3': x2 + h, 'k': k, 'sg': sg}
    for i in range(4):
        r['b' + str(i)] = b[i]
        r['y' + str(i)] = sg * b[i]
    r.update({'d': d, 'd1': d1, 'd2': d2, 'u': u, 'v': v})
    return r


CONCL_UV = si('sg==1', '$' + couleur('f({{u}}) > f({{v}})') + '$',
              '$' + couleur('f({{u}}) < f({{v}})') + '$')

n1, n1s = [], []

# --- V0 : u et v dans le même intervalle de monotonie, [x1 ; x2]
n1.append(variation(
    ENONCE_N1,
    n1_vars(['-3..0', '4..7', '-7..-4', '1..3'], 'eval:x1+d', 'eval:x2-1'),
    [case('{{eval:(1+sg)/2}}')],
    ['${{u}}$ et ${{v}}$ sont tous les deux dans $' + intervalle('{{x1}}', '{{x2}}') + '$, où $f$ '
     'est ' + si('sg==1', 'décroissante', 'croissante') + ' : on peut conclure.',
     si('sg==1', 'Une fonction décroissante renverse l\'ordre', 'Une fonction croissante garde '
        'l\'ordre') + ' : ${{u}} < {{v}}$ donne ' + CONCL_UV + '.'],
    HINT_N1))
for (x0, g, x2, h), k, b, d in [((-7, 4, 3, 4), 1, (-2, 5, -5, 2), 1),
                                ((-7, 5, 2, 4), 0, (0, 6, -4, 3), 2)]:
    v = n1_spec_vars(x0, g, x2, h, k, b, d, 1, 1, x0 + g + d, x2 - 1)
    bon = (1 + (2 * k - 1)) // 2
    n1s += [
        spec('Même intervalle, ' + ('décroissante' if k else 'croissante') + ' : choix '
             + str(bon), 0, v, 'correct', [str(bon)]),
        spec('Erreur : comparer x au lieu des images', 0, v, 'incorrect', [str(1 - bon)]),
        spec('Erreur : on ne peut pas savoir', 0, v, 'incorrect', ['2']),
    ]

# --- V1 : deux intervalles différents, encadrements disjoints : max(y2, y3) < y0 (sg = 1)
ENCADRE_U = si('sg==1', '${{y0}} < f({{u}}) < {{y1}}$', '${{y1}} < f({{u}}) < {{y0}}$')
ENCADRE_V = si('sg==1', '${{y2}} < f({{v}}) < {{y3}}$', '${{y3}} < f({{v}}) < {{y2}}$')
n1.append(variation(
    ENONCE_N1,
    n1_vars(['6..8', '10..12', '-4..-2', '1..4'], 'eval:x0+d1', 'eval:x2+d2'),
    [case('{{eval:(1+sg)/2}}')],
    ['${{u}}$ est dans $' + intervalle('{{x0}}', '{{x1}}') + '$ et ${{v}}$ dans $'
     + intervalle('{{x2}}', '{{x3}}') + '$ : deux intervalles différents, le sens de variation '
     'seul ne permet pas de comparer. On encadre chaque image avec le tableau.',
     'Sur $' + intervalle('{{x0}}', '{{x1}}') + '$, $f$ va de ${{y0}}$ à ${{y1}}$ : '
     + ENCADRE_U + '. Sur $' + intervalle('{{x2}}', '{{x3}}') + '$, $f$ va de ${{y2}}$ à '
     '${{y3}}$ : ' + ENCADRE_V + '.',
     'Les deux encadrements ne se chevauchent pas : toutes les valeurs de $f$ sur $'
     + intervalle('{{x0}}', '{{x1}}') + '$ sont ' + si('sg==1', 'au-dessus de', 'en dessous de')
     + ' celles de $f$ sur $' + intervalle('{{x2}}', '{{x3}}') + '$, donc ' + CONCL_UV + '.'],
    HINT_N1))
for (x0, g, x2, h), k, b, d1, d2 in [((-7, 4, 3, 4), 1, (7, 11, -3, 2), 2, 3),
                                     ((-8, 5, 2, 5), 0, (6, 10, -2, 4), 3, 1)]:
    v = n1_spec_vars(x0, g, x2, h, k, b, 1, d1, d2, x0 + d1, x2 + d2)
    bon = (1 + (2 * k - 1)) // 2
    n1s += [
        spec('Intervalles différents, encadrements disjoints : choix ' + str(bon), 1, v,
             'correct', [str(bon)]),
        spec('Erreur : on ne peut pas savoir (les encadrements sont disjoints)', 1, v,
             'incorrect', ['2']),
        spec('Erreur : comparer x au lieu des images', 1, v, 'incorrect', [str(1 - bon)]),
    ]

# --- V2 : deux intervalles différents, encadrements chevauchants : y0 < y3 et y2 < y1 (sg = 1)
n1.append(variation(
    ENONCE_N1,
    n1_vars(['0..2', '6..8', '-4..-2', '3..5'], 'eval:x0+d1', 'eval:x2+d2'),
    [case('2')],
    ['${{u}}$ est dans $' + intervalle('{{x0}}', '{{x1}}') + '$ et ${{v}}$ dans $'
     + intervalle('{{x2}}', '{{x3}}') + '$ : deux intervalles différents, le sens de variation '
     'seul ne permet pas de comparer. On encadre chaque image avec le tableau.',
     'Sur $' + intervalle('{{x0}}', '{{x1}}') + '$, $f$ va de ${{y0}}$ à ${{y1}}$ : '
     + ENCADRE_U + '. Sur $' + intervalle('{{x2}}', '{{x3}}') + '$, $f$ va de ${{y2}}$ à '
     '${{y3}}$ : ' + ENCADRE_V + '.',
     'Les deux encadrements se chevauchent : $f({{u}})$ peut être plus grand ou plus petit que '
     '$f({{v}})$. ' + '$' + couleur('\\text{On ne peut pas savoir}') + '$ avec ce tableau.'],
    HINT_N1))
for (x0, g, x2, h), k, b, d1, d2 in [((-7, 4, 3, 4), 1, (1, 7, -3, 4), 1, 2),
                                     ((-9, 5, 2, 4), 0, (2, 6, -4, 3), 3, 3)]:
    v = n1_spec_vars(x0, g, x2, h, k, b, 1, d1, d2, x0 + d1, x2 + d2)
    n1s += [
        spec('Encadrements chevauchants : on ne peut pas savoir', 2, v, 'correct', ['2']),
        spec('Erreur : comparer x au lieu des images', 2, v, 'incorrect', ['0']),
        spec('Erreur : conclure sans pouvoir', 2, v, 'incorrect', ['1']),
    ]

N1 = modele(
    'Comparer des images avec un tableau de variations',
    'Comparer f(u) et f(v) à l\'aide d\'un tableau de variations : même intervalle de '
    'monotonie, deux intervalles aux encadrements disjoints, ou chevauchants (« on ne peut pas '
    'savoir ») ; pièges : comparer u et v au lieu de leurs images, conclure sans pouvoir',
    7, 60, n1, n1s, {'noeud': GENERALITES + ' > variations', 'point': '2-473'})


# =============================================================================================
# N2 — 2-355 : encadrer x² quand x est encadré.
# =============================================================================================

M_PAS_AU_CARRE = 'Tu as recopié la borne : il faut l\'élever au carré.'
M_DOUBLE = 'Tu as multiplié par $2$ : le carré de ${{a}}$ est ${{a}} \\times {{a}}$.'
M_ORDRE_GARDE = ('Sur les nombres négatifs, la fonction carré est décroissante : elle renverse '
                 'l\'ordre.')
M_CARRE_NEGATIF = 'Un carré n\'est jamais négatif : $(-{{q}})^2 = {{q2}}$.'
M_CARRE_NEGATIF_P = 'Un carré n\'est jamais négatif : $(-{{p}})^2 = {{p2}}$.'
M_ZERO = ('$x$ peut valoir $0$, entre ${{a}}$ et ${{b}}$ : le plus petit carré possible est '
          '$0$.')
M_BORNE_DROITE = ('Compare les carrés des deux bornes : le plus grand n\'est pas forcément celui '
                  'de la borne de droite.')

n2, n2s = [], []

# --- V0 : 0 < a < b ⩽ 9
n2.append(variation(
    'Soit $x$ un nombre réel tel que ${{a}} < x < {{b}}$.\n\nComplète l\'encadrement :\n\n'
    '$? < x^2 < ?$',
    [var('a', '1..6'), var('dd', '1..3'), var('b', 'eval:a+dd'), var('a2', 'eval:a^2'),
     var('b2', 'eval:b^2')],
    [case('{{a2}}', [erreur('{{a}}', M_PAS_AU_CARRE, 'Borne non mise au carré'),
                     erreur('{{eval:2*a}}', M_DOUBLE, 'Carré pris pour le double')]),
     case('{{b2}}', [erreur('{{b}}', M_PAS_AU_CARRE, 'Borne non mise au carré'),
                     erreur('{{eval:2*b}}',
                            'Tu as multiplié par $2$ : le carré de ${{b}}$ est '
                            '${{b}} \\times {{b}}$.', 'Carré pris pour le double')])],
    ['${{a}}$ et ${{b}}$ sont positifs. La fonction carré est '
     + '$' + couleur('\\text{croissante}') + '$ sur $\\left[0\\,;+\\infty\\right[$ : elle garde '
     'l\'ordre.',
     'De ${{a}} < x < {{b}}$, on déduit ${{a}}^2 < x^2 < {{b}}^2$, soit $'
     + couleur('{{a2}}') + ' < x^2 < ' + couleur('{{b2}}') + '$.'],
    'Sur quel intervalle la fonction carré est-elle croissante ? Les deux bornes y sont-elles ?'))
v = {'a': 3, 'dd': 2, 'b': 5, 'a2': 9, 'b2': 25}
n2s += [
    spec('3 < x < 5 : 9 < x² < 25', 0, v, 'correct', ['9', '25']),
    spec('Erreur : bornes recopiées', 0, v, 'incorrect', ['3', '25'], M_PAS_AU_CARRE),
    spec('Erreur : double au lieu du carré', 0, v, 'incorrect', ['6', '25'], M_DOUBLE),
    spec('Erreur : bornes recopiées (droite)', 0, v, 'incorrect', ['9', '5'], M_PAS_AU_CARRE),
    spec('Erreur : double (droite)', 0, v, 'incorrect', ['9', '10'],
         'Tu as multiplié par $2$ : le carré de ${{b}}$ est ${{b}} \\times {{b}}$.'),
]

# --- V1 : a < b < 0, a = −q, b = −p, 0 < p < q
n2.append(variation(
    'Soit $x$ un nombre réel tel que $-{{q}} < x < -{{p}}$.\n\nComplète l\'encadrement :\n\n'
    '$? < x^2 < ?$',
    [var('p', '1..6'), var('dd', '1..3'), var('q', 'eval:p+dd'), var('p2', 'eval:p^2'),
     var('q2', 'eval:q^2')],
    [case('{{p2}}', [erreur('{{q2}}', M_ORDRE_GARDE, 'Ordre gardé pour des négatifs'),
                     erreur('{{eval:-q2}}', M_CARRE_NEGATIF, 'Carré négatif')]),
     case('{{q2}}', [erreur('{{p2}}', M_ORDRE_GARDE, 'Ordre gardé pour des négatifs'),
                     erreur('{{eval:-p2}}', M_CARRE_NEGATIF_P, 'Carré négatif')])],
    ['$-{{q}}$ et $-{{p}}$ sont négatifs. La fonction carré est '
     + '$' + couleur('\\text{décroissante}') + '$ sur $\\left]-\\infty\\,;0\\right]$ : elle '
     'renverse l\'ordre.',
     'De $-{{q}} < x < -{{p}}$, on déduit $(-{{p}})^2 < x^2 < (-{{q}})^2$, soit $'
     + couleur('{{p2}}') + ' < x^2 < ' + couleur('{{q2}}') + '$.'],
    'Les deux bornes sont négatives : que fait la fonction carré à l\'ordre de deux nombres '
    'négatifs ?'))
v = {'p': 2, 'dd': 3, 'q': 5, 'p2': 4, 'q2': 25}
n2s += [
    spec('−5 < x < −2 : 4 < x² < 25', 1, v, 'correct', ['4', '25']),
    spec('Erreur : ordre gardé (25 < x² < 4)', 1, v, 'incorrect', ['25', '4'], M_ORDRE_GARDE),
    spec('Erreur : carré négatif (gauche)', 1, v, 'incorrect', ['-25', '25'], M_CARRE_NEGATIF),
    spec('Erreur : carré négatif (droite)', 1, v, 'incorrect', ['4', '-4'], M_CARRE_NEGATIF_P),
]

# --- V2 : a < 0 < b, a = −p ; |a| ≠ |b|
n2.append(variation(
    'Soit $x$ un nombre réel tel que $-{{p}} < x < {{b}}$.\n\nComplète l\'encadrement :\n\n'
    '$? \\leqslant x^2 < ?$',
    [var('p', '1..6'), var('b', '1..6'), var('p2', 'eval:p^2'), var('b2', 'eval:b^2'),
     var('mx', 'eval:max(p2,b2)'), var('mn', 'eval:min(p2,b2)')],
    [case('0', [erreur('{{mn}}', M_ZERO.replace('{{a}}', '-{{p}}'), '0 oublié'),
                erreur('{{eval:-p2}}', 'Un carré n\'est jamais négatif : $(-{{p}})^2 = {{p2}}$.',
                       'Carré négatif')]),
     case('{{mx}}', [erreur('{{b2}}', M_BORNE_DROITE, 'Carré de la borne de droite')])],
    ['$x$ peut être négatif, nul ou positif : l\'intervalle contient $0$, où la fonction carré '
     'change de sens de variation.',
     'Sur $\\left]-{{p}}\\,;0\\right]$, $x^2$ va de ${{p2}}$ (exclu) à $0$ ; sur '
     '$\\left[0\\,;{{b}}\\right[$, de $0$ à ${{b2}}$ (exclu).',
     'Le plus petit carré est $0$, atteint en $x = 0$ ; le plus grand est approché du côté de la '
     'borne la plus éloignée de $0$ : $' + couleur('0') + ' \\leqslant x^2 < ' + couleur('{{mx}}')
     + '$.'],
    'L\'intervalle contient $0$ : la fonction carré n\'a pas le même sens de variation des deux '
    'côtés. Quel est le plus petit carré possible ?',
    ['p != b']))
v = {'p': 2, 'b': 5, 'p2': 4, 'b2': 25, 'mx': 25, 'mn': 4}
n2s += [
    spec('−2 < x < 5 : 0 ⩽ x² < 25', 2, v, 'correct', ['0', '25']),
    spec('Erreur : 4 < x² < 25 (0 oublié)', 2, v, 'incorrect', ['4', '25'],
         M_ZERO.replace('{{a}}', '-{{p}}')),
    spec('Erreur : carré négatif', 2, v, 'incorrect', ['-4', '25'],
         'Un carré n\'est jamais négatif : $(-{{p}})^2 = {{p2}}$.'),
]
v = {'p': 6, 'b': 3, 'p2': 36, 'b2': 9, 'mx': 36, 'mn': 9}
n2s += [
    spec('−6 < x < 3 : 0 ⩽ x² < 36', 2, v, 'correct', ['0', '36']),
    spec('Erreur : carré de la borne de droite', 2, v, 'incorrect', ['0', '9'], M_BORNE_DROITE),
]

N2 = modele(
    'Encadrer le carré d\'un nombre',
    'Déduire un encadrement de x² d\'un encadrement de x : bornes positives, négatives, ou de '
    'part et d\'autre de 0 ; pièges : ordre gardé pour des négatifs, 0 oublié quand l\'intervalle '
    'le contient, bornes non mises au carré',
    3, 60, n2, n2s, {'noeud': 'Fonctions > Fonction carré > variations', 'point': '2-355'})


# =============================================================================================
# N3 — 2-495 : modéliser une situation par une fonction affine.
# =============================================================================================
# Trois cases : f(x) (expression), une image dans le contexte, un antécédent entier.

def n3_variation(intro, quest_image, quest_antecedent, unite_x, p_latex, fixe_latex,
                 variables, p_eval, fixe, n, total, antecedent, steps, hint):
    """p_eval : coefficient de x (expression eval), fixe : partie fixe (variable)."""
    stmt = (intro + '\n\n1. Exprime $f(x)$ en fonction de $x$.\n\n$f(x)=?$\n\n2. '
            + quest_image + '\n\n$f({{' + n + '}})=?$\n\n3. ' + quest_antecedent
            + '\n\n$x=?$')
    blanks = [
        # Écriture décimale du coefficient, comme dans l'énoncé (sinon 0,25x + 40 est bad_form)
        case('{{eval:' + p_eval + ';d}}x+{{' + fixe + '}}', [
            erreur('{{eval:' + fixe + '*x+' + p_eval + '}}',
                   'Tu as inversé les deux montants : c\'est le prix ' + unite_x
                   + ' qui est multiplié par $x$.', 'Fixe et prix unitaire inversés'),
            erreur('{{eval:' + p_eval + '*x}}',
                   'Tu as oublié la partie fixe, payée une seule fois.', 'Partie fixe oubliée'),
            erreur('{{eval:(' + p_eval + '+' + fixe + ')*x}}',
                   'La partie fixe ne se paie qu\'une fois : elle n\'est pas multipliée par $x$.',
                   'Partie fixe multipliée par x')]),
        # Attendue en écriture décimale (101,5 et non 203/2 affiché à l'élève)
        case('{{eval:' + p_eval + '*' + n + '+' + fixe + ';d}}', [
            erreur('{{eval:' + p_eval + '*' + n + '}}',
                   'Tu as oublié la partie fixe, payée une seule fois.', 'Partie fixe oubliée'),
            erreur('{{eval:' + fixe + '*' + n + '+' + p_eval + '}}',
                   'Tu as inversé les deux montants : c\'est le prix ' + unite_x
                   + ' qui est multiplié.', 'Fixe et prix unitaire inversés'),
            erreur('{{eval:(' + p_eval + '+' + fixe + ')*' + n + '}}',
                   'La partie fixe ne se paie qu\'une fois : elle n\'est pas multipliée.',
                   'Partie fixe multipliée')]),
        case('{{' + antecedent + '}}', [
            erreur('{{eval:' + total + '/(' + p_eval + ')}}',
                   'Tu as oublié de retirer d\'abord la partie fixe du montant payé.',
                   'Partie fixe non retirée'),
            erreur('{{eval:(' + total + '+' + fixe + ')/(' + p_eval + ')}}',
                   'Il faut retirer la partie fixe du montant, pas l\'ajouter.',
                   'Partie fixe ajoutée'),
            erreur('{{eval:' + p_eval + '*' + total + '+' + fixe + '}}',
                   'Tu as calculé l\'image du montant : on cherche $x$ tel que $f\\left( x \\right)$ soit égal '
                   'au montant payé.', 'Image au lieu de l\'antécédent')]),
    ]
    return variation(stmt, [X] + variables, blanks, steps, hint)


HINT_N3 = ('Le montant payé est une partie fixe, payée une seule fois, plus un prix qui se '
           'répète pour chaque {quoi}. Pour la question 3, résous l\'équation $f(x) = $ montant '
           'payé.')

n3, n3s = [], []

# --- V0 : salle de sport. Abonnement A € par mois, s € la séance.
M_INV = 'Tu as inversé les deux montants : c\'est le prix de la séance qui est multiplié par $x$.'
n3.append(n3_variation(
    'Une salle de sport propose un abonnement de ${{A}}~\\unit{€}$ par mois, plus '
    '${{s}}~\\unit{€}$ par séance. On note $f(x)$ le prix payé en un mois, en euros, pour '
    '$x$ séances.',
    'Combien paie-t-on pour ${{n}}$ séances dans le mois ?',
    'Ce mois-ci, Léa a payé ${{B}}~\\unit{€}$. Combien de séances a-t-elle faites ?',
    'de la séance', '{{s}}', '{{A}}',
    [var('A', '15..30'), var('s', '2..6'), var('n', '4..12'), var('kk', '6..20'),
     var('B', 'eval:A+s*kk')],
    's', 'A', 'n', 'B', 'kk',
    ['Chaque séance coûte ${{s}}~\\unit{€}$ : $x$ séances coûtent ${{s}}x$ euros ; on ajoute '
     'l\'abonnement, payé une fois : $f(x) = ' + couleur('{{s}}x + {{A}}') + '$.',
     '$f({{n}}) = {{s}} \\times {{n}} + {{A}} = ' + couleur('{{eval:s*n+A}}') + '$ : '
     '${{n}}$ séances coûtent ${{eval:s*n+A}}~\\unit{€}$.',
     'On résout $f(x) = {{B}}$ : ${{s}}x + {{A}} = {{B}}$, donc ${{s}}x = {{eval:B-A}}$ et '
     '$x = \\dfrac{ {{eval:B-A}} }{ {{s}} } = ' + couleur('{{kk}}') + '$ séances.'],
    HINT_N3.format(quoi='séance')))
n3[-1]['blanks'][0]['expectedErrors'][0]['message'] = M_INV
n3[-1]['blanks'][1]['expectedErrors'][1]['message'] = (
    'Tu as inversé les deux montants : c\'est le prix de la séance qui est multiplié.')
v = {'A': 20, 's': 4, 'n': 8, 'kk': 12, 'B': 68}
n3s += [
    spec('Salle : 4x + 20, 52, 12 séances', 0, v, 'correct', ['4x+20', '52', '12']),
    spec('Salle : 20 + 4x écrit à l\'envers', 0, v, 'correct', ['20+4x', '52', '12']),
    spec('Salle : image laissée en calcul (4 × 8 + 20)', 0, v, 'bad_form',
         ['4x+20', '4\\times8+20', '12'], violations=['form']),
    spec('Erreur : montants inversés', 0, v, 'incorrect', ['20x+4', '52', '12'], M_INV),
    spec('Erreur : abonnement oublié', 0, v, 'incorrect', ['4x', '52', '12'],
         'Tu as oublié la partie fixe, payée une seule fois.'),
    spec('Erreur : abonnement multiplié', 0, v, 'incorrect', ['24x', '52', '12'],
         'La partie fixe ne se paie qu\'une fois : elle n\'est pas multipliée par $x$.'),
    spec('Erreur : image sans abonnement', 0, v, 'incorrect', ['4x+20', '32', '12'],
         'Tu as oublié la partie fixe, payée une seule fois.'),
    spec('Erreur : image montants inversés', 0, v, 'incorrect', ['4x+20', '164', '12'],
         'Tu as inversé les deux montants : c\'est le prix de la séance qui est multiplié.'),
    spec('Erreur : image abonnement multiplié', 0, v, 'incorrect', ['4x+20', '192', '12'],
         'La partie fixe ne se paie qu\'une fois : elle n\'est pas multipliée.'),
    spec('Erreur : 68 / 4 sans retirer l\'abonnement', 0, v, 'incorrect', ['4x+20', '52', '17'],
         'Tu as oublié de retirer d\'abord la partie fixe du montant payé.'),
    spec('Erreur : (68 + 20) / 4', 0, v, 'incorrect', ['4x+20', '52', '22'],
         'Il faut retirer la partie fixe du montant, pas l\'ajouter.'),
    spec('Erreur : f(68) au lieu de l\'antécédent', 0, v, 'incorrect', ['4x+20', '52', '292'],
         'Tu as calculé l\'image du montant : on cherche $x$ tel que $f\\left( x \\right)$ soit égal au montant '
         'payé.'),
]

# --- V1 : location d'une voiture. Forfait F €, pc centimes par km (0,15 à 0,45 €).
n3.append(n3_variation(
    'Une agence loue une voiture pour une journée : un forfait de ${{F}}~\\unit{€}$, plus '
    '${{eval:(pc/100)[€]}}$ par kilomètre parcouru. On note $f(x)$ le prix payé, en euros, '
    'pour $x$ kilomètres.',
    'Combien paie-t-on pour ${{n}}$ km ?',
    'Hugo a payé ${{eval:(T)[€]}}$ pour sa journée. Combien de kilomètres a-t-il parcourus ?',
    'du kilomètre', '{{eval:pc/100}}', '{{F}}',
    [var('F', '35..60'), var('j', '0..3'), var('pc', 'eval:10*j+15'), var('q', '5..25'),
     var('n', 'eval:10*q'), var('m', '8..30'), var('km', 'eval:10*m'),
     var('T', 'eval:F+pc*km/100')],
    'pc/100', 'F', 'n', 'T', 'km',
    ['Chaque kilomètre coûte ${{eval:(pc/100)[€]}}$ : $x$ kilomètres coûtent '
     '${{eval:pc/100;d}}x$ euros ; on ajoute le forfait, payé une fois : $f(x) = '
     + couleur('{{eval:pc/100;d}}x + {{F}}') + '$.',
     '$f({{n}}) = {{eval:pc/100;d}} \\times {{n}} + {{F}} = '
     + couleur('{{eval:pc*n/100+F;d}}') + '$ : ${{n}}$ km coûtent '
     '${{eval:(pc*n/100+F)[€]}}$.',
     'On résout $f(x) = {{eval:T;d}}$ : ${{eval:pc/100;d}}x + {{F}} = {{eval:T;d}}$, donc '
     '${{eval:pc/100;d}}x = {{eval:T-F;d}}$ et $x = \\dfrac{ {{eval:T-F;d}} }{ {{eval:pc/100;d}} } '
     '= ' + couleur('{{km}}') + '$ km.'],
    HINT_N3.format(quoi='kilomètre')))
v = {'F': 40, 'j': 1, 'pc': 25, 'q': 12, 'n': 120, 'm': 20, 'km': 200, 'T': 90}
n3s += [
    spec('Location : 0,25x + 40, 70, 200 km', 1, v, 'correct', ['0,25x+40', '70', '200']),
    spec('Location : 40 + 0,25x écrit à l\'envers', 1, v, 'correct', ['40+0,25x', '70', '200']),
    spec('Location : image laissée en calcul (0,25 × 120 + 40)', 1, v, 'bad_form',
         ['0,25x+40', '0,25\\times120+40', '200'], violations=['form']),
    spec('Erreur : montants inversés', 1, v, 'incorrect', ['40x+0,25', '70', '200'],
         'Tu as inversé les deux montants : c\'est le prix du kilomètre qui est multiplié par $x$.'),
    spec('Erreur : forfait oublié', 1, v, 'incorrect', ['0,25x', '70', '200'],
         'Tu as oublié la partie fixe, payée une seule fois.'),
    spec('Erreur : forfait multiplié', 1, v, 'incorrect', ['40,25x', '70', '200'],
         'La partie fixe ne se paie qu\'une fois : elle n\'est pas multipliée par $x$.'),
    spec('Erreur : image sans forfait', 1, v, 'incorrect', ['0,25x+40', '30', '200'],
         'Tu as oublié la partie fixe, payée une seule fois.'),
    spec('Erreur : 90 / 0,25 sans retirer le forfait', 1, v, 'incorrect',
         ['0,25x+40', '70', '360'],
         'Tu as oublié de retirer d\'abord la partie fixe du montant payé.'),
    spec('Erreur : (90 + 40) / 0,25', 1, v, 'incorrect', ['0,25x+40', '70', '520'],
         'Il faut retirer la partie fixe du montant, pas l\'ajouter.'),
    spec('Erreur : f(90)', 1, v, 'incorrect', ['0,25x+40', '70', '62,5'],
         'Tu as calculé l\'image du montant : on cherche $x$ tel que $f\\left( x \\right)$ soit égal au montant '
         'payé.'),
]

# --- V2 : facture d'eau. Abonnement annuel A €, pt dixièmes d'euro par m³ (3,50 à 4,50 €).
n3.append(n3_variation(
    'Une facture d\'eau annuelle comprend un abonnement de ${{A}}~\\unit{€}$, plus '
    '${{eval:(pt/10)[€]}}$ par mètre cube consommé. On note $f(x)$ le montant de la facture, en '
    'euros, pour $x$ mètres cubes.',
    'Quel est le montant de la facture pour ${{n}}~\\unit{m^3}$ ?',
    'La famille Martin a reçu une facture de ${{eval:(T)[€]}}$. Combien de mètres cubes a-t-elle '
    'consommés ?',
    'du mètre cube', '{{eval:pt/10}}', '{{A}}',
    [var('A', '40..80'), var('pt', '35..45'), var('n', '60..120'), var('vol', '50..150'),
     var('T', 'eval:A+pt*vol/10')],
    'pt/10', 'A', 'n', 'T', 'vol',
    ['Chaque mètre cube coûte ${{eval:(pt/10)[€]}}$ : $x$ mètres cubes coûtent '
     '${{eval:pt/10;d}}x$ euros ; on ajoute l\'abonnement, payé une fois : $f(x) = '
     + couleur('{{eval:pt/10;d}}x + {{A}}') + '$.',
     '$f({{n}}) = {{eval:pt/10;d}} \\times {{n}} + {{A}} = '
     + couleur('{{eval:pt*n/10+A;d}}') + '$ : la facture est de '
     '${{eval:(pt*n/10+A)[€]}}$.',
     'On résout $f(x) = {{eval:T;d}}$ : ${{eval:pt/10;d}}x + {{A}} = {{eval:T;d}}$, donc '
     '${{eval:pt/10;d}}x = {{eval:T-A;d}}$ et $x = \\dfrac{ {{eval:T-A;d}} }{ {{eval:pt/10;d}} } '
     '= ' + couleur('{{vol}}') + '$ m³.'],
    HINT_N3.format(quoi='mètre cube')))
v = {'A': 50, 'pt': 40, 'n': 80, 'vol': 100, 'T': 450}
n3s += [
    spec('Eau : 4x + 50, 370, 100 m³', 2, v, 'correct', ['4x+50', '370', '100']),
    spec('Erreur : montants inversés', 2, v, 'incorrect', ['50x+4', '370', '100'],
         'Tu as inversé les deux montants : c\'est le prix du mètre cube qui est multiplié par '
         '$x$.'),
    spec('Erreur : 450 / 4', 2, v, 'incorrect', ['4x+50', '370', '112,5'],
         'Tu as oublié de retirer d\'abord la partie fixe du montant payé.'),
    spec('Erreur : image sans abonnement', 2, v, 'incorrect', ['4x+50', '320', '100'],
         'Tu as oublié la partie fixe, payée une seule fois.'),
]
v = {'A': 62, 'pt': 37, 'n': 90, 'vol': 80, 'T': 358}
n3s += [
    spec('Eau : 3,7x + 62, 395, 80 m³', 2, v, 'correct', ['3,7x+62', '395', '80']),
    spec('Eau : 62 + 3,7x écrit à l\'envers', 2, v, 'correct', ['62+3,7x', '395', '80']),
    spec('Erreur : (358 + 62) / 3,7', 2, v, 'incorrect', ['3,7x+62', '395', '\\frac{4200}{37}'],
         'Il faut retirer la partie fixe du montant, pas l\'ajouter.'),
]

# Tirages à image et montant décimaux (vus en base locale) : 101,5 / 101,50 justes en forme
# stricte (attendue écrite en décimal ; 203/2 est alors bad_form, comme x/4 pour un montant), erreurs prévues déclenchées sur des valeurs décimales.
M_SANS_FIXE = 'Tu as oublié la partie fixe, payée une seule fois.'
M_NON_RETIREE = 'Tu as oublié de retirer d\'abord la partie fixe du montant payé.'
M_AJOUTEE = 'Il faut retirer la partie fixe du montant, pas l\'ajouter.'
M_IMAGE = ('Tu as calculé l\'image du montant : on cherche $x$ tel que $f\\left( x \\right)$ soit '
           'égal au montant payé.')
M_MULT = 'La partie fixe ne se paie qu\'une fois : elle n\'est pas multipliée.'
# Location : F = 42, 0,35 €/km, f(170) = 101,5 ; Hugo paie 87,50 € pour 130 km
v = {'F': 42, 'j': 2, 'pc': 35, 'q': 17, 'n': 170, 'm': 13, 'km': 130, 'T': '\\frac{175}{2}'}
E = ['0,35x+42']
n3s += [
    spec('Location : f(170) = 101,5', 1, v, 'correct', E + ['101,5', '130']),
    spec('Location : f(170) = 101,50', 1, v, 'correct', E + ['101,50', '130']),
    spec('Location : f(170) = 203/2, fraction refusée (montant en euros)', 1, v, 'bad_form', E + ['\\frac{203}{2}', '130'], violations=['form']),
    spec('Erreur décimale : image sans forfait (59,5)', 1, v, 'incorrect', E + ['59,5', '130'],
         M_SANS_FIXE),
    spec('Erreur décimale : image forfait multiplié (7199,5)', 1, v, 'incorrect',
         E + ['7199,5', '130'], M_MULT),
    spec('Erreur décimale : 87,5 / 0,35 (250)', 1, v, 'incorrect', E + ['101,5', '250'],
         M_NON_RETIREE),
    spec('Erreur décimale : (87,5 + 42) / 0,35 (370)', 1, v, 'incorrect', E + ['101,5', '370'],
         M_AJOUTEE),
    spec('Erreur décimale : f(87,5) = 72,625', 1, v, 'incorrect', E + ['101,5', '72,625'],
         M_IMAGE),
]
# Eau : A = 45, 4,40 €/m³, f(104) = 502,6 ; facture de 568,60 € pour 119 m³
v = {'A': 45, 'pt': 44, 'n': 104, 'vol': 119, 'T': '\\frac{2843}{5}'}
E = ['4,4x+45']
n3s += [
    spec('Eau : f(104) = 502,6', 2, v, 'correct', E + ['502,6', '119']),
    spec('Eau : f(104) = 502,60', 2, v, 'correct', E + ['502,60', '119']),
    spec('Eau : f(104) = 2513/5, fraction refusée (montant en euros)', 2, v, 'bad_form', E + ['\\frac{2513}{5}', '119'], violations=['form']),
    spec('Eau : 45 + 4,4x', 2, v, 'correct', ['45+4,4x', '502,6', '119']),
    spec('Erreur décimale : image sans abonnement (457,6)', 2, v, 'incorrect',
         E + ['457,6', '119'], M_SANS_FIXE),
    spec('Erreur décimale : image montants inversés (4684,4)', 2, v, 'incorrect',
         E + ['4684,4', '119'],
         'Tu as inversé les deux montants : c\'est le prix du mètre cube qui est multiplié.'),
    spec('Erreur décimale : 568,6 / 4,4', 2, v, 'incorrect', E + ['502,6', '\\frac{2843}{22}'],
         M_NON_RETIREE),
    spec('Erreur décimale : (568,6 + 45) / 4,4', 2, v, 'incorrect',
         E + ['502,6', '\\frac{1534}{11}'], M_AJOUTEE),
    spec('Erreur décimale : f(568,6) = 2546,84', 2, v, 'incorrect', E + ['502,6', '2546,84'],
         M_IMAGE),
]

N3 = modele(
    'Modéliser une situation par une fonction affine',
    'Écrire l\'expression d\'une fonction affine à partir d\'une situation (salle de sport, '
    'location de voiture, facture d\'eau), calculer une image et un antécédent dans le '
    'contexte ; pièges : partie fixe et prix unitaire inversés, partie fixe oubliée, image '
    'donnée pour l\'antécédent',
    5, 180, n3, n3s, {'noeud': GENERALITES + ' > images et antécédents', 'point': '2-495'},
    # Forme stricte par défaut (ADR 0013) : un calcul laissé dans la case image est bad_form ;
    # x/4 + 40 est refusé (montants en euros décimaux, attendu écrit 0,25x + 40).
    shared={'blankDefaults': {'acceptDecimal': True}},
    # Montants en euros : 101,50 s'écrit avec ses centimes ; la règle `zeros` le jugeait
    # « forme non optimale ». La contrainte `form` reste stricte.
    options={'constraints': {'zeros': 'off'}})


# =============================================================================================
# N4 — sans point : calculer f(n + 1), f(2n), f(n − k), développé et réduit.
# =============================================================================================

# Messages écrits sous leur forme réécrite (la résolution réécrit les formules).
M_FN_PLUS_1 = ('$f\\left( n + 1 \\right)$ n\'est pas $f\\left( n \\right) + 1$ : remplace $x$ par '
               '$\\left( n + 1 \\right)$, avec les parenthèses, puis développe.')
M_B_OUBLIE = 'Tu as oublié le terme constant ${{b}}$ de $f$.'
M_2FN = ('$f\\left( 2 n \\right)$ n\'est pas $2 f\\left( n \\right)$ : seul $x$ est remplacé par '
         '$2 n$, ${{b}}$ ne change pas.')
M_A_PLUS_2 = '${{a}} \\times 2n$ fait ${{a2}} n$ : on multiplie les nombres, on ne les ajoute pas.'
M_FN_MOINS_K = ('$f\\left( n - {{k}} \\right)$ n\'est pas $f\\left( n \\right) - {{k}}$ : '
                'remplace $x$ par $\\left( n - {{k}} \\right)$ puis développe.')
M_SIGNE = 'Attention au signe : ${{a}} \\times (-{{k}})$ fait ${{mak}}$.'

n4, n4s = [], []

# --- V0 : f(x) = ax + b
n4.append(variation(
    'Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x) = {{eval:a*x+b}}$, et $n$ un '
    'nombre réel. Exprime en fonction de $n$, sous forme développée et réduite :\n\n'
    '$f(n+1)=?$\n\n$f(2n)=?$\n\n$f(n-{{k}})=?$',
    [X, N, var('a', '2..7;±'), var('b', '1..9;±'), var('k', '2..5'), var('a2', 'eval:2*a'),
     var('mak', 'eval:-a*k')],
    [case('{{eval:a*n+a+b}}', [
        erreur('{{eval:a*n+b+1}}', M_FN_PLUS_1, 'f(n) + 1'),
        erreur('{{eval:a*n+a}}', M_B_OUBLIE, 'Terme constant oublié')]),
     case('{{eval:2*a*n+b}}', [
         erreur('{{eval:2*a*n+2*b}}', M_2FN, '2f(n)'),
         erreur('{{eval:(a+2)*n+b}}', M_A_PLUS_2, 'a × 2n pris pour (a + 2)n')]),
     case('{{eval:a*n-a*k+b}}', [
         erreur('{{eval:a*n+b-k}}', M_FN_MOINS_K, 'f(n) − k'),
         erreur('{{eval:a*n+a*k+b}}', M_SIGNE, 'Erreur de signe')])],
    ['On remplace $x$ par l\'expression, **entre parenthèses**, puis on développe et on réduit.',
     '$f(n+1) = {{a}}(n+1) {{b;+}} = {{eval:a*n+a}} {{b;+}} = ' + couleur('{{eval:a*n+a+b}}')
     + '$.',
     '$f(2n) = {{a}} \\times 2n {{b;+}} = ' + couleur('{{eval:2*a*n+b}}') + '$.',
     '$f(n-{{k}}) = {{a}}(n-{{k}}) {{b;+}} = {{eval:a*n-a*k}} {{b;+}} = '
     + couleur('{{eval:a*n-a*k+b}}') + '$.'],
    'Remplace chaque $x$ de l\'expression de $f$ par ce qui est entre les parenthèses, en le '
    'mettant lui-même entre parenthèses, puis développe.'))
v = {'a': 3, 'b': 5, 'k': 4, 'a2': 6, 'mak': -12}
n4s += [
    spec('f(x) = 3x + 5 : 3n + 8, 6n + 5, 3n − 7', 0, v, 'correct',
         ['3n+8', '6n+5', '3n-7']),
    spec('Ordre des termes libre', 0, v, 'correct', ['8+3n', '5+6n', '-7+3n']),
    spec('Non réduit : 3(n + 1) + 5', 0, v, 'bad_form', ['3(n+1)+5', '6n+5', '3n-7'],
         violations=['form']),
    spec('Erreur : f(n) + 1', 0, v, 'incorrect', ['3n+6', '6n+5', '3n-7'], M_FN_PLUS_1),
    spec('Erreur : b oublié', 0, v, 'incorrect', ['3n+3', '6n+5', '3n-7'], M_B_OUBLIE),
    spec('Erreur : 2f(n)', 0, v, 'incorrect', ['3n+8', '6n+10', '3n-7'], M_2FN),
    spec('Erreur : 3 × 2n = 5n', 0, v, 'incorrect', ['3n+8', '5n+5', '3n-7'], M_A_PLUS_2),
    spec('Erreur : f(n) − 4', 0, v, 'incorrect', ['3n+8', '6n+5', '3n+1'], M_FN_MOINS_K),
    spec('Erreur : signe', 0, v, 'incorrect', ['3n+8', '6n+5', '3n+17'], M_SIGNE),
]
v = {'a': -4, 'b': 7, 'k': 3, 'a2': -8, 'mak': 12}
n4s += [
    spec('f(x) = −4x + 7 : −4n + 3, −8n + 7, −4n + 19', 0, v, 'correct',
         ['-4n+3', '-8n+7', '-4n+19']),
    spec('Erreur : b oublié (−4n − 4)', 0, v, 'incorrect', ['-4n-4', '-8n+7', '-4n+19'],
         M_B_OUBLIE),
]

# --- V1 : f(x) = ax² + c
M_CARRE_SOMME = ('$\\left( n + 1 \\right)^2$ n\'est pas $n^2 + 1$ : $\\left( n + 1 \\right)^2 = '
                 'n^2 + 2 n + 1$.')
M_FN1_CARRE = M_FN_PLUS_1
M_A_TOUT = ('Le coefficient ${{a}}$ multiplie tout le carré $\\left( n + 1 \\right)^2$, pas '
            'seulement $n^2$.')
n4.append(variation(
    'Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x) = {{eval:a*x^2+c}}$, et $n$ un '
    'nombre réel. Exprime $f(n+1)$ en fonction de $n$, sous forme développée et réduite.\n\n'
    '$f(n+1)=?$',
    [X, N, var('a', '1..3;±'), var('c', '1..9;±')],
    [case('{{eval:a*n^2+2*a*n+a+c}}', [
        erreur('{{eval:a*n^2+a+c}}', M_CARRE_SOMME, '(n + 1)² = n² + 1'),
        erreur('{{eval:a*n^2+c+1}}', M_FN1_CARRE, 'f(n) + 1'),
        erreur('{{eval:a*n^2+2*n+1+c}}', M_A_TOUT, 'a ne multiplie que n²')])],
    ['On remplace $x$ par $(n+1)$ : $f(n+1) = {{a}}(n+1)^2 {{c;+}}$.',
     'On développe le carré : $(n+1)^2 = n^2 + 2n + 1$, donc $f(n+1) = {{a}}(n^2 + 2n + 1) '
     '{{c;+}}$.',
     'On distribue et on réduit : $f(n+1) = ' + couleur('{{eval:a*n^2+2*a*n+a+c}}') + '$.'],
    'Remplace $x$ par $(n+1)$, entre parenthèses, puis développe $(n+1)^2$ avec une identité '
    'remarquable.'))
v = {'a': 2, 'c': -3}
n4s += [
    spec('f(x) = 2x² − 3 : 2n² + 4n − 1', 1, v, 'correct', ['2n^2+4n-1']),
    spec('Non réduit : 2(n + 1)² − 3', 1, v, 'bad_form', ['2(n+1)^2-3'], violations=['form']),
    spec('Erreur : (n + 1)² = n² + 1', 1, v, 'incorrect', ['2n^2-1'], M_CARRE_SOMME),
    spec('Erreur : f(n) + 1', 1, v, 'incorrect', ['2n^2-2'], M_FN1_CARRE),
    spec('Erreur : a ne multiplie que n²', 1, v, 'incorrect', ['2n^2+2n-2'], M_A_TOUT),
]
v = {'a': -1, 'c': 5}
n4s += [spec('f(x) = −x² + 5 : −n² − 2n + 4', 1, v, 'correct', ['-n^2-2n+4'])]

N4 = modele(
    'Calculer f(n + 1)',
    'Exprimer f(n + 1), f(2n), f(n − k) en fonction de n, sous forme développée et réduite, '
    'pour f affine ou f(x) = ax² + c ; pièges : f(n) + 1 pour f(n + 1), (n + 1)² = n² + 1, '
    '2f(n) pour f(2n)',
    6, 90, n4, n4s, {'noeud': GENERALITES + ' > images et antécédents'},
    shared={'cleanCoefficients': True})


ecrire('n1-comparer-images-tableau-variations', N1)
ecrire('n2-encadrer-carre', N2)
ecrire('n3-modeliser-fonction-affine', N3)
ecrire('n4-calculer-f-n-plus-1', N4)
print('4 modèles écrits dans', DOSSIER)
