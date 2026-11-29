"""Ajoute les variations validées (fiches V9 à V17) à huit modèles publiés et à un brouillon,
exportés de prod (chantier idees-2de-fonctions, phase 0 validée par David le 2026-11-29).

- V9  → 39154ac5 « Extremums lus sur une courbe » : courbe du degré 3 sur [h − 2 ; h + 4], une bosse
  et un creux (extremums locaux) qui ne sont pas les extremums de f, atteints aux deux bords (s = 1 :
  maximum à droite ; s = −1 : à gauche). f(u) = s(u³ − 3u²)/2 + k, u = x − h : valeurs entières,
  écart de 8 entre chaque extremum local et le bord.
- V10 → e372112e « Maximum et minimum sur un intervalle » : encadrer f(x) sur [x1 ; x3], même
  tableau (↗↘↗ si s = 1, ↘↗↘ si s = −1).
- V11 → 4f887f53 « Comparer des images par le sens de variation » : affine à coefficient décimal ;
  3,142² et 3,14² (la fonction n'est pas nommée) ; carrés de deux fractions de même numérateur.
- V12 → 7c0ee046 « Déterminer le sens de variation d'une fonction affine » : tableau de variations
  à compléter sur [c ; d] (flèche + deux images). Erreurs prévues des deux images : images
  échangées, borne recopiée (les conditions `fd != c`, `fc != d` les gardent distinctes).
- V13 → 8725107f « Déterminer une fonction affine par deux images » : droite par A et B, pente p/q
  non entière (q de 2 à 4), b entier (x_A multiple de q, jamais 0 ni B sur l'axe des ordonnées :
  j ∈ {−2, 1}). La consigne demande des coefficients en fractions : le décimal (2 − 0,75x) est refusé
  par la comparaison de forme du modèle (`options.constraints.form`, strict par défaut), qu'on ne peut
  pas relâcher sans rougir la spec d'origine « −x − x + 3 : non réduite ».
- V14 → 9414e0a3 « Lire les coefficients sur l'expression » (3e) : ax + b + c ; (ax + b)/c.
- V15 → b213f446 « Représenter graphiquement une fonction affine » (3e) : f(x) = b ; pente p/3.
- V16 → brouillon 5eec6d7d « Relier une courbe à sa fonction de référence » : x², −x², |x|, 1/x,
  intrus −|x|.
- V17 → 1048e462 « La fonction inverse » : son tableau de variations à compléter (les deux flèches,
  double barre donnée ; quatre tableaux dans un choix étaient coupés à droite à l'écran) ; l'inverse
  d'un décimal. Une case flèche ne porte pas d'erreurs prévues (questions.md).

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation).
Seuls `variations` et `testSpecs` changent. Une case choix, un geste, une flèche de tableau ne
portent pas d'erreurs prévues : les erreurs typiques sont dans les specs (refusées).

Chaque erreur prévue de V9 s'applique à chaque tirage (conditions : jamais égale à la bonne réponse,
ni à une autre erreur prévue de la même case).

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit l'ajout sans le doubler.

Usage : python3 docs/wip/questions/idees-2de-fonctions-publies-b.py \
          scripts/questions/idees-2de-fonctions-publies scripts/questions/idees-2de-fonctions-neufs
"""
import json
import os
import sys

DOSSIER_PUBLIES = sys.argv[1]
DOSSIER_NEUFS = sys.argv[2]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
SECONDAIRE = '\\textcolor{{{color:primary.1}}}'

# id court → (dossier, variations d'origine, specs d'origine)
ORIGINE = {
    '39154ac5': (DOSSIER_PUBLIES, 2, 4),
    'e372112e': (DOSSIER_PUBLIES, 2, 5),
    '4f887f53': (DOSSIER_PUBLIES, 6, 9),
    '7c0ee046': (DOSSIER_PUBLIES, 8, 9),
    '8725107f': (DOSSIER_PUBLIES, 4, 19),
    '9414e0a3': (DOSSIER_PUBLIES, 6, 28),
    'b213f446': (DOSSIER_PUBLIES, 3, 12),
    '1048e462': (DOSSIER_PUBLIES, 3, 9),
    '5eec6d7d': (DOSSIER_NEUFS, 2, 7),
}


def spec(desc, vi, variables_, status, answers, message=None):
    attendu = {'status': status}
    if message is not None:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': attendu, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue, erreurs=None, **autres):
    c = {'expectedAnswer': attendue}
    c.update(autres)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def erreur(reponse, message, label):
    return {'answer': reponse, 'message': message, 'label': label}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables}
    if conditions:
        v['conditions'] = conditions
    if blanks is not None:
        v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def c1(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def c2(contenu):
    return SECONDAIRE + '{' + contenu + '}'


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(options, melanger=True):
    tete = [] if melanger else ['melanger: non']
    return bloc('choix', *tete, *['- ' + o for o in options])


def ajouter(court, variations, specs):
    dossier, nv, ns = ORIGINE[court]
    chemin = os.path.join(dossier, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    return nv


# Écriture de ax + b à coefficient entier (a = ±1 sans le 1)
def affine_entiere(a, b):
    return ('{{if:' + a + '==1|x|}}{{if:' + a + '==-1|-x|}}{{if:' + a + '*' + a + '>1|{{' + a + '}}x|}}'
            '{{' + b + ';+}}')


def frac_signee(p, q):
    """p/q écrit en \\dfrac, signe devant (p entier relatif, q > 0)."""
    return '{{if:' + p + '<0|-}}\\dfrac{ {{eval:abs(' + p + ')}} }{ ' + q + ' }'


# =============================================================================================
# V9 — 39154ac5 : une bosse et un creux qui ne sont pas les extremums (indice 2)
# =============================================================================================
# f(u) = s(u³ − 3u²)/2 + k, u = x − h, sur [h − 2 ; h + 4] : valeurs entières k − 10s, k, k − 2s, k + 8s
# en h − 2, h, h + 2, h + 4. Les deux extremums de f sont aux bords, la bosse et le creux sont
# locaux, à 8 unités des bords : l'erreur « extremum local » s'applique à chaque tirage.

COURBE_V9 = '({{s}})*((x-({{h}}))^3-3*(x-({{h}}))^2)/2+({{k}})'
MSG_V9_ABS = "Tu as donné une abscisse : on demande la valeur de $f$, une ordonnée."
MSG_V9_VAL = "Tu as donné la valeur de $f$ : on demande l'abscisse du point, lue sur l'axe horizontal."
MSG_V9_LOC_MAX = ("Ce point n'est le plus haut que de son voisinage : la courbe monte plus haut ailleurs. "
                  "Cherche le point le plus haut de toute la courbe, extrémités comprises.")
MSG_V9_LOC_MIN = ("Ce point n'est le plus bas que de son voisinage : la courbe descend plus bas ailleurs. "
                  "Cherche le point le plus bas de toute la courbe, extrémités comprises.")

V9 = variation(
    'La courbe ci-dessous représente une fonction $f$ définie sur '
    '$\\left[{{eval:(h)-2}}\\,;{{eval:(h)+4}}\\right]$.\n\n'
    + bloc('courbe',
           'x: {{eval:(h)-3}} ; {{eval:(h)+5}}',
           'y: {{eval:(vm)-1}} ; {{eval:(vM)+1}}',
           'grille: 1 ; 1',
           'f(x) = ' + COURBE_V9 + ' sur [{{eval:(h)-2}} ; {{eval:(h)+4}}]   bleu',
           'taille: grande',
           'description: Courbe tracée de {{eval:(h)-2}} à {{eval:(h)+4}} : elle part de '
           '({{eval:(h)-2}} ; {{eval:(k)-10*(s)}}), passe par {{if:s>0|une bosse|un creux}} en ({{h}} ; {{k}}), '
           'par {{if:s>0|un creux|une bosse}} en ({{eval:(h)+2}} ; {{eval:(k)-2*(s)}}) et finit en '
           '({{eval:(h)+4}} ; {{eval:(k)+8*(s)}}).')
    + '\n\nQuel est le maximum de $f$ ?\n\n$M=?$\n\nEn quelle valeur est-il atteint ?\n\n$x=?$\n\n'
    'Quel est le minimum de $f$ ?\n\n$m=?$\n\nEn quelle valeur est-il atteint ?\n\n$x=?$',
    [var('s', '1|-1'), var('j', '0..2'), var('k', 'eval:(s)*(j)'), var('h', '-2..1'),
     var('vM', 'eval:k+9-s'), var('aM', 'eval:h+1+3*s'),
     var('vm', 'eval:k-9-s'), var('am', 'eval:h+1-3*s'),
     var('lM', 'eval:k+1-s'), var('lMa', 'eval:h+1-s'),
     var('lm', 'eval:k-1-s'), var('lma', 'eval:h+1+s')],
    [case('{{vM}}', [erreur('{{aM}}', MSG_V9_ABS, 'Abscisse au lieu de la valeur'),
                     erreur('{{lM}}', MSG_V9_LOC_MAX, 'Maximum local pris pour le maximum')]),
     case('{{aM}}', [erreur('{{vM}}', MSG_V9_VAL, 'Valeur au lieu de l\'abscisse'),
                     erreur('{{lMa}}', MSG_V9_LOC_MAX, 'Abscisse du maximum local')]),
     case('{{vm}}', [erreur('{{am}}', MSG_V9_ABS, 'Abscisse au lieu de la valeur'),
                     erreur('{{lm}}', MSG_V9_LOC_MIN, 'Minimum local pris pour le minimum')]),
     case('{{am}}', [erreur('{{vm}}', MSG_V9_VAL, 'Valeur au lieu de l\'abscisse'),
                     erreur('{{lma}}', MSG_V9_LOC_MIN, 'Abscisse du minimum local')])],
    ["Le maximum est l'ordonnée du point **le plus haut de toute la courbe**, le minimum celle du point "
     "**le plus bas** ; on regarde aussi les extrémités.",
     'La bosse $({{lMa}}\\,;{{lM}})$ n\'est qu\'un maximum **local**, le creux $({{lma}}\\,;{{lm}})$ qu\'un '
     'minimum **local** : la courbe va plus haut et plus bas à ses extrémités.',
     'Point le plus haut : $({{aM}}\\,;{{vM}})$, donc $M=' + c1('{{vM}}') + '$ en $x=' + c2('{{aM}}')
     + '$. Point le plus bas : $({{am}}\\,;{{vm}})$, donc $m=' + c1('{{vm}}') + '$ en $x=' + c2('{{am}}') + '$.'],
    "Le maximum est l'ordonnée du point le plus haut de **toute** la courbe, extrémités comprises : "
    "une bosse n'est pas forcément ce point.",
    conditions=['vM != aM', 'aM != lM', 'vM != lMa', 'vm != am', 'am != lm', 'vm != lma'],
)
# s = 1, h = −1, k = 1 : bord (−3 ; −9), bosse (−1 ; 1), creux (1 ; −1), bord (3 ; 9)
V9_HAUT = {'s': '1', 'j': '1', 'k': '1', 'h': '-1', 'vM': '9', 'aM': '3', 'vm': '-9', 'am': '-3',
           'lM': '1', 'lMa': '-1', 'lm': '-1', 'lma': '1'}
# s = −1, h = 0, k = −2 : bord (−2 ; 8), creux (0 ; −2), bosse (2 ; 0), bord (4 ; −10)
V9_BAS = {'s': '-1', 'j': '2', 'k': '-2', 'h': '0', 'vM': '8', 'aM': '-2', 'vm': '-10', 'am': '4',
          'lM': '0', 'lMa': '2', 'lm': '-2', 'lma': '0'}
SPECS_V9 = [
    spec('Bosse (−1 ; 1), creux (1 ; −1) : M = 9 en 3, m = −9 en −3', 2, V9_HAUT, 'correct',
         ['9', '3', '-9', '-3']),
    spec('Erreur : le maximum local 1 pris pour le maximum', 2, V9_HAUT, 'incorrect', ['1', '3', '-9', '-3'],
         MSG_V9_LOC_MAX),
    spec('Erreur : le maximum atteint en −1 (la bosse)', 2, V9_HAUT, 'incorrect', ['9', '-1', '-9', '-3'],
         MSG_V9_LOC_MAX),
    spec('Erreur : le minimum local −1 pris pour le minimum', 2, V9_HAUT, 'incorrect', ['9', '3', '-1', '-3'],
         MSG_V9_LOC_MIN),
    spec('Erreur : le minimum atteint en 1 (le creux)', 2, V9_HAUT, 'incorrect', ['9', '3', '-9', '1'],
         MSG_V9_LOC_MIN),
    spec('Erreur : l\'abscisse 3 donnée pour le maximum', 2, V9_HAUT, 'incorrect', ['3', '3', '-9', '-3'],
         MSG_V9_ABS),
    spec('Erreur : la valeur 9 donnée pour l\'abscisse', 2, V9_HAUT, 'incorrect', ['9', '9', '-9', '-3'],
         MSG_V9_VAL),
    spec('Creux (0 ; −2), bosse (2 ; 0) : M = 8 en −2, m = −10 en 4', 2, V9_BAS, 'correct',
         ['8', '-2', '-10', '4']),
    spec('Erreur : le maximum local 0 pris pour le maximum', 2, V9_BAS, 'incorrect', ['0', '-2', '-10', '4'],
         MSG_V9_LOC_MAX),
    spec('Erreur : le minimum local −2 pris pour le minimum', 2, V9_BAS, 'incorrect', ['8', '-2', '-2', '4'],
         MSG_V9_LOC_MIN),
    spec('Erreur : abscisse 4 donnée pour le minimum', 2, V9_BAS, 'incorrect', ['8', '-2', '4', '4'], MSG_V9_ABS),
]

# =============================================================================================
# V10 — e372112e : encadrer f(x) sur [x1 ; x3] (indice 2)
# =============================================================================================

MSG_V10_X = 'Tu as donné une valeur de $x$ : on encadre $f(x)$, lis les valeurs sur la ligne de $f$.'
MSG_V10_BORNES = ('Entre ${{x1}}$ et ${{x3}}$, $f$ change de sens de variation : la valeur en ${{x2}}$ '
                  'compte aussi.')
MSG_V10_ECHANGE = "Tu as échangé les deux nombres : à gauche le plus petit, à droite le plus grand."


def pos(haut):
    """Hauteur dans le tableau : `top` si s = 1 et haut, sinon l'inverse."""
    return '{{if:s>0|' + ('top|bottom' if haut else 'bottom|top') + '}}'


V10 = variation(
    'Voici le tableau de variations d\'une fonction $f$ définie sur $\\left[{{x0}}\\,;{{x3}}\\right]$.\n\n'
    + bloc('variation',
           'variable: x',
           'domain: {{x0}}, {{x1}}, {{x2}}, {{x3}}',
           '',
           'variation: f(x)',
           '  {{x0}}: {{Y0}}, ' + pos(False),
           '  {{x1}}: {{Y1}}, ' + pos(True),
           '  {{x2}}: {{Y2}}, ' + pos(False),
           '  {{x3}}: {{Y3}}, ' + pos(True))
    + '\n\nPour tout $x$ de $\\left[{{x1}}\\,;{{x3}}\\right]$, encadre $f(x)$ le plus précisément '
    'possible.\n\n$?\\leqslant f(x)\\leqslant ?$',
    [var('s', '1|-1'), var('x0', '-6..-4'), var('x1', '-3..-1'), var('x2', '1..3'), var('x3', '4..6'),
     var('y1', '3..7'), var('y0', '-1..2'), var('y2', '-6..-3'), var('y3', '0..2'),
     var('Y0', 'eval:(s)*(y0)'), var('Y1', 'eval:(s)*(y1)'), var('Y2', 'eval:(s)*(y2)'),
     var('Y3', 'eval:(s)*(y3)'),
     var('m', 'eval:min(Y1,Y2,Y3)'), var('M', 'eval:max(Y1,Y2,Y3)'),
     var('bm', 'eval:min(Y1,Y3)'), var('bM', 'eval:max(Y1,Y3)')],
    [case('{{m}}', [erreur('{{x1}}', MSG_V10_X, 'Borne de x au lieu d\'une valeur de f'),
                    erreur('{{bm}}', MSG_V10_BORNES, 'Images aux bornes seulement'),
                    erreur('{{M}}', MSG_V10_ECHANGE, 'Minimum et maximum échangés')]),
     case('{{M}}', [erreur('{{x3}}', MSG_V10_X, 'Borne de x au lieu d\'une valeur de f'),
                    erreur('{{bM}}', MSG_V10_BORNES, 'Images aux bornes seulement'),
                    erreur('{{m}}', MSG_V10_ECHANGE, 'Minimum et maximum échangés')])],
    ['Sur $\\left[{{x1}}\\,;{{x3}}\\right]$, la flèche change de sens en ${{x2}}$ : on lit les trois valeurs '
     '$f({{x1}})={{Y1}}$, $f({{x2}})={{Y2}}$ et $f({{x3}})={{Y3}}$.',
     'La plus petite est ${{m}}$, la plus grande ${{M}}$ : $f(x)$ reste entre les deux, donc $'
     + c1('{{m}}') + '\\leqslant f(x)\\leqslant ' + c1('{{M}}') + '$.'],
    'Sur cet intervalle, $f$ change de sens : regarde toutes les valeurs de la ligne de $f$ entre ces deux '
    'nombres, pas seulement celles des bornes.',
)
V10_A = {'s': '1', 'x0': '-5', 'x1': '-2', 'x2': '2', 'x3': '5', 'y0': '1', 'y1': '4', 'y2': '-3', 'y3': '2',
         'Y0': '1', 'Y1': '4', 'Y2': '-3', 'Y3': '2', 'm': '-3', 'M': '4', 'bm': '2', 'bM': '4'}
V10_B = {'s': '-1', 'x0': '-5', 'x1': '-2', 'x2': '2', 'x3': '5', 'y0': '1', 'y1': '4', 'y2': '-3', 'y3': '2',
         'Y0': '-1', 'Y1': '-4', 'Y2': '3', 'Y3': '-2', 'm': '-4', 'M': '3', 'bm': '-4', 'bM': '-2'}
MSG_V10_X_R = MSG_V10_X.replace('$f(x)$', '$f\\left( x \\right)$')
MSG_V10_BORNES_R = 'Entre $-2$ et $5$, $f$ change de sens de variation : la valeur en $2$ compte aussi.'
SPECS_V10 = [
    spec('↗↘↗ sur [−2 ; 5] : −3 ⩽ f(x) ⩽ 4', 2, V10_A, 'correct', ['-3', '4']),
    spec('Erreur : bornes de x (−2 et 5)', 2, V10_A, 'incorrect', ['-2', '5'], MSG_V10_X_R),
    spec('Erreur : images aux bornes seulement (2 ⩽ f(x) ⩽ 4)', 2, V10_A, 'incorrect', ['2', '4'],
         MSG_V10_BORNES_R),
    spec('Erreur : échangés (4 ⩽ f(x) ⩽ −3)', 2, V10_A, 'incorrect', ['4', '-3'], MSG_V10_ECHANGE),
    spec('↘↗↘ sur [−2 ; 5] : −4 ⩽ f(x) ⩽ 3', 2, V10_B, 'correct', ['-4', '3']),
    spec('Erreur : images aux bornes seulement (−4 ⩽ f(x) ⩽ −2)', 2, V10_B, 'incorrect', ['-4', '-2'],
         MSG_V10_BORNES_R),
    spec('Erreur : borne 5 de x donnée pour le maximum', 2, V10_B, 'incorrect', ['-4', '5'], MSG_V10_X_R),
]

# =============================================================================================
# V11 — 4f887f53 : affine décimale, 3,142² et 3,14², carrés de fractions (indices 6, 7, 8)
# =============================================================================================

CHOIX_FUV = choix(['$f(u)<f(v)$', '$f(u)=f(v)$', '$f(u)>f(v)$'], melanger=False)

V11_A = variation(
    'On note $f$ la fonction affine définie par $f(x)={{eval:(p)/10;d}}x{{b;+}}$. On pose '
    '$u={{eval:(U)/10;d}}$ et $v={{eval:(V)/10;d}}$.\n\nSans calculer les images, compare $f(u)$ et $f(v)$.\n\n'
    + CHOIX_FUV,
    [var('p', '1..9;±'), var('b', '1..5;±'), var('U', '-25..25'), var('d', '1..19'), var('V', 'eval:U+d')],
    [case('{{if:p>0|0|2}}')],
    ['$f$ est affine de coefficient directeur ${{eval:(p)/10;d}}$, {{if:p>0|positif : $f$ est **croissante** '
     'sur $\\mathbb{R}$, les images sont dans le même ordre que les nombres|négatif : $f$ est **décroissante** '
     'sur $\\mathbb{R}$, les images sont dans l\'ordre contraire}}.',
     '$u<v$ donc $' + c1('f(u){{if:p>0|<|>}}f(v)') + '$.'],
    'Le sens de variation d\'une fonction affine se lit sur le signe de son coefficient directeur.',
)
SPECS_V11_A = [
    spec('f(x) = −0,4x + 3 ; u = 1,3 < v = 2,7 : f(u) > f(v)', 6,
         {'p': '-4', 'b': '3', 'U': '13', 'd': '14', 'V': '27'}, 'correct', ['2']),
    spec('Erreur : ordre gardé pour une affine décroissante', 6,
         {'p': '-4', 'b': '3', 'U': '13', 'd': '14', 'V': '27'}, 'incorrect', ['0']),
    spec('f(x) = 0,7x − 2 ; u = −1,5 < v = 0,4 : f(u) < f(v)', 6,
         {'p': '7', 'b': '-2', 'U': '-15', 'd': '19', 'V': '4'}, 'correct', ['0']),
    spec('Erreur : ordre inversé pour une affine croissante', 6,
         {'p': '7', 'b': '-2', 'U': '-15', 'd': '19', 'V': '4'}, 'incorrect', ['2']),
]

# A = (10t + r)/100 (deux décimales, la 2e non nulle) ; B = A ± e/1000 ; o : lequel est écrit d'abord
A100 = '(10*(t)+(r))'
B1000 = '(100*(t)+10*(r)+(z)*(g))'
X_V11 = '{{if:o==0|{{eval:' + A100 + '/100;d}}|{{eval:' + B1000 + '/1000;d}}}}'
Y_V11 = '{{if:o==0|{{eval:' + B1000 + '/1000;d}}|{{eval:' + A100 + '/100;d}}}}'
V11_B = variation(
    'Sans calculer, compare $' + X_V11 + '^2$ et $' + Y_V11 + '^2$.\n\n'
    + choix(['$' + X_V11 + '^2<' + Y_V11 + '^2$', '$' + X_V11 + '^2=' + Y_V11 + '^2$',
             '$' + X_V11 + '^2>' + Y_V11 + '^2$'], melanger=False),
    [var('t', '10..99'), var('r', '1..9'), var('g', '1|2'), var('z', '1|-1'), var('o', '0|1')],
    [case('{{eval:1-(z)*(1-2*(o))}}')],
    ['Les deux nombres sont positifs, et la fonction carré est **croissante** sur '
     '$\\left[0\\,;+\\infty\\right[$ : leurs carrés sont rangés dans le même ordre qu\'eux.',
     'Avec trois décimales : ${{eval:' + A100 + '/100;d}}0{{if:z>0|<|>}}{{eval:' + B1000 + '/1000;d}}$ '
     '(écart de ${{eval:(g)/1000;d}}$, les deux nombres ne sont pas égaux).',
     'Donc $' + c1(X_V11 + '^2{{if:z*(1-2*o)>0|<|>}}' + Y_V11 + '^2') + '$.'],
    'Les deux nombres sont positifs : sur $\\left[0\\,;+\\infty\\right[$, la fonction carré est croissante. '
    'Compare d\'abord les deux nombres.',
)
V11_B1 = {'t': '31', 'r': '4', 'g': '2', 'z': '1', 'o': '1'}    # 3,142² et 3,14²
V11_B2 = {'t': '52', 'r': '7', 'g': '1', 'z': '-1', 'o': '0'}   # 5,27² et 5,269²
SPECS_V11_B = [
    spec('3,142² > 3,14²', 7, V11_B1, 'correct', ['2']),
    spec('Erreur : « = » (nombres très proches)', 7, V11_B1, 'incorrect', ['1']),
    spec('Erreur : 3,142² < 3,14²', 7, V11_B1, 'incorrect', ['0']),
    spec('5,27² > 5,269² (plus de décimales n\'est pas plus grand)', 7, V11_B2, 'correct', ['2']),
    spec('Erreur : 5,27² < 5,269² (plus de chiffres)', 7, V11_B2, 'incorrect', ['0']),
]

FQ = '\\left(\\dfrac{ {{p}} }{ {{q}} }\\right)^2'
FR = '\\left(\\dfrac{ {{p}} }{ {{r}} }\\right)^2'
X_V11C = '{{if:o==0|' + FQ + '|' + FR + '}}'
Y_V11C = '{{if:o==0|' + FR + '|' + FQ + '}}'
V11_C = variation(
    'Sans calculer, compare $' + X_V11C + '$ et $' + Y_V11C + '$.\n\n'
    + choix(['$' + X_V11C + '<' + Y_V11C + '$', '$' + X_V11C + '=' + Y_V11C + '$',
             '$' + X_V11C + '>' + Y_V11C + '$'], melanger=False),
    [var('p', '1..9'), var('q', '2..8'), var('w', '1..4'), var('r', 'eval:q+w'), var('o', '0|1')],
    [case('{{eval:2-2*(o)}}')],
    ['Même numérateur : la fraction qui a le plus grand dénominateur est la plus petite (on partage en '
     'plus de parts) : $\\dfrac{ {{p}} }{ {{r}} }<\\dfrac{ {{p}} }{ {{q}} }$.',
     'Les deux fractions sont positives, et la fonction carré est **croissante** sur '
     '$\\left[0\\,;+\\infty\\right[$ : $' + FR + '<' + FQ + '$.',
     'Donc $' + c1(X_V11C + '{{if:o==0|>|<}}' + Y_V11C) + '$.'],
    'Compare d\'abord les deux fractions, qui ont le même numérateur ; puis pense au sens de variation de '
    'la fonction carré sur $\\left[0\\,;+\\infty\\right[$.',
    conditions=['r <= 9', 'gcd(p, q) == 1', 'gcd(p, r) == 1'],
)
V11_C1 = {'p': '3', 'q': '7', 'w': '1', 'r': '8', 'o': '0'}   # (3/7)² et (3/8)²
V11_C2 = {'p': '5', 'q': '3', 'w': '4', 'r': '7', 'o': '1'}   # (5/7)² et (5/3)²
SPECS_V11_C = [
    spec('(3/7)² > (3/8)²', 8, V11_C1, 'correct', ['2']),
    spec('Erreur : dénominateurs comparés ((3/7)² < (3/8)² car 7 < 8)', 8, V11_C1, 'incorrect', ['0']),
    spec('(5/7)² < (5/3)²', 8, V11_C2, 'correct', ['0']),
    spec('Erreur : (5/7)² > (5/3)² car 7 > 3', 8, V11_C2, 'incorrect', ['2']),
]

# =============================================================================================
# V12 — 7c0ee046 : tableau de variations d'une affine sur [c ; d] à compléter (indice 8)
# =============================================================================================

MSG_V12_ECHANGE = 'Tu as échangé les deux images : sous chaque borne, écris son image par $f$.'
MSG_V12_X = 'Tu as recopié une valeur de $x$ : sur la ligne de $f$, écris son image.'
V12 = variation(
    'On considère la fonction $f$ définie sur $\\left[{{c}}\\,;{{d}}\\right]$ par $f(x)=' + affine_entiere('a', 'b')
    + '$.\n\nComplète son tableau de variations : la flèche et les images des deux bornes.\n\n'
    + bloc('variation',
           'variable: x',
           'domain: {{c}}, {{d}}',
           '',
           'variation: f(x)',
           '  {{c}}: ?{{fc}}, {{if:a>0|bottom|top}}',
           '  {{d}}: ?{{fd}}, {{if:a>0|top|bottom}}',
           '  {{c}},{{d}}: ?flèche'),
    [var('a', '1..5;±'), var('b', '1..5;±'), var('c', '-5..-1'), var('d', '1..5'),
     var('fc', 'eval:a*c+b'), var('fd', 'eval:a*d+b')],
    [case('', [erreur('{{fd}}', MSG_V12_ECHANGE, 'Images échangées'),
               erreur('{{c}}', MSG_V12_X, 'Borne recopiée au lieu de son image')]),
     case(''),
     case('', [erreur('{{fc}}', MSG_V12_ECHANGE, 'Images échangées'),
               erreur('{{d}}', MSG_V12_X, 'Borne recopiée au lieu de son image')])],
    ['$f$ est affine de coefficient directeur ${{a}}$, {{if:a>0|positif : $f$ est **croissante**|négatif : '
     '$f$ est **décroissante**}} sur $\\left[{{c}}\\,;{{d}}\\right]$ (flèche {{if:a>0|montante|descendante}}).',
     'Images des bornes : $f({{c}})={{a}}\\times{{eval:c;()}}{{b;+}}=' + c1('{{fc}}') + '$ et $f({{d}})={{a}}\\times'
     '{{d}}{{b;+}}=' + c1('{{fd}}') + '$.',
     bloc('variation',
          'variable: x',
          'domain: {{c}}, {{d}}',
          '',
          'variation: f(x)',
          '  {{c}}: {{fc}}, {{if:a>0|bottom|top}}',
          '  {{d}}: {{fd}}, {{if:a>0|top|bottom}}')],
    'Le signe du coefficient directeur donne le sens de la flèche ; calcule ensuite les images des deux '
    'bornes.',
    conditions=['fd != c', 'fc != d'],
)
V12_A = {'a': '-2', 'b': '3', 'c': '-1', 'd': '4', 'fc': '5', 'fd': '-5'}
V12_B = {'a': '3', 'b': '-1', 'c': '-2', 'd': '2', 'fc': '-7', 'fd': '5'}
SPECS_V12 = [
    spec('−2x + 3 sur [−1 ; 4] : 5, ↘, −5', 8, V12_A, 'correct', ['5', '↘', '-5']),
    spec('Erreur : flèche montante pour a < 0', 8, V12_A, 'incorrect', ['5', '↗', '-5']),
    spec('Erreur : images échangées', 8, V12_A, 'incorrect', ['-5', '↘', '5'], MSG_V12_ECHANGE),
    spec('Erreur : bornes recopiées', 8, V12_A, 'incorrect', ['-1', '↘', '4'], MSG_V12_X),
    spec('3x − 1 sur [−2 ; 2] : −7, ↗, 5', 8, V12_B, 'correct', ['-7', '↗', '5']),
    spec('Erreur : flèche descendante pour a > 0', 8, V12_B, 'incorrect', ['-7', '↘', '5']),
]

# =============================================================================================
# V13 — 8725107f : droite par A et B, pente p/q non entière (indice 4)
# =============================================================================================

MSG_V13_RENVERSE = ("Le coefficient directeur, c'est la différence des images divisée par la différence des "
                    "nombres de départ, pas l'inverse.")
MSG_V13_B = "Tu as oublié l'ordonnée à l'origine : une fonction affine s'écrit $f(x)=ax+b$."
MSG_V13_B_R = "Tu as oublié l'ordonnée à l'origine : une fonction affine s'écrit $f\\left( x \\right) = a x + b$."
MSG_V13_SIGNE = ("Soustrais les ordonnées et les abscisses dans le même ordre : de $A$ vers $B$ pour les deux. "
                 "Ton coefficient directeur a le mauvais signe.")
V13 = variation(
    'Dans un repère, la droite qui représente la fonction affine $f$ passe par les points '
    '$A({{x1}}\\,;{{y1}})$ et $B({{x2}}\\,;{{y2}})$.\n\nDonne l\'expression de $f(x)$, coefficients écrits '
    'en fractions (pas en décimaux).\n\n$f(x)=?$',
    [var('x', 'x|x'), var('q', '2..4'), var('p', '1..4;±'), var('j', '-2|1'), var('b', '1..5;±'),
     var('x1', 'eval:q*j'), var('y1', 'eval:p*j+b'), var('x2', 'eval:x1+q'), var('y2', 'eval:y1+p')],
    [case('{{eval:p/q*x+b}}',
          [erreur('{{eval:q/p*x+y1-q/p*x1}}', MSG_V13_RENVERSE, 'Quotient renversé'),
           erreur('{{eval:p/q*x}}', MSG_V13_B, 'b oublié'),
           erreur('{{eval:-p/q*x+y1+p/q*x1}}', MSG_V13_SIGNE, 'Signe du coefficient directeur')])],
    ['Le coefficient directeur :',
     '$$a=\\dfrac{y_B-y_A}{x_B-x_A}=\\dfrac{ {{y2}}-{{eval:y1;()}} }{ {{x2}}-{{eval:x1;()}} }=\\dfrac{ {{p}} }{ {{q}} }'
     '=' + c1('{{eval:p/q}}') + '$$',
     'Puis $A$ est sur la droite : $f({{x1}})={{y1}}$, soit ${{eval:p/q}}\\times{{eval:x1;()}}+b={{y1}}$, donc '
     '$b={{y1}}-{{eval:p*j;()}}=' + c1('{{b}}') + '$.',
     'Donc $f(x)=' + c1('{{eval:p/q}}x{{b;+}}') + '$.'],
    'Le coefficient directeur est le quotient de la différence des ordonnées par la différence des abscisses ; '
    'trouve ensuite $b$ avec les coordonnées de l\'un des deux points.',
    conditions=['gcd(abs(p), q) == 1'],
)
# p = 2, q = 3, j = −2, b = 1 : A(−6 ; −3), B(−3 ; −1) → f(x) = 2/3 x + 1
V13_A = {'q': '3', 'p': '2', 'j': '-2', 'b': '1', 'x1': '-6', 'y1': '-3', 'x2': '-3', 'y2': '-1'}
# p = −3, q = 4, j = 1, b = 2 : A(4 ; −1), B(8 ; −4) → f(x) = −3/4 x + 2
V13_B = {'q': '4', 'p': '-3', 'j': '1', 'b': '2', 'x1': '4', 'y1': '-1', 'x2': '8', 'y2': '-4'}
SPECS_V13 = [
    spec('A(−6 ; −3), B(−3 ; −1) : f(x) = 2/3 x + 1', 4, V13_A, 'correct', ['\\frac{2}{3}x+1']),
    spec('Écrit 1 + 2x/3', 4, V13_A, 'correct', ['1+\\frac{2x}{3}']),
    spec('Erreur : quotient renversé (3/2 x + 6)', 4, V13_A, 'incorrect', ['\\frac{3}{2}x+6'],
         MSG_V13_RENVERSE),
    spec('Erreur : b oublié', 4, V13_A, 'incorrect', ['\\frac{2}{3}x'], MSG_V13_B_R),
    spec('Erreur : signe (−2/3 x − 7)', 4, V13_A, 'incorrect', ['-\\frac{2}{3}x-7'], MSG_V13_SIGNE),
    spec('A(4 ; −1), B(8 ; −4) : f(x) = −3/4 x + 2', 4, V13_B, 'correct', ['-\\frac{3}{4}x+2']),
    spec('Écrit 2 − 3/4 x', 4, V13_B, 'correct', ['2-\\frac{3}{4}x']),
    {**spec('Écrit en décimal : 2 − 0,75x, refusé (la consigne demande des fractions)', 4, V13_B, 'bad_form',
            ['2-0{,}75x']), 'expected': {'status': 'bad_form', 'constraintViolations': ['form']}},
    spec('Erreur en décimal : b oublié (−0,75x)', 4, V13_B, 'incorrect',
         ['-0{,}75x'], MSG_V13_B_R),
    spec('Erreur : signe (3/4 x − 4)', 4, V13_B, 'incorrect', ['\\frac{3}{4}x-4'], MSG_V13_SIGNE),
]

# =============================================================================================
# V14 — 9414e0a3 (3e) : ax + b + c ; (ax + b)/c (indices 6, 7)
# =============================================================================================

MSG_A_POUR_B = "Tu as donné l'ordonnée à l'origine : le coefficient directeur est le nombre qui multiplie $x$."
MSG_B_POUR_A = "Tu as donné le coefficient directeur : l'ordonnée à l'origine est le terme sans $x$."
MSG_V14_REDUIRE = 'Réduis d\'abord l\'expression : elle contient deux termes sans $x$.'
V14_A = variation(
    'On considère la fonction affine $f$ définie par $f(x)={{a}}x{{b;+}}{{c;+}}$.\n\n'
    'Son coefficient directeur est $a=?$ et son ordonnée à l\'origine est $b=?$.',
    [var('a', '2..9;±'), var('b', '2..9;±'), var('c', '1..9;±')],
    [case('{{a}}', [erreur('{{eval:b+c}}', MSG_A_POUR_B, 'a et b inversés')]),
     case('{{eval:b+c}}', [erreur('{{b}}', MSG_V14_REDUIRE, 'Terme c oublié'),
                           erreur('{{c}}', MSG_V14_REDUIRE, 'Terme b oublié'),
                           erreur('{{a}}', MSG_B_POUR_A, 'a et b inversés')])],
    ['Une fonction affine s\'écrit $f(x)=ax+b$ : le **coefficient directeur** $a$ est le nombre qui multiplie '
     '$x$, l\'**ordonnée à l\'origine** $b$ est le terme sans $x$.',
     'On réduit les termes sans $x$ : $f(x)={{a}}x{{b;+}}{{c;+}}={{a}}x{{eval:b+c;+}}$.',
     'Donc $a=' + c1('{{a}}') + '$ et $b=' + c1('{{eval:b+c}}') + '$.'],
    'Réduis d\'abord l\'expression : regroupe les termes sans $x$.',
    conditions=['b+c != 0', 'a != b+c', 'a != b', 'a != c', 'abs(b) != abs(c)'],
)
SPECS_V14_A = [
    spec('f(x) = −4x + 5 − 2 : a = −4, b = 3', 6, {'a': '-4', 'b': '5', 'c': '-2'}, 'correct',
         ['-4', '3']),
    spec('Erreur : terme −2 oublié (b = 5)', 6, {'a': '-4', 'b': '5', 'c': '-2'}, 'incorrect', ['-4', '5'],
         MSG_V14_REDUIRE),
    spec('Erreur : b = −2 (dernier terme)', 6, {'a': '-4', 'b': '5', 'c': '-2'}, 'incorrect', ['-4', '-2'],
         MSG_V14_REDUIRE),
    spec('Erreur : a et b inversés (a = 3)', 6, {'a': '-4', 'b': '5', 'c': '-2'}, 'incorrect', ['3', '3'],
         MSG_A_POUR_B),
    spec('Erreur : b = a', 6, {'a': '-4', 'b': '5', 'c': '-2'}, 'incorrect', ['-4', '-4'], MSG_B_POUR_A),
    spec('f(x) = 7x − 3 − 6 : a = 7, b = −9', 6, {'a': '7', 'b': '-3', 'c': '-6'}, 'correct', ['7', '-9']),
]

MSG_V14_DIV_A = 'Le dénominateur divise tous les termes du numérateur : divise aussi le coefficient de $x$.'
MSG_V14_DIV_B = 'Le dénominateur divise tous les termes du numérateur : divise aussi le terme sans $x$.'
V14_B = variation(
    'On considère la fonction affine $f$ définie par $f(x)=\\dfrac{ {{a}}x{{b;+}} }{ {{c}} }$.\n\n'
    'Son coefficient directeur est $a=?$ et son ordonnée à l\'origine est $b=?$.',
    [var('c', '2..9'), var('a', '2..9;±'), var('b', '1..9;±')],
    [case('{{eval:a/c}}', [erreur('{{a}}', MSG_V14_DIV_A, 'a non divisé par c'),
                           erreur('{{eval:b/c}}', MSG_A_POUR_B, 'a et b inversés')], acceptDecimal=True),
     case('{{eval:b/c}}', [erreur('{{b}}', MSG_V14_DIV_B, 'b non divisé par c'),
                           erreur('{{eval:a/c}}', MSG_B_POUR_A, 'a et b inversés')], acceptDecimal=True)],
    ['Une fonction affine s\'écrit $f(x)=ax+b$ : le **coefficient directeur** $a$ est le nombre qui multiplie '
     '$x$, l\'**ordonnée à l\'origine** $b$ est le terme sans $x$.',
     'Diviser une somme par ${{c}}$, c\'est diviser chacun de ses termes par ${{c}}$ : '
     '$f(x)=\\dfrac{ {{a}} }{ {{c}} }x' + '{{if:b<0|-|+}}\\dfrac{ {{eval:abs(b)}} }{ {{c}} }'
     '={{eval:a/c}}x{{eval:b/c;+}}$.',
     'Donc $a=' + c1('{{eval:a/c}}') + '$ et $b=' + c1('{{eval:b/c}}') + '$.'],
    'Diviser une somme par un nombre, c\'est diviser chacun de ses termes par ce nombre.',
    conditions=['a != b', 'a*c != b', 'b*c != a', 'gcd(abs(a), c) < c', 'gcd(abs(b), c) < c'],
)
V14_B1 = {'c': '4', 'a': '6', 'b': '-3'}   # (6x − 3)/4 : a = 3/2, b = −3/4
SPECS_V14_B = [
    spec('(6x − 3)/4 : a = 3/2, b = −3/4', 7, V14_B1, 'correct', ['\\frac{3}{2}', '-\\frac{3}{4}']),
    spec('En décimaux : 1,5 et −0,75', 7, V14_B1, 'correct', ['1{,}5', '-0{,}75']),
    {**spec('Fraction non simplifiée 6/4 : perfectible', 7, V14_B1, 'unoptimal_form',
            ['\\frac{6}{4}', '-\\frac{3}{4}']),
     'expected': {'status': 'unoptimal_form', 'constraintViolations': ['reducedFractions']}},
    spec('Erreur : a non divisé (6)', 7, V14_B1, 'incorrect', ['6', '-\\frac{3}{4}'], MSG_V14_DIV_A),
    spec('Erreur : b non divisé (−3)', 7, V14_B1, 'incorrect', ['\\frac{3}{2}', '-3'], MSG_V14_DIV_B),
    spec('Erreur : a et b inversés', 7, V14_B1, 'incorrect', ['-\\frac{3}{4}', '\\frac{3}{2}'], MSG_A_POUR_B),
]

# =============================================================================================
# V15 — b213f446 (3e) : f(x) = b ; pente p/3 (indices 3, 4)
# =============================================================================================

REPERE = ['x: -5 ; 5', 'y: -5 ; 5', 'grille: 1 ; 1']
V15_A = variation(
    'On considère la fonction affine $f$ définie par $f(x)={{b}}$ pour tout nombre $x$.\n\n'
    'Trace la droite qui représente $f$ : place deux de ses points.\n\n'
    + bloc('courbe', *REPERE, 'tracer: y = ({{b}})', 'taille: moyenne',
           'description: Repère gradué de 1 en 1, de −5 à 5 sur les deux axes.'),
    [var('b', '1..4;±')],
    None,
    ['Pour tout $x$, $f(x)={{b}}$ : tous les points de la droite ont la même ordonnée ${{b}}$.',
     bloc('courbe', *REPERE, 'f(x) = ({{b}})   bleu   nom=\\mathcal{C}_f', 'points: A(0 ; {{b}}), B(2 ; {{b}})',
          'taille: moyenne',
          'description: Droite horizontale représentant f, qui passe par A(0 ; {{b}}) et B(2 ; {{b}}).'),
     '$f(0)={{b}}$ et $f(2)={{b}}$ : la droite est **horizontale**, parallèle à l\'axe des abscisses, '
     'à la hauteur ${{b}}$.'],
    'Calcule les images de deux nombres, par exemple $f(0)$ et $f(2)$.',
)
SPECS_V15_A = [
    spec('f(x) = 3 : (0 ; 3) et (2 ; 3)', 3, {'b': '3'}, 'correct', ['0;3/2;3']),
    spec('f(x) = 3 : (−4 ; 3) et (1 ; 3)', 3, {'b': '3'}, 'correct', ['-4;3/1;3']),
    spec('Erreur : droite verticale x = 3', 3, {'b': '3'}, 'incorrect', ['3;0/3;2']),
    spec('Erreur : droite y = 3x', 3, {'b': '3'}, 'incorrect', ['0;0/1;3']),
    spec('f(x) = −2 : (0 ; −2) et (3 ; −2)', 3, {'b': '-2'}, 'correct', ['0;-2/3;-2']),
]

V15_B = variation(
    'On considère la fonction affine $f$ définie par $f(x)=' + frac_signee('p', '3') + 'x{{b;+}}$.\n\n'
    'Trace la droite qui représente $f$ : place deux de ses points.\n\n'
    + bloc('courbe', *REPERE, 'tracer: y = ({{p}})/3*x+({{b}})', 'taille: moyenne',
           'description: Repère gradué de 1 en 1, de −5 à 5 sur les deux axes.'),
    [var('p', '1|2|-1|-2'), var('b', '1..3;±')],
    None,
    ['Pour représenter $f$, on place deux points de sa droite : $(0\\,;f(0))$ sur l\'axe des ordonnées, puis '
     'un deuxième en calculant une autre image.',
     bloc('courbe', *REPERE, 'f(x) = ({{p}})/3*x+({{b}})   bleu   nom=\\mathcal{C}_f',
          'points: A(0 ; {{b}}), B(3 ; {{eval:p+b}})', 'taille: moyenne',
          'description: Droite représentant f et deux de ses points, A sur l\'axe des ordonnées et B.'),
     '$f(0)={{b}}$ donne $A(0\\,;{{b}})$. Une abscisse multiple de $3$ donne une image entière : '
     '$f(3)=' + frac_signee('p', '3') + '\\times3{{b;+}}={{eval:p+b}}$, d\'où $B(3\\,;{{eval:p+b}})$.'],
    'Commence par le point d\'abscisse $0$. Pour le deuxième, choisis une abscisse multiple de $3$ : son '
    'image est un entier.',
)
SPECS_V15_B = [
    spec('2/3 x − 1 : (0 ; −1) et (3 ; 1)', 4, {'p': '2', 'b': '-1'}, 'correct', ['0;-1/3;1']),
    spec('2/3 x − 1 : (−3 ; −3) et (3 ; 1)', 4, {'p': '2', 'b': '-1'}, 'correct', ['-3;-3/3;1']),
    spec('Erreur : pente renversée (3/2)', 4, {'p': '2', 'b': '-1'}, 'incorrect', ['0;-1/2;2']),
    spec('Erreur : signe de a', 4, {'p': '2', 'b': '-1'}, 'incorrect', ['0;-1/3;-3']),
    spec('−1/3 x + 2 : (0 ; 2) et (3 ; 1)', 4, {'p': '-1', 'b': '2'}, 'correct', ['0;2/3;1']),
]

# =============================================================================================
# V16 — brouillon 5eec6d7d : x², −x², |x|, 1/x, intrus −|x| (indice 2)
# =============================================================================================


def courbe_element(expr, description):
    return ('- ```courbe\n  x: -3 ; 3\n  y: -3 ; 3\n  grille: 1 ; 1\n  f(x) = ' + expr + '   bleu\n'
            '  description: ' + description + '\n  ```')


V16 = variation(
    'Relie chaque courbe à la fonction qu\'elle représente.\n\n````associer\n'
    + courbe_element('-x^2', 'Courbe en U retourné, symétrique par rapport à l\'axe des ordonnées, sous l\'axe '
                     'des abscisses ; passe par (0 ; 0), (1 ; −1) et (−1 ; −1).') + '\n  -> $x \\mapsto -x^2$\n'
    + courbe_element('1/x', 'Deux branches, l\'une pour x > 0 au-dessus de l\'axe des abscisses, l\'autre pour '
                     'x < 0 en dessous ; passe par (1 ; 1) et (−1 ; −1).') + '\n  -> $x \\mapsto \\dfrac{1}{x}$\n'
    + courbe_element('abs(x)', 'Courbe en V, formée de deux demi-droites, pointe à l\'origine ; passe par '
                     '(1 ; 1) et (−1 ; 1).') + '\n  -> $x \\mapsto |x|$\n'
    + courbe_element('x^2', 'Courbe en U, symétrique par rapport à l\'axe des ordonnées, au-dessus de l\'axe des '
                     'abscisses ; passe par (0 ; 0), (1 ; 1) et (−1 ; 1).') + '\n  -> $x \\mapsto x^2$\n'
    + '- -> $x \\mapsto -|x|$\n````',
    [],
    None,
    ['Courbe 1 : Le U **retourné**, sous l\'axe des abscisses, est la courbe de $x \\mapsto -x^2$ : '
     '$-x^2\\leqslant 0$, l\'opposé d\'un carré n\'est jamais au-dessus de l\'axe.',
     'Courbe 2 : La courbe en **deux branches**, qui ne coupe pas l\'axe des ordonnées, est l\'hyperbole de la '
     'fonction inverse $x \\mapsto \\dfrac{1}{x}$ : $0$ n\'a pas d\'image.',
     'Courbe 3 : La courbe en **V**, au-dessus de l\'axe des abscisses, est celle de la fonction valeur absolue '
     '$x \\mapsto |x|$ : deux demi-droites, $|x| = x$ si $x \\geqslant 0$ et $|x| = -x$ si $x < 0$.',
     'Courbe 4 : La courbe en **U**, au-dessus de l\'axe des abscisses, est la parabole de la fonction carré '
     '$x \\mapsto x^2$ : un carré est toujours positif ou nul.',
     '$x \\mapsto -|x|$ ne va avec aucune courbe : sa courbe serait un V **retourné**, sous l\'axe des '
     'abscisses.'],
    'Regarde la forme (U, V, deux branches) puis la position par rapport à l\'axe des abscisses : un carré et '
    'une valeur absolue sont toujours positifs ou nuls.',
)

# =============================================================================================
# V17 — 1048e462 : tableau de l'inverse parmi quatre ; inverse d'un décimal (indices 3, 4)
# =============================================================================================


TABLEAU_INVERSE = ('```variation\nvariable: x\ndomain: -inf, 0, +inf\n\nvariation: 1/x\n  -inf: , top\n'
                   '  0: ||, , bottom, , top\n  +inf: , bottom\n```')
V17_A = variation(
    'On note $f$ la fonction inverse : $f(x)=\\dfrac{1}{x}$. Elle n\'est pas définie en $0$ (double barre).\n\n'
    'Complète son tableau de variations : le sens des deux flèches.\n\n'
    '```variation\nvariable: x\ndomain: -inf, 0, +inf\n\nvariation: 1/x\n  -inf: , top\n'
    '  0: ||, , bottom, , top\n  +inf: , bottom\n  -inf,0: ?flèche\n  0,+inf: ?flèche\n```',
    [],
    [case(''), case('')],
    ['$0$ n\'a pas d\'image : la fonction inverse est définie sur $\\left]-\\infty\\,;0\\right[$ et sur '
     '$\\left]0\\,;+\\infty\\right[$, séparés par une **double barre** en $0$.',
     'Sur chacun de ces deux intervalles, elle est **décroissante** : plus $x$ est grand, plus $\\dfrac{1}{x}$ '
     'est petit (par exemple $\\dfrac{1}{2}>\\dfrac{1}{4}$ et $-1<-\\dfrac{1}{2}$, soit $\\dfrac{1}{-1}>\\dfrac{1}{-2}$). '
     'Les deux flèches descendent.',
     TABLEAU_INVERSE],
    'Compare $\\dfrac{1}{2}$ et $\\dfrac{1}{4}$, puis $\\dfrac{1}{-1}$ et $\\dfrac{1}{-2}$ : l\'image diminue-t-elle '
    'quand $x$ augmente ?',
)
SPECS_V17_A = [
    spec('Deux flèches descendantes', 3, {}, 'correct', ['↘', '↘']),
    spec('Erreur : deux flèches montantes', 3, {}, 'incorrect', ['↗', '↗']),
    spec('Erreur : montante puis descendante (comme une bosse)', 3, {}, 'incorrect', ['↗', '↘']),
    spec('Erreur : descendante puis montante (comme le carré)', 3, {}, 'incorrect', ['↘', '↗']),
]

MSG_V17_CHIFFRES = 'Vérifie : un nombre multiplié par son inverse donne $1$.'
MSG_V17_SIGNE = 'L\'inverse d\'un nombre négatif est négatif : il a le même signe que lui.'
MSG_V17_OPPOSE = 'Tu as donné l\'opposé : l\'inverse de $x$ est $\\dfrac{1}{x}$.'
X_V17 = '{{eval:(sg)/(n);d}}'
V17_B = variation(
    'On note $f$ la fonction inverse : $f(x)=\\dfrac{1}{x}$.\n\nCalcule l\'image de $' + X_V17 + '$ par $f$.\n\n'
    '$f(' + X_V17 + ')=?$',
    [var('n', '2|4|5|8'), var('sg', '1|-1')],
    [case('{{eval:(sg)*(n)}}',
          [erreur('{{eval:(sg)*(n)/10}}', MSG_V17_CHIFFRES, 'Chiffres retournés (1/0,25 = 0,4)'),
           erreur('{{if:sg<0|{{n}}|{{eval:(sg)*(n)}}}}', MSG_V17_SIGNE, 'Signe oublié'),
           erreur('{{eval:-(sg)/(n)}}', MSG_V17_OPPOSE, 'Opposé au lieu de l\'inverse')])],
    ['On écrit ce décimal sous forme de fraction : $' + X_V17 + '={{if:sg<0|-}}\\dfrac{1}{ {{n}} }$.',
     'L\'inverse de $\\dfrac{1}{ {{n}} }$ est ${{n}}$ ; le signe ne change pas :',
     '$$f(' + X_V17 + ')=\\dfrac{1}{' + X_V17 + '}=' + c1('{{eval:(sg)*(n)}}') + '$$',
     'Vérification : ${{eval:(sg)*(n)}}\\times{{eval:(sg)/(n);d;()}}=1$.'],
    'Écris d\'abord ce nombre décimal sous forme de fraction, puis prends son inverse.',
)
SPECS_V17_B = [
    spec('1/0,25 = 4', 4, {'n': '4', 'sg': '1'}, 'correct', ['4']),
    spec('Erreur : 1/0,25 = 0,4', 4, {'n': '4', 'sg': '1'}, 'incorrect', ['0{,}4'], MSG_V17_CHIFFRES),
    spec('Erreur : opposé −0,25', 4, {'n': '4', 'sg': '1'}, 'incorrect', ['-0{,}25'], MSG_V17_OPPOSE),
    spec('1/(−0,125) = −8', 4, {'n': '8', 'sg': '-1'}, 'correct', ['-8']),
    spec('Erreur : signe oublié (8)', 4, {'n': '8', 'sg': '-1'}, 'incorrect', ['8'], MSG_V17_SIGNE),
    spec('Erreur : 1/(−0,125) = −0,8', 4, {'n': '8', 'sg': '-1'}, 'incorrect', ['-0{,}8'], MSG_V17_CHIFFRES),
    spec('1/0,2 = 5', 4, {'n': '5', 'sg': '1'}, 'correct', ['5']),
]

# =============================================================================================
# Écriture
# =============================================================================================

ajouter('39154ac5', [V9], SPECS_V9)
ajouter('e372112e', [V10], SPECS_V10)
ajouter('4f887f53', [V11_A, V11_B, V11_C], SPECS_V11_A + SPECS_V11_B + SPECS_V11_C)
ajouter('7c0ee046', [V12], SPECS_V12)
ajouter('8725107f', [V13], SPECS_V13)
ajouter('9414e0a3', [V14_A, V14_B], SPECS_V14_A + SPECS_V14_B)
ajouter('b213f446', [V15_A, V15_B], SPECS_V15_A + SPECS_V15_B)
ajouter('1048e462', [V17_A, V17_B], SPECS_V17_A + SPECS_V17_B)

# V16 : réponse d'un élément = position AFFICHÉE de son étiquette. Ordre affiché sur l'instance
# des specs (generateInstanceWithFixedVariables, variation 2), relevé le 2026-11-29.
ORDRE_V16 = ['1/x', '|x|', 'x^2', '-|x|', '-x^2']
POS = {e: str(ORDRE_V16.index(e)) for e in ORDRE_V16}
SPECS_V16 = [
    spec('Toutes les courbes bien reliées', 2, {}, 'correct', [POS['-x^2'], POS['1/x'], POS['|x|'], POS['x^2']]),
    spec('Erreur : U retourné relié à x ↦ −|x|', 2, {}, 'incorrect', [POS['-|x|'], POS['1/x'], POS['|x|'],
                                                                     POS['x^2']]),
    spec('Erreur : U retourné et U échangés', 2, {}, 'incorrect', [POS['x^2'], POS['1/x'], POS['|x|'],
                                                                  POS['-x^2']]),
    spec('Erreur : le V relié à x ↦ x²', 2, {}, 'incorrect', [POS['-x^2'], POS['1/x'], POS['x^2'], POS['|x|']]),
]
ajouter('5eec6d7d', [V16], SPECS_V16)

print('Variations ajoutées : 39154ac5 +1, e372112e +1, 4f887f53 +3, 7c0ee046 +1, 8725107f +1, '
      '9414e0a3 +2, b213f446 +2, 1048e462 +2, 5eec6d7d +1')
