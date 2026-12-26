"""Ajoute les erreurs prévues (et leurs specs) à 5 des 15 modèles publiés repris dans les séries du
chantier series-3e-fonctions-lineaires, exportés de la prod dans
scripts/questions/3-series-fonctions-lineaires-publies/ (`export-question-templates.ts`) :
81dda1bd, 45247528, eb04ebf7, 77500c81, 19889310 (les 10 autres : un autre générateur).

Phase 0 validée par David (journal docs/archive/wip/series-3e-fonctions-lineaires-progress.md). Même
démarche que series-3e-statistiques-publies.py : seules les cases listées reçoivent des erreurs ;
ni les variables, ni les conditions, ni les specs d'origine ne changent. Le juge compare la
valeur : chaque erreur est vérifiée sur TOUS les tirages par énumération exhaustive des variables
(fonction `verifier`, lancée à chaque exécution : elle refuse d'écrire si une erreur vaut la bonne
réponse sur un seul tirage, SANS exception ; et si elle vaut une erreur écrite avant elle hors des
doublons déclarés ci-dessous).

Règle du chantier : jamais une erreur qui coïncide avec la bonne réponse, même si le juge
l'ignorerait. Sur les tirages où une erreur de la phase 0 tomberait sur la bonne réponse, elle
bascule par `{{if:…}}` :
- 45247528 v0 (tableau) : « f(n) × n » vaut a quand n = 1, « f(n) − n » vaut a quand
  a = n = 2 → sur ces tirages, les deux erreurs se calculent sur la deuxième colonne (q), une
  autre vraie erreur distincte.
Pour les cas suivants, la coïncidence tient à la situation elle-même (coefficient 1, pente 1) et
aucune autre vraie erreur DISTINCTE n'existe sur ces tirages : l'erreur bascule alors sur la
valeur d'une erreur écrite avant elle (doublon déclaré). Sur ces tirages, la case n'a donc de fait
qu'une ou deux erreurs ; partout ailleurs, elle garde les trois (ou les deux) de la phase 0 :
- 81dda1bd « a + n » : a = n = 2 (v0, v3) et k = n = 3 en v2 (1,5 + 3 = 1,5 × 3) → vaut
  l'erreur de signe −(a n) ;
- eb04ebf7 « image m × k » : m = ±1 (f(x) = ±x) → vaut −z ; « k recopié » : m = 1 → vaut −z ;
- 77500c81 v0 « k recopié » : m = 1 → vaut « sens inversé » ;
- 19889310 v1 « p × r ÷ q » et « q + (r − p) » : p = q (pente 1) → valent « q × r ».

Doublons déclarés (deux erreurs de même valeur sur un tirage) : la première écrite l'emporte,
rangée pour que le message reste vrai ; outre les bascules ci-dessus :
- 81dda1bd v1, v3 : a = n = −2, « a + n » = « −(a n) » = −4 → l'erreur de signe d'abord (−4 a
  bien le mauvais signe) ;
- eb04ebf7 : l'erreur de signe −z est écrite d'abord (m = ±1 : « image » et « k recopié » la valent) ;
- 19889310 v1 : p = 4, q = 2, « q × r » = « p × r ÷ q » = 2r → « q × r » d'abord.
En QCM (choice-from-errors.ts), un doublon de valeur est retiré : moins de choix sur ce tirage.

Cases qui gardent deux erreurs (la phase 0 n'en nomme que deux) : 81dda1bd v0, v1, v3.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »). Indentation des fichiers : tabulations, comme l'export.

Contrôle (fait le 2026-12-14) : comparé à une copie de l'export d'origine, chaque fichier ne
diffère que par `expectedErrors` des cases listées et des specs ajoutées en fin de `testSpecs`.

Usage : python3 docs/wip/questions/series-3e-fonctions-lineaires-publies-1.py scripts/questions/3-series-fonctions-lineaires-publies
"""
import json
import os
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '
K = '{{eval:(m)*(z)}}'  # k = f(z), second membre de eb04ebf7 et 77500c81

# Messages réécrits à la résolution : la spec les nomme sous leur forme réécrite.
REECRITURES = []


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    return texte


def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def s(vi, variables, answers, message, desc):
    if 'm' in variables and 'z' in variables:
        # message résolu pour les variables de la spec (seule expression calculée : k = m z)
        message = message.replace(K, str(variables['m'] * variables['z']))
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': rw(message)}}


def pm(a, b):
    """Tirage « a..b;± »."""
    return [x for x in range(a, b + 1)] + [-x for x in range(a, b + 1)]


# id8 → [(variation, case, [erreurs], [specs])]
LOT = {}
# id8 → [(variation, tirages, bonne réponse, [erreurs], doublons déclarés)]
#   doublons : fonction (tirage, i) → True si l'erreur i peut valoir une erreur écrite avant elle
#   sur ce tirage (valoir la bonne réponse est toujours refusé)
VERIF = {}

# --- 81dda1bd : f(x) = ax, calculer f(n) -----------------------------------------------------------
M_81_SIGNE = ('Attention au signe : le produit de deux nombres de même signe est positif, de signes'
              ' contraires il est négatif.')
M_81_SOMME = ('Tu as additionné : pour calculer l\'image, on remplace $x$ par ce nombre, puis on'
              ' **multiplie**.')
M_81_DOUBLE = ('Ton résultat est le double de l\'image : revois la multiplication par le nombre'
               ' décimal.')
# a + n vaut a n quand a = n = 2 : bascule alors sur l'erreur de signe (doublon déclaré)
ERR_81 = [e('{{eval:-(a)*(n)}}', M_81_SIGNE, 'Signe du produit'),
          e('{{if:a==2 && n==2|{{eval:-(a)*(n)}}|{{eval:(a)+(n)}}}}', M_81_SOMME,
            'Somme au lieu du produit')]
LOT['81dda1bd'] = [
    (0, 0, ERR_81,
     [s(0, {'a': -3, 'n': 4}, '12', M_81_SIGNE, 'v0 signe du produit'),
      s(0, {'a': -3, 'n': 4}, '1', M_81_SOMME, 'v0 somme')]),
    (1, 0, ERR_81,
     [s(1, {'a': -5, 'n': -4}, '-20', M_81_SIGNE, 'v1 signe du produit'),
      s(1, {'a': -5, 'n': -4}, '-9', M_81_SOMME, 'v1 somme')]),
    (2, 0, [e('{{eval:-(k)*(n)/2;d}}', M_81_SIGNE, 'Signe du produit'),
            e('{{if:k==3 && n==3|{{eval:-(k)*(n)/2;d}}|{{eval:(k)/2+(n);d}}}}', M_81_SOMME,
              'Somme au lieu du produit'),
            e('{{eval:(k)*(n)}}', M_81_DOUBLE, 'La moitié oubliée (k × n)')],
     [s(2, {'k': -5, 'n': 3}, '7{,}5', M_81_SIGNE, 'v2 signe du produit'),
      s(2, {'k': 5, 'n': 3}, '5{,}5', M_81_SOMME, 'v2 somme'),
      s(2, {'k': 5, 'n': 3}, '15', M_81_DOUBLE, 'v2 moitié oubliée')]),
    (3, 0, ERR_81,
     [s(3, {'a': 7, 'n': -2}, '14', M_81_SIGNE, 'v3 signe du produit'),
      s(3, {'a': 7, 'n': -2}, '5', M_81_SOMME, 'v3 somme')]),
]
_e81 = lambda a, n: [-a * n, -a * n if (a, n) == (2, 2) else a + n]
VERIF['81dda1bd'] = [
    (0, [(a, n) for a in pm(2, 9) for n in range(2, 10)], lambda a, n: a * n,
     lambda a, n: _e81(a, n), lambda t, i: i == 1 and t == (2, 2)),
    (1, [(a, n) for a in pm(2, 9) for n in range(-9, -1)], lambda a, n: a * n,
     lambda a, n: _e81(a, n), lambda t, i: i == 1 and t == (-2, -2)),
    (2, [(k, n) for k in pm(1, 9) for n in range(2, 9) if k % 2 != 0], lambda k, n: F(k * n, 2),
     lambda k, n: [F(-k * n, 2), F(-k * n, 2) if (k, n) == (3, 3) else F(k, 2) + n, k * n],
     lambda t, i: i == 1 and t == (3, 3)),
    (3, [(a, n) for a in pm(2, 9) for n in pm(2, 9)], lambda a, n: a * n,
     lambda a, n: _e81(a, n), lambda t, i: i == 1 and t in ((2, 2), (-2, -2))),
]

# --- 45247528 : fonction linéaire et proportionnalité --------------------------------------------
M_45_INV = ('Tu as renversé le rapport : le coefficient est l\'image divisée par le nombre, pas'
            ' l\'inverse.')
M_45_DIFF = ('Tu as soustrait : $f$ est linéaire, l\'image est le nombre **multiplié** par $a$,'
             ' pas augmentée d\'un nombre fixe.')
M_45_PROD = ('Tu as multiplié l\'image par le nombre : puisque l\'image vaut $a$ fois le nombre, on'
             ' **divise**.')
# v0 : colonne n, sauf quand elle ferait tomber l'erreur sur a (n = 1, ou a = n = 2) → colonne q
COL_Q = '(n-1)*(a+n-4)==0'
LOT['45247528'] = [
    (0, 0, [e('{{eval:1/a}}', M_45_INV, 'Rapport renversé (n ÷ f(n))'),
            e('{{if:' + COL_Q + '|{{eval:(a)*(q)-(q)}}|{{eval:(a)*(n)-(n)}}}}', M_45_DIFF,
              'f(n) − n'),
            e('{{if:' + COL_Q + '|{{eval:(a)*(q)*(q)}}|{{eval:(a)*(n)*(n)}}}}', M_45_PROD,
              'f(n) × n')],
     [s(0, {'a': 4, 'n': 2, 'q': 7}, '\\frac{1}{4}', M_45_INV, 'v0 rapport renversé'),
      s(0, {'a': 4, 'n': 2, 'q': 7}, '6', M_45_DIFF, 'v0 f(n) − n'),
      s(0, {'a': 4, 'n': 2, 'q': 7}, '16', M_45_PROD, 'v0 f(n) × n'),
      s(0, {'a': -3, 'n': 1, 'q': 6}, '-108', M_45_PROD, 'v0 n = 1 : f(q) × q'),
      s(0, {'a': 2, 'n': 2, 'q': 7}, '7', M_45_DIFF, 'v0 a = n = 2 : f(q) − q')]),
    (1, 0, [e('{{eval:1/a}}', M_45_INV, 'Rapport renversé (n ÷ f(n))'),
            e('{{eval:(a)*(n)-(n)}}', M_45_DIFF, 'f(n) − n'),
            e('{{eval:(a)*(n)*(n)}}', M_45_PROD, 'f(n) × n')],
     [s(1, {'a': -4, 'n': 3}, '-\\frac{1}{4}', M_45_INV, 'v1 rapport renversé'),
      s(1, {'a': -4, 'n': 3}, '-15', M_45_DIFF, 'v1 f(n) − n'),
      s(1, {'a': -4, 'n': 3}, '-36', M_45_PROD, 'v1 f(n) × n')]),
]
M_45_SANS_X_P = 'Il manque la masse $x$ : le prix payé dépend du nombre de kilogrammes achetés.'
M_45_DIV_P = ('Tu as divisé par le prix d\'un kilogramme : le prix payé est proportionnel à la'
              ' masse, on **multiplie**.')
M_45_PLUS_P = ('Tu as ajouté le prix d\'un kilogramme : le prix payé est proportionnel à la masse,'
               ' il n\'augmente pas d\'un nombre fixe.')
M_45_SANS_X_V = 'Il manque la durée $x$ : la distance parcourue dépend du temps de trajet.'
M_45_DIV_V = ('Tu as divisé par la vitesse : la distance est proportionnelle à la durée, on'
              ' **multiplie**.')
M_45_PLUS_V = ('Tu as ajouté la vitesse : la distance est proportionnelle à la durée, elle'
               ' n\'augmente pas d\'un nombre fixe.')
PRIX = '{{eval:k/10;d}}'
LOT['45247528'] += [
    (2, 0, [e(PRIX, M_45_SANS_X_P, 'Le prix seul, sans x'),
            e('\\frac{x}{' + PRIX + '}', M_45_DIV_P, 'x divisé par le prix'),
            e('x+' + PRIX, M_45_PLUS_P, 'x plus le prix')],
     [s(2, {'k': 25}, '2{,}5', M_45_SANS_X_P, 'v2 prix seul'),
      s(2, {'k': 30}, '\\frac{x}{3}', M_45_DIV_P, 'v2 x divisé par le prix'),
      s(2, {'k': 15}, 'x+1{,}5', M_45_PLUS_P, 'v2 x plus le prix')]),
    (3, 0, [e('{{v}}', M_45_SANS_X_V, 'La vitesse seule, sans x'),
            e('\\frac{x}{ {{v}} }', M_45_DIV_V, 'x divisé par la vitesse'),
            e('x+{{v}}', M_45_PLUS_V, 'x plus la vitesse')],
     [s(3, {'v': 90}, '90', M_45_SANS_X_V, 'v3 vitesse seule'),
      s(3, {'v': 50}, '\\frac{x}{50}', M_45_DIV_V, 'v3 x divisé par la vitesse'),
      s(3, {'v': 130}, '130+x', M_45_PLUS_V, 'v3 x plus la vitesse')]),
]


def _e45v0(a, n, q):
    c = q if (n == 1 or a + n == 4) else n
    return [F(1, a), a * c - c, a * c * c]


VERIF['45247528'] = [
    (0, [(a, n, q) for a in pm(2, 9) for n in range(1, 6) for q in range(6, 11)],
     lambda a, n, q: a, _e45v0, lambda t, i: False),
    (1, [(a, n) for a in pm(2, 9) for n in range(2, 7) if abs(a) != n], lambda a, n: a,
     lambda a, n: [F(1, a), a * n - n, a * n * n], lambda t, i: False),
]
# v2, v3 : réponse k x ; erreurs k (sans x), x / k, x + k : jamais égales entre elles ni à k x

# --- eb04ebf7 : résoudre f(x) = k sur la droite -------------------------------------------------
M_EB_IMAGE = ('Tu as calculé l\'image de $' + K + '$ : on cherche le nombre $x$ qui a pour image $'
              + K + '$.')
M_EB_SIGNE = ('Regarde le signe : le point de la droite d\'ordonnée $' + K + '$ est-il à gauche ou à'
              ' droite de l\'axe des ordonnées ?')
M_EB_K = ('Tu as recopié $' + K + '$ : c\'est l\'ordonnée du point de la droite, on demande son'
          ' **abscisse**.')
# Signe d'abord : m = ±1, l'image vaut z ; m = 1, k vaut z → bascule sur −z (doublon déclaré)
ERR_EB = [e('{{eval:-(z)}}', M_EB_SIGNE, 'Erreur de signe'),
          e('{{if:m*m==1|{{eval:-(z)}}|{{eval:(m)*(m)*(z)}}}}', M_EB_IMAGE,
            'Image de k au lieu de l\'antécédent'),
          e('{{if:m==1|{{eval:-(z)}}|' + K + '}}', M_EB_K, 'k recopié')]
LOT['eb04ebf7'] = [
    (0, 0, ERR_EB,
     [s(0, {'m': 2, 'z': 3}, '12', M_EB_IMAGE, 'v0 image de k'),
      s(0, {'m': 2, 'z': 3}, '-3', M_EB_SIGNE, 'v0 signe'),
      s(0, {'m': 2, 'z': 3}, '6', M_EB_K, 'v0 k recopié')]),
    (1, 0, ERR_EB,
     [s(1, {'m': -3, 'z': -2}, '-18', M_EB_IMAGE, 'v1 image de k'),
      s(1, {'m': -3, 'z': -2}, '2', M_EB_SIGNE, 'v1 signe'),
      s(1, {'m': -3, 'z': -2}, '6', M_EB_K, 'v1 k recopié')]),
]
_eeb = lambda m, z: [-z, -z if m * m == 1 else m * m * z, -z if m == 1 else m * z]
VERIF['eb04ebf7'] = [
    (0, [(m, z) for m in (1, 2, 3) for z in pm(1, 3)], lambda m, z: z, _eeb,
     lambda t, i: i in (1, 2) and t[0] == 1),
    (1, [(m, z) for m in (-1, -2, -3) for z in pm(1, 3)], lambda m, z: z, _eeb,
     lambda t, i: i in (1, 2) and t[0] == -1),
]

# --- 77500c81 : résoudre f(x) ⩽ k sur la droite --------------------------------------------------
SYMB = ['<', '\\leqslant ', '>', '\\geqslant ']


def rel(perm):
    """Symbole d'indice perm[s] (s = 0..3), écrit en {{if:s==…}} comme le modèle."""
    a, b, c, d = (SYMB[i] for i in perm)
    return '{{if:s==0|' + a + '|{{if:s==1|' + b + '|{{if:s==2|' + c + '|' + d + '}}}}}}'


MEME, OPPOSE, BASCULE = (0, 1, 2, 3), (2, 3, 0, 1), (1, 0, 3, 2)
OPP_BASC = (3, 2, 1, 0)  # v1 : sens changé puis strict ↔ large
M_77_SENS0 = ('Tu as inversé le sens : la droite monte, les plus grands nombres $x$ ont les plus'
              ' grandes images.')
M_77_SENS1 = ('Tu as gardé le sens de l\'inégalité : la droite descend, les plus grands nombres $x$'
              ' ont les plus petites images.')
M_77_K = ('Tu as recopié $' + K + '$ : c\'est une ordonnée, la borne cherchée est l\'**abscisse** du'
          ' point de la droite d\'ordonnée $' + K + '$.')
M_77_LARGE = ('Inégalité stricte et large confondues : relis le symbole de l\'inéquation, la borne'
              ' est-elle comprise ?')
LOT['77500c81'] = [
    (0, 0, [e('x' + rel(OPPOSE) + '{{z}}', M_77_SENS0, 'Sens de l\'inégalité inversé'),
            # m = 1 : k vaut z → bascule sur « sens inversé » (doublon déclaré)
            e('{{if:m==1|x' + rel(OPPOSE) + '{{z}}|x' + rel(MEME) + K + '}}', M_77_K,
              'k recopié au lieu de z'),
            e('x' + rel(BASCULE) + '{{z}}', M_77_LARGE, 'Stricte et large confondues')],
     [s(0, {'m': 2, 's': 1, 'z': 1}, 'x\\geqslant 1', M_77_SENS0, 'v0 sens inversé'),
      s(0, {'m': 2, 's': 1, 'z': 1}, 'x\\leqslant 2', M_77_K, 'v0 k recopié'),
      s(0, {'m': 2, 's': 1, 'z': 1}, 'x<1', M_77_LARGE, 'v0 stricte au lieu de large')]),
    (1, 0, [e('x' + rel(MEME) + '{{z}}', M_77_SENS1, 'Sens de l\'inégalité gardé'),
            e('x' + rel(OPPOSE) + K, M_77_K, 'k recopié au lieu de z'),
            e('x' + rel(OPP_BASC) + '{{z}}', M_77_LARGE, 'Stricte et large confondues')],
     [s(1, {'m': -2, 's': 3, 'z': 1}, 'x\\geqslant 1', M_77_SENS1, 'v1 sens gardé'),
      s(1, {'m': -2, 's': 3, 'z': 1}, 'x\\leqslant -2', M_77_K, 'v1 k recopié'),
      s(1, {'m': -1, 's': 0, 'z': 2}, 'x\\geqslant 2', M_77_LARGE, 'v1 large au lieu de stricte')]),
]
# Inégalité « x R b » vue comme (indice du symbole, borne) : égalité de valeur = même couple
VERIF['77500c81'] = [
    (0, [(m, z, s_) for m in (1, 2, 3) for z in pm(1, 3) for s_ in range(4)],
     lambda m, z, s_: (MEME[s_], z),
     lambda m, z, s_: [(OPPOSE[s_], z), (OPPOSE[s_], z) if m == 1 else (MEME[s_], m * z),
                       (BASCULE[s_], z)],
     lambda t, i: i == 1 and t[0] == 1),
    (1, [(m, z, s_) for m in (-1, -2, -3) for z in pm(1, 3) for s_ in range(4)],
     lambda m, z, s_: (OPPOSE[s_], z),
     lambda m, z, s_: [(MEME[s_], z), (OPPOSE[s_], m * z), (OPP_BASC[s_], z)],
     lambda t, i: False),
]

# --- 19889310 : proportionnalité, graphique et Thalès (v1 : ordonnée de B) -------------------------
M_19_DIV = ('Tu as multiplié sans diviser : le produit en croix de l\'égalité de Thalès se termine'
            ' par une division.')
M_19_INV = ('Tu as renversé un rapport : dans l\'égalité de Thalès, les longueurs du petit triangle'
            ' sont toutes du même côté.')
M_19_ADD = ('Tu as ajouté le même écart : la situation est proportionnelle, on multiplie, on'
            ' n\'ajoute pas.')
LOT['19889310'] = [
    (1, 0, [e('{{eval:(q)*(r)}}', M_19_DIV, 'q × r sans diviser par p'),
            # p = q (pente 1) : les deux valent r → bascule sur q × r (doublon déclaré)
            e('{{if:p==q|{{eval:(q)*(r)}}|{{eval:(p)*(r)/(q)}}}}', M_19_INV,
              'Rapport inversé (p × r ÷ q)'),
            e('{{if:p==q|{{eval:(q)*(r)}}|{{eval:(q)+(r)-(p)}}}}', M_19_ADD,
              'Raisonnement additif q + (r − p)')],
     [s(1, {'p': 2, 'q': 3, 'r': 5}, '15', M_19_DIV, 'v1 q × r'),
      s(1, {'p': 2, 'q': 3, 'r': 5}, '\\frac{10}{3}', M_19_INV, 'v1 rapport inversé'),
      s(1, {'p': 2, 'q': 3, 'r': 5}, '6', M_19_ADD, 'v1 additif')]),
]
VERIF['19889310'] = [
    (1, [(p, q, r) for p in (2, 4, 5) for q in range(1, 5) for r in range(3, 10)
         if r >= p + 2 and F(q * r, p) <= 12],
     lambda p, q, r: F(q * r, p),
     lambda p, q, r: [q * r, q * r if p == q else F(p * r, q), q * r if p == q else q + r - p],
     lambda t, i: (i in (1, 2) and t[0] == t[1]) or (i == 1 and t[:2] == (4, 2))),
]


def verifier():
    """Énumère tous les tirages : une erreur ne vaut JAMAIS la bonne réponse, ni une erreur écrite
    avant elle hors des doublons déclarés."""
    problemes = []
    for id8, cas in VERIF.items():
        for vi, tirages, bonne, erreurs, permis in cas:
            vues = set()
            for t in tirages:
                juste, errs = bonne(*t), erreurs(*t)
                for i, x in enumerate(errs):
                    if x == juste:
                        problemes.append('%s v%d %s erreur %d = bonne réponse' % (id8, vi, t, i + 1))
                    elif x in errs[:i]:
                        if permis(t, i):
                            vues.add(i)
                        else:
                            problemes.append('%s v%d %s erreur %d' % (id8, vi, t, i + 1))
            print('%s v%d : %d tirages énumérés, doublons déclarés rencontrés : %s'
                  % (id8, vi, len(tirages), sorted(i + 1 for i in vues) or 'aucune'))
    if problemes:
        sys.exit('Erreurs qui valent la bonne réponse ou une autre erreur :\n' + '\n'.join(problemes))


def appliquer(id8, travaux):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    specs = [x for x in m['testSpecs'] if not x['description'].startswith(PREFIXE)]
    for vi, ci, erreurs, nouvelles in travaux:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
        specs += nouvelles
    m['testSpecs'] = specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


verifier()
for id8, travaux in LOT.items():
    appliquer(id8, travaux)
print(len(LOT), 'modèles complétés dans', DOSSIER)
