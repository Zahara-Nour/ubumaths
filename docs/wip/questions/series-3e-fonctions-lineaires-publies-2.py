"""Ajoute les erreurs prévues (et leurs specs) à 10 des 15 modèles publiés repris dans les séries du
chantier series-3e-fonctions-lineaires, exportés de la prod dans
scripts/questions/3-series-fonctions-lineaires-publies/ (`export-question-templates.ts`) ;
les 5 autres sont l'affaire d'un autre script.

Même démarche que series-3e-statistiques-publies.py : seules les cases listées reçoivent des
erreurs ; ni les variables, ni les conditions, ni les specs d'origine ne changent. Le juge
compare la valeur : chaque erreur est confrontée à la bonne réponse et aux autres erreurs de sa
case sur TOUS les tirages (énumération exhaustive des variables, en fractions exactes).

Écartées parce qu'elles valent la bonne réponse (ou une autre erreur) sur tous les tirages :
- 290dcf6f v2 (50 %) « baisse au lieu de hausse » : a × 0,5 est aussi le montant de la hausse,
  gardé seul ;
- 24f7a007 v3 (50 %) « montant de la baisse seul » : c'est le nouveau prix ;
- 570a6e6b : « quotient de la colonne voisine » vaut la bonne réponse dès que le tableau est
  proportionnel (moitié des tirages) → remplacé par le produit nombre × prix (multiplié au lieu
  de diviser) ; en v1, case 1, la durée vaut toujours 1 : le produit est la bonne réponse, la
  case garde deux erreurs (quotient inversé, différence) ;
- ef08a256 v0 (10 %) « x ÷ taux » : x ÷ 10 est la réduction → remplacé par le prix payé donné à
  la place de la réduction ; v2 (50 %) « prix payé à la place de la réduction » et « réduction
  recopiée » (la réduction et le prix payé sont égaux) : ces deux cases gardent deux erreurs.

Bascules (règle du chantier : jamais une erreur qui vaut la bonne réponse, même sur un seul
tirage). Sur les tirages en cause, l'erreur prend la valeur d'une erreur écrite AVANT elle
(doublon déclaré : le message de la première, vrai pour cette valeur, l'emporte) :
- 290dcf6f « a + b » quand a = 100 → valeur de « hausse seule », placée avant ;
- 24f7a007 « a − b » quand a = 100 → valeur de « hausse au lieu de baisse », placée avant ;
- ccb51039 v1 « P + t », 76f5f143 v1 « P − t » quand P = 100 → valeur de « P × t/100 » ;
- 76f5f143 v0 « t/100 » quand t = 50 → valeur de « 1 + t/100 », placée avant ;
- 570a6e6b « différence » quand elle vaut le quotient (v0 : quotient 2, nombre 2) → valeur du
  quotient inversé ;
- ef08a256 v1 quand x = 100 : « 25 € de réduction » → valeur de « x ÷ 25 », placée avant ;
  « x − 25 » → valeur de « réduction ajoutée ».
Le script vérifie, avant d'écrire, sur TOUS les tirages (énumération exhaustive, fractions
exactes, réponses et erreurs lues dans les gabarits) qu'aucune erreur ne vaut la bonne réponse ;
sinon il s'arrête sans rien écrire.
Deux erreurs de même valeur sur un seul tirage (la première écrite donne son message) :
d727be44 v0 a = 200, K = 200 (augmentation en euros = 200 = K) ; v1 a = 100, K = 50.

Écart voulu à la phase 0 : d727be44 v1 (baisse) prend la différence a − b (la baisse en euros,
positive) et non b − a, qu'aucun élève n'écrit négative.
ae7a332e « premier nombre de la deuxième ligne » (b) vaut le coefficient inversé a/b quand
a = b² (a = 4, b = 2 ; a = 9, b = 3) : sur ces tirages, l'erreur prend l'autre nombre de la
deuxième ligne (b × c), même message.

4f599434 garde l'avertissement « aucune erreur prévue » sur ses variations 0 et 2 : hors de la
phase 0 (seule la variation 1 est reprise dans les séries).

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »).

Usage : python3 docs/wip/questions/series-3e-fonctions-lineaires-publies-2.py scripts/questions/3-series-fonctions-lineaires-publies
"""
import json
import os
import re
import sys
from fractions import Fraction
from itertools import product
from math import gcd

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '

# Messages réécrits à la résolution : la spec les nomme sous leur forme réécrite.
REECRITURES = [
    ('{ 35 }', '{35}'),
]


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    return texte


def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': rw(message)}}


def sub(message, **valeurs):
    """Message tel que résolu pour la spec : {{nom}} remplacé par sa valeur."""
    for k, v in valeurs.items():
        message = message.replace('{{' + k + '}}', str(v))
    return message


# id8 → [(variation, case, [erreurs], [specs])]
LOT = {}

# --- 290dcf6f : augmentation de b % (sans coefficient) ---------------------------------------------
M_29_NB = 'Tu as ajouté ${{b}}$ comme un nombre : il faut ajouter ${{b}}~\\%$ de ${{a}}$.'
M_29_SEULE = 'Tu as calculé l\'augmentation seule : il faut encore l\'ajouter au prix de départ.'
M_29_SENS = 'Tu as calculé une baisse : le prix augmente, l\'augmentation s\'ajoute au prix de départ.'
E_29_NB = e('{{if:a==100|{{eval:a*b/100}}|{{eval:a+b}}}}', M_29_NB, 'Pourcentage ajouté comme un nombre')
E_29_SEULE = e('{{eval:a*b/100}}', M_29_SEULE, 'Montant de la hausse seul')
E_29_SENS = e('{{eval:a*(1-b/100)}}', M_29_SENS, 'Baisse au lieu de hausse')
LOT['290dcf6f'] = []
for vi, b in enumerate((10, 20, 50, 100)):
    v = {'a1': 15, 'a': 150, 'b': b}
    erreurs = [E_29_SEULE, E_29_NB] + ([] if b == 50 else [E_29_SENS])
    specs = [s(vi, v, str(150 + b), sub(M_29_NB, a=150, b=b), 'v%d %d + %d' % (vi, 150, b)),
             s(vi, v, str(150 * b // 100), M_29_SEULE, 'v%d hausse seule' % vi)]
    if b != 50:
        specs.append(s(vi, v, str(150 - 150 * b // 100), M_29_SENS, 'v%d baisse' % vi))
    LOT['290dcf6f'].append((vi, 0, erreurs, specs))

# --- 24f7a007 : diminution de b % (sans coefficient) -----------------------------------------------
M_24_NB = 'Tu as enlevé ${{b}}$ comme un nombre : il faut enlever ${{b}}~\\%$ de ${{a}}$.'
M_24_SEULE = 'Tu as calculé la baisse seule : il faut encore l\'enlever du prix de départ.'
M_24_SENS = 'Tu as calculé une hausse : le prix diminue, la baisse s\'enlève du prix de départ.'
E_24_NB = e('{{if:a==100|{{eval:a*(1+b/100)}}|{{eval:a-b}}}}', M_24_NB, 'Pourcentage enlevé comme un nombre')
E_24_SEULE = e('{{eval:a*b/100}}', M_24_SEULE, 'Montant de la baisse seul')
E_24_SENS = e('{{eval:a*(1+b/100)}}', M_24_SENS, 'Hausse au lieu de baisse')
LOT['24f7a007'] = []
for vi, b in enumerate((10, 20, 30, 50)):
    v = {'a1': 15, 'a': 150, 'b': b}
    erreurs = [E_24_SENS, E_24_NB] + ([] if b == 50 else [E_24_SEULE])
    specs = [s(vi, v, str(150 - b), sub(M_24_NB, a=150, b=b), 'v%d %d − %d' % (vi, 150, b))]
    if b != 50:
        specs.append(s(vi, v, str(150 * b // 100), M_24_SEULE, 'v%d baisse seule' % vi))
    specs.append(s(vi, v, str(150 + 150 * b // 100), M_24_SENS, 'v%d hausse' % vi))
    LOT['24f7a007'].append((vi, 0, erreurs, specs))

# --- ccb51039 : augmentation et coefficient multiplicateur ----------------------------------------
M_CC_PART = ('Multiplier par ce nombre donne seulement ${{t}}~\\%$ de la quantité : il faut encore'
             ' ajouter $1$.')
M_CC_UNPLUS = 'Tu as ajouté ${{t}}$ à $1$ : un pourcentage se divise d\'abord par $100$.'
M_CC_HAUSSE = 'C\'est l\'augmentation seule : il faut encore l\'ajouter au prix de départ.'
M_CC_NB = ('Tu as ajouté ${{t}}$ euros : il faut ajouter ${{t}}~\\%$ du prix, ou multiplier par le'
           ' coefficient multiplicateur.')
M_CC_BAISSE = ('Tu as calculé une baisse : augmenter, c\'est multiplier par un coefficient plus grand'
               ' que $1$.')
M_CC_K = ('Tu as donné la quantité finale en pourcentage de la quantité de départ : l\'augmentation'
          ' est ce qui dépasse $100~\\%$.')
M_CC_X = ('Tu as recopié le coefficient : écris-le en pourcentage, puis regarde de combien il dépasse'
          ' $100~\\%$.')
M_CC_DEC = ('Tu as trouvé ce qu\'on ajoute à $1$, en nombre décimal : il reste à l\'écrire en'
            ' pourcentage.')
V_CC0 = {'t': 15}
V_CC1 = {'t': 20, 'j': 12, 'P': 120}
V_CC2 = {'K': 135, 'x': '1.35'}
LOT['ccb51039'] = [
    (0, 0, [e('{{eval:t/100;d}}', M_CC_PART, 'Le 1 oublié'),
            e('{{eval:1+t}}', M_CC_UNPLUS, 'Pourcentage ajouté à 1 sans diviser par 100')],
     [s(0, V_CC0, '0,15', sub(M_CC_PART, t=15), 'v0 0,15'),
      s(0, V_CC0, '16', sub(M_CC_UNPLUS, t=15), 'v0 1 + 15')]),
    (1, 0, [e('{{eval:P*t/100;d}}', M_CC_HAUSSE, 'Augmentation seule'),
            e('{{if:P==100|{{eval:P*t/100;d}}|{{eval:P+t}}}}', M_CC_NB, 'Pourcentage ajouté comme un nombre'),
            e('{{eval:P*(1-t/100);d}}', M_CC_BAISSE, 'Baisse au lieu de hausse')],
     [s(1, V_CC1, '24', M_CC_HAUSSE, 'v1 hausse seule'),
      s(1, V_CC1, '140', sub(M_CC_NB, t=20), 'v1 120 + 20'),
      s(1, V_CC1, '96', M_CC_BAISSE, 'v1 baisse')]),
    (2, 0, [e('{{K}}', M_CC_K, 'Le coefficient en pourcentage'),
            e('{{x}}', M_CC_X, 'Coefficient recopié'),
            e('{{eval:(K-100)/100;d}}', M_CC_DEC, 'Pas multiplié par 100')],
     [s(2, V_CC2, '135', M_CC_K, 'v2 135'),
      s(2, V_CC2, '1,35', M_CC_X, 'v2 1,35'),
      s(2, V_CC2, '0,35', M_CC_DEC, 'v2 0,35')]),
]

# --- 76f5f143 : diminution et coefficient multiplicateur ------------------------------------------
M_76_PART = ('Multiplier par ce nombre donne la baisse seule, pas ce qui reste : il faut l\'enlever'
             ' à $1$.')
M_76_PLUS = ('Ce coefficient est plus grand que $1$ : il augmente la quantité au lieu de la'
             ' diminuer.')
M_76_BAISSE = 'C\'est la baisse seule : il faut encore l\'enlever du prix de départ.'
M_76_NB = ('Tu as enlevé ${{t}}$ euros : il faut enlever ${{t}}~\\%$ du prix, ou multiplier par le'
           ' coefficient multiplicateur.')
M_76_HAUSSE = ('Tu as calculé une hausse : diminuer, c\'est multiplier par un coefficient plus petit'
               ' que $1$.')
M_76_K = ('Tu as donné ce qui reste, en pourcentage de la quantité de départ : la baisse est ce qui'
          ' manque pour aller jusqu\'à $100~\\%$.')
M_76_X = ('Tu as recopié le coefficient : écris-le en pourcentage, puis regarde ce qui manque pour'
          ' aller jusqu\'à $100~\\%$.')
M_76_DEC = ('Tu as trouvé ce qu\'on enlève à $1$, en nombre décimal : il reste à l\'écrire en'
            ' pourcentage.')
V_760 = {'t': 20}
V_761 = {'t': 20, 'j': 12, 'P': 120}
V_762 = {'K': 85, 'x': '0.85'}
LOT['76f5f143'] = [
    (0, 0, [e('{{eval:1+t/100;d}}', M_76_PLUS, 'Coefficient d\'augmentation'),
            e('{{if:t==50|{{eval:1+t/100;d}}|{{eval:t/100;d}}}}', M_76_PART,
              'La baisse au lieu de ce qui reste')],
     [s(0, V_760, '0,2', M_76_PART, 'v0 0,2'),
      s(0, V_760, '1,2', M_76_PLUS, 'v0 1,2')]),
    (1, 0, [e('{{eval:P*t/100;d}}', M_76_BAISSE, 'Baisse seule'),
            e('{{if:P==100|{{eval:P*t/100;d}}|{{eval:P-t}}}}', M_76_NB, 'Pourcentage enlevé comme un nombre'),
            e('{{eval:P*(1+t/100);d}}', M_76_HAUSSE, 'Hausse au lieu de baisse')],
     [s(1, V_761, '24', M_76_BAISSE, 'v1 baisse seule'),
      s(1, V_761, '100', sub(M_76_NB, t=20), 'v1 120 − 20'),
      s(1, V_761, '144', M_76_HAUSSE, 'v1 hausse')]),
    (2, 0, [e('{{K}}', M_76_K, 'Ce qui reste'),
            e('{{x}}', M_76_X, 'Coefficient recopié'),
            e('{{eval:(100-K)/100;d}}', M_76_DEC, 'Pas multiplié par 100')],
     [s(2, V_762, '85', M_76_K, 'v2 85'),
      s(2, V_762, '0,85', M_76_X, 'v2 0,85'),
      s(2, V_762, '0,15', M_76_DEC, 'v2 0,15')]),
]

# --- d727be44 : retrouver le coefficient multiplicateur -------------------------------------------
M_D7_HAUSSE = ('C\'est l\'augmentation en euros : on cherche le nombre par lequel on multiplie le prix'
               ' de départ.')
M_D7_BAISSE = ('C\'est la baisse en euros : on cherche le nombre par lequel on multiplie le prix de'
               ' départ.')
M_D7_INV = ('Tu as divisé le prix de départ par le nouveau prix : le coefficient se calcule dans'
            ' l\'autre sens.')
M_D7_POURCENT = ('Tu as écrit le résultat en pourcentage : le coefficient multiplicateur est le'
                 ' quotient lui-même, sans le multiplier par $100$.')
V_D70 = {'K': 125, 'j': 4, 'a': 80, 'b': 100}
V_D71 = {'K': 75, 'j': 4, 'a': 80, 'b': 60}
LOT['d727be44'] = [
    (0, 0, [e('{{eval:b-a}}', M_D7_HAUSSE, 'Augmentation en euros'),
            e('\\dfrac{ {{a}} }{ {{b}} }', M_D7_INV, 'Quotient inversé'),
            e('{{K}}', M_D7_POURCENT, 'Quotient multiplié par 100')],
     [s(0, V_D70, '20', M_D7_HAUSSE, 'v0 augmentation 20'),
      s(0, V_D70, '0,8', M_D7_INV, 'v0 80 ÷ 100'),
      s(0, V_D70, '125', M_D7_POURCENT, 'v0 125')]),
    (1, 0, [e('{{eval:a-b}}', M_D7_BAISSE, 'Baisse en euros'),
            e('\\dfrac{ {{a}} }{ {{b}} }', M_D7_INV, 'Quotient inversé'),
            e('{{K}}', M_D7_POURCENT, 'Quotient multiplié par 100')],
     [s(1, V_D71, '20', M_D7_BAISSE, 'v1 baisse 20'),
      s(1, V_D71, '\\frac{4}{3}', M_D7_INV, 'v1 80 ÷ 60'),
      s(1, V_D71, '75', M_D7_POURCENT, 'v1 75')]),
]

# --- ae7a332e : coefficient de proportionnalité d'un tableau --------------------------------------
M_AE_INV = ('Tu as divisé dans le mauvais sens : le coefficient multiplie les nombres de la première'
            ' ligne pour donner ceux de la deuxième.')
M_AE_DIFF = ('Tu as calculé une différence : dans un tableau de proportionnalité, on passe d\'une'
             ' ligne à l\'autre en multipliant, pas en ajoutant.')
M_AE_COPIE = ('Tu as recopié un nombre du tableau : le coefficient est le nombre par lequel on'
              ' multiplie la première ligne pour obtenir la deuxième.')
V_AE = {'a': 3, 'b': 5, 'c': 4}
V_AE_CARRE = {'a': 4, 'b': 2, 'c': 3}  # a = b² : a/b = b, l'erreur prend b × c
LOT['ae7a332e'] = [
    (0, 0, [e('\\dfrac{ {{a}} }{ {{b}} }', M_AE_INV, 'Coefficient inversé'),
            e('{{eval:b-a}}', M_AE_DIFF, 'Différence au lieu du quotient'),
            e('{{if:a==b*b|{{eval:b*c}}|{{b}}}}', M_AE_COPIE,
              'Nombre de la deuxième ligne recopié')],
     [s(0, V_AE, '\\frac{3}{5}', M_AE_INV, 'coefficient inversé'),
      s(0, V_AE, '2', M_AE_DIFF, 'différence 5 − 3'),
      s(0, V_AE, '5', M_AE_COPIE, 'b recopié'),
      s(0, V_AE_CARRE, '6', M_AE_COPIE, 'a = b² : b × c recopié')]),
]

# --- 44a3062b : quatrième proportionnelle ---------------------------------------------------------
M_44_CROIX = ('Produit en croix mal posé : on multiplie les deux nombres placés en diagonale, puis on'
              ' divise par le troisième.')
M_44_ADD = ('Tu as additionné : dans un tableau de proportionnalité, on passe d\'une ligne à l\'autre'
            ' en multipliant, pas en ajoutant.')
M_44_COPIE = ('Tu as recopié le nombre de la même ligne : il faut le calculer avec le produit en'
              ' croix.')
V_44 = {'a': 4, 'b': 5, 'c': 3}  # ac/b = 12/5 ; ac/b dans le tableau des v2, v3
E_44_01 = [e('\\dfrac{ {{eval:b*c}} }{ {{a}} }', M_44_CROIX, 'Produit en croix mal posé'),
           e('{{eval:a+c-b}}', M_44_ADD, 'Écart ajouté'),
           e('{{c}}', M_44_COPIE, 'Nombre de la même ligne recopié')]
E_44_23 = [e('\\dfrac{ {{eval:b*b}} }{ {{a}} }', M_44_CROIX, 'Produit en croix mal posé'),
           e('\\dfrac{ {{eval:b*b+a*c-b*c}} }{ {{b}} }', M_44_ADD, 'Écart ajouté'),
           e('{{b}}', M_44_COPIE, 'Nombre de la même ligne recopié')]
LOT['44a3062b'] = []
for vi in (0, 1):
    LOT['44a3062b'].append((vi, 0, E_44_01, [
        s(vi, V_44, '\\frac{15}{4}', M_44_CROIX, 'v%d 5 × 3 ÷ 4' % vi),
        s(vi, V_44, '2', M_44_ADD, 'v%d 4 + 3 − 5' % vi),
        s(vi, V_44, '3', M_44_COPIE, 'v%d 3 recopié' % vi)]))
for vi in (2, 3):
    LOT['44a3062b'].append((vi, 0, E_44_23, [
        s(vi, V_44, '\\frac{25}{4}', M_44_CROIX, 'v%d 5 × 5 ÷ 4' % vi),
        s(vi, V_44, '\\frac{22}{5}', M_44_ADD, 'v%d 5 + 12/5 − 3' % vi),
        s(vi, V_44, '5', M_44_COPIE, 'v%d 5 recopié' % vi)]))

# --- 570a6e6b : reconnaître la proportionnalité par les quotients ---------------------------------
M_57_INV = {0: 'Tu as divisé le nombre de cahiers par le prix : la ligne demande prix ÷ nombre.',
            1: 'Tu as divisé la durée par la distance : la ligne demande distance ÷ durée.'}
M_57_DIFF = {0: 'Tu as soustrait le nombre de cahiers au prix : la ligne demande prix ÷ nombre.',
             1: 'Tu as soustrait la durée à la distance : la ligne demande distance ÷ durée.'}
M_57_PROD = {0: 'Tu as multiplié le prix par le nombre de cahiers : la ligne demande prix ÷ nombre.',
             1: 'Tu as multiplié la distance par la durée : la ligne demande distance ÷ durée.'}


def v57(vi, k, o, w, c, x1, x2, x3):
    pas = 1 if vi == 0 else 10
    sg = 2 * w - 3
    ks = [k + (1 - o) * pas * sg * (1 if c == i else 0) for i in (1, 2, 3)]
    v = {'k': k, 'o': o, 'w': w, 'sg': sg, 'c': c, 'r': 1 - o,
         'k1': ks[0], 'k2': ks[1], 'k3': ks[2], 'x1': x1, 'x2': x2, 'x3': x3,
         'y1': ks[0] * x1, 'y2': ks[1] * x2, 'y3': ks[2] * x3}
    if vi == 1:
        v['kk'] = k // 10
    return v


LOT['570a6e6b'] = []
for vi, v in ((0, v57(0, 4, 0, 2, 2, 3, 5, 9)), (1, v57(1, 60, 0, 1, 3, 1, 2, 4))):
    justes = [str(v['k1']), str(v['k2']), str(v['k3']), str(v['r'])]
    for ci in range(3):
        n = str(ci + 1)
        kx, x = v['k' + n], v['x' + n]
        erreurs = [e('\\dfrac{ {{x' + n + '}} }{ {{y' + n + '}} }', M_57_INV[vi], 'Quotient inversé'),
                   e('{{if:y' + n + '-x' + n + '==k' + n + '|\\dfrac{ {{x' + n + '}} }{ {{y' + n + '}} }|{{eval:y' + n + '-x' + n + '}}}}', M_57_DIFF[vi], 'Différence au lieu du quotient')]
        avec_produit = not (vi == 1 and ci == 0)
        if avec_produit:
            erreurs.append(e('{{eval:y' + n + '*x' + n + '}}', M_57_PROD[vi], 'Produit au lieu du quotient'))

        def rep(val, ci=ci):
            r = list(justes)
            r[ci] = val
            return r
        specs = [s(vi, v, rep('\\frac{1}{%d}' % kx), M_57_INV[vi], 'v%d case %s inversé' % (vi, n)),
                 s(vi, v, rep(str(kx * x - x)), M_57_DIFF[vi], 'v%d case %s différence' % (vi, n))]
        if avec_produit:
            specs.append(s(vi, v, rep(str(kx * x * x)), M_57_PROD[vi], 'v%d case %s produit' % (vi, n)))
        LOT['570a6e6b'].append((vi, ci, erreurs, specs))

# --- 4f599434 : t % de c --------------------------------------------------------------------------
M_4F_FOIS = 'Tu as multiplié par ${{t}}$ : prendre ${{t}}~\\%$, c\'est multiplier par $\\dfrac{ {{t}} }{100}$.'
M_4F_DIV = 'Tu as divisé par ${{t}}$ : prendre ${{t}}~\\%$, c\'est multiplier par $\\dfrac{ {{t}} }{100}$.'
M_4F_UN = 'Tu as calculé $1~\\%$ de ${{c}}$ : il en faut ${{t}}$ fois plus.'
V_4F = {'t': 35, 'j': 6, 'c': 120}
LOT['4f599434'] = [
    (1, 0, [e('{{eval:t*c}}', M_4F_FOIS, 'Multiplié par t sans diviser par 100'),
            e('\\dfrac{ {{c}} }{ {{t}} }', M_4F_DIV, 'c ÷ t'),
            e('{{eval:c/100;d}}', M_4F_UN, '1 % au lieu de t %')],
     [s(1, V_4F, '4200', sub(M_4F_FOIS, t=35), 'v1 35 × 120'),
      s(1, V_4F, '\\frac{24}{7}', sub(M_4F_DIV, t=35), 'v1 120 ÷ 35'),
      s(1, V_4F, '1,2', sub(M_4F_UN, t=35, c=120), 'v1 1 % de 120')]),
]

# --- ef08a256 : réduction et prix payé ------------------------------------------------------------
M_EF_TAUX = 'Tu as pris le pourcentage pour un montant : la réduction est ce pourcentage du prix.'
M_EF_DIVTAUX = 'Tu as divisé le prix par le pourcentage : prendre un pourcentage, c\'est multiplier par lui puis diviser par $100$.'
M_EF_PAYE = 'C\'est le prix payé : la réduction est ce qu\'on enlève au prix.'
M_EF_AJOUT = 'Tu as ajouté la réduction : pendant les soldes, elle s\'enlève du prix.'
M_EF_RED = 'C\'est la réduction : le prix payé est ce qui reste une fois la réduction enlevée.'
M_EF_MOINS = 'Tu as enlevé le pourcentage comme un nombre : c\'est la réduction qu\'il faut enlever du prix.'
LOT['ef08a256'] = []
for vi, tau, x in ((0, 10, 45), (1, 25, 60), (2, 50, 70)):
    v = {'x': x}
    red = tau * x / 100
    fr = lambda q: ('%g' % q).replace('.', ',')
    e_taux = e(('{{if:x==100|\\dfrac{ {{x}} }{25}|25}}' if tau == 25 else str(tau)), M_EF_TAUX, 'Pourcentage pris pour un montant')
    e_div = e('\\dfrac{ {{x}} }{%d}' % tau, M_EF_DIVTAUX, 'Prix divisé par le pourcentage')
    e_paye = e('{{eval:x-%d*x/100;d}}' % tau, M_EF_PAYE, 'Prix payé à la place de la réduction')
    e_ajout = e('{{eval:x+%d*x/100;d}}' % tau, M_EF_AJOUT, 'Réduction ajoutée')
    e_red = e('{{eval:%d*x/100;d}}' % tau, M_EF_RED, 'Réduction recopiée')
    e_moins = e(('{{if:x==100|{{eval:x+25*x/100;d}}|{{eval:x-25}}}}' if tau == 25 else '{{eval:x-%d}}' % tau), M_EF_MOINS, 'Pourcentage enlevé comme un nombre')
    juste = [fr(red), fr(x - red)]
    s_taux = s(vi, v, [str(tau), juste[1]], M_EF_TAUX, 'v%d réduction %d' % (vi, tau))
    s_div = s(vi, v, ['\\frac{%d}{%d}' % (x, tau), juste[1]], M_EF_DIVTAUX, 'v%d %d ÷ %d' % (vi, x, tau))
    s_paye = s(vi, v, [fr(x - red), juste[1]], M_EF_PAYE, 'v%d prix payé en réduction' % vi)
    s_ajout = s(vi, v, [juste[0], fr(x + red)], M_EF_AJOUT, 'v%d réduction ajoutée' % vi)
    s_red = s(vi, v, [juste[0], fr(red)], M_EF_RED, 'v%d réduction recopiée' % vi)
    s_moins = s(vi, v, [juste[0], str(x - tau)], M_EF_MOINS, 'v%d %d − %d' % (vi, x, tau))
    if tau == 10:
        LOT['ef08a256'].append((vi, 0, [e_taux, e_paye], [s_taux, s_paye]))
        LOT['ef08a256'].append((vi, 1, [e_ajout, e_red, e_moins], [s_ajout, s_red, s_moins]))
    elif tau == 25:
        LOT['ef08a256'].append((vi, 0, [e_div, e_paye, e_taux], [s_taux, s_div, s_paye]))
        LOT['ef08a256'].append((vi, 1, [e_ajout, e_red, e_moins], [s_ajout, s_red, s_moins]))
    else:
        LOT['ef08a256'].append((vi, 0, [e_taux, e_div], [s_taux, s_div]))
        LOT['ef08a256'].append((vi, 1, [e_ajout, e_moins], [s_ajout, s_moins]))

# --- Vérification : aucune erreur ne vaut la bonne réponse, sur aucun tirage ----------------------
# Tirages énumérés en entier (mêmes variables que les modèles) ; réponses et erreurs lues dans les
# gabarits par un petit évaluateur ({{var}}, {{eval:…}}, {{if:…|…|…}}, \dfrac{ … }{ … }).


def ent(*noms_valeurs):
    return {k: Fraction(v) for k, v in noms_valeurs}


def t_29(b):
    return [ent(('a1', a1), ('a', 10 * a1), ('b', b)) for a1 in range(2, 21)]


def t_coef(ts):
    return [ent(('t', t), ('j', j), ('P', 10 * j)) for t in ts for j in range(2, 31)]


def t_57(vi):
    out = []
    ks = range(3, 9) if vi == 0 else [10 * kk for kk in range(4, 10)]
    xs = ((range(2, 5), range(5, 8), range(8, 11)) if vi == 0
          else ([1], range(2, 4), range(4, 6)))
    for k, o, w, c, x1, x2, x3 in product(ks, (0, 1), (1, 2), (1, 2, 3), *xs):
        v = v57(vi, k, o, w, c, x1, x2, x3)
        out.append({n: Fraction(z) for n, z in v.items()})
    return out


T44 = [ent(('a', a), ('b', b), ('c', c)) for a in range(2, 10) for b in range(2, 10)
       if gcd(a, b) == 1 for c in range(2, 10) if gcd(c, b) == 1 and c != a]
TIRAGES = {
    '290dcf6f': {vi: t_29(b) for vi, b in enumerate((10, 20, 50, 100))},
    '24f7a007': {vi: t_29(b) for vi, b in enumerate((10, 20, 30, 50))},
    'ccb51039': {0: [ent(('t', t)) for t in (5, 7, 10, 15, 20, 25, 40, 50, 100)],
                 1: t_coef((10, 20, 30, 5, 15, 25)),
                 2: [ent(('K', K), ('x', Fraction(K, 100)))
                     for K in (103, 108, 112, 115, 125, 135, 140, 160)]},
    '76f5f143': {0: [ent(('t', t)) for t in (5, 10, 15, 20, 25, 30, 40, 50, 75)],
                 1: t_coef((10, 20, 30, 5, 15, 25)),
                 2: [ent(('K', K), ('x', Fraction(K, 100)))
                     for K in (97, 92, 85, 80, 75, 65, 60, 40)]},
    'd727be44': {vi: [ent(('K', K), ('j', j), ('a', 20 * j), ('b', Fraction(20 * j * K, 100)))
                      for K in Ks for j in range(2, 13)]
                 for vi, Ks in ((0, (110, 120, 125, 150, 200)), (1, (50, 60, 75, 80, 90)))},
    'ae7a332e': {0: [ent(('a', a), ('b', b), ('c', c)) for a in range(2, 10)
                     for b in range(2, 10) if b % a for c in range(2, 10)]},
    '44a3062b': {vi: T44 for vi in range(4)},
    '570a6e6b': {vi: t_57(vi) for vi in (0, 1)},
    '4f599434': {1: [ent(('t', t), ('j', j), ('c', 20 * j))
                     for t in (5, 15, 30, 35, 45, 60) for j in range(2, 16)]},
    'ef08a256': {0: [ent(('x', x)) for x in range(20, 91) if x % 5 == 0],
                 1: [ent(('x', x)) for x in range(40, 121) if x % 4 == 0],
                 2: [ent(('x', x)) for x in range(20, 81)]},
}

INTERIEUR = re.compile(r'\{\{((?:(?!\{\{|\}\}).)*)\}\}')


def calcule(expr, v):
    expr = re.sub(r'\\dfrac\{(.*?)\}\{(.*?)\}', r'((\1)/(\2))', expr)
    return eval(expr, {'__builtins__': {}}, dict(v))


def valeur(gabarit, v):
    while True:
        m = INTERIEUR.search(gabarit)
        if not m:
            return calcule(gabarit, v)
        dedans = m.group(1)
        if dedans.startswith('eval:'):
            r = calcule(dedans[5:].split(';')[0], v)
        elif dedans.startswith('if:'):
            cond, oui, non = dedans[3:].split('|')
            r = calcule(oui if calcule(cond, v) else non, v)
        else:
            r = v[dedans]
        gabarit = gabarit[:m.start()] + '(%s)' % r + gabarit[m.end():]


def verifie(id8, travaux, m):
    fautes = []
    for vi, ci, erreurs, _ in travaux:
        juste = m['variations'][vi]['blanks'][ci]['expectedAnswer']
        for v in TIRAGES[id8][vi]:
            bonne = valeur(juste, v)
            for err in erreurs:
                if valeur(err['answer'], v) == bonne:
                    fautes.append('%s v%d case %d « %s » = bonne réponse pour %s' % (
                        id8, vi, ci, err['label'], {k: str(z) for k, z in v.items()}))
    return fautes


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


FAUTES = []
for id8, travaux in LOT.items():
    with open(os.path.join(DOSSIER, id8 + '.json'), encoding='utf-8') as f:
        FAUTES += verifie(id8, travaux, json.load(f))
if FAUTES:
    print('\n'.join(FAUTES[:20]))
    sys.exit('%d coïncidence(s) avec la bonne réponse : rien n\'est écrit.' % len(FAUTES))
for id8, travaux in LOT.items():
    appliquer(id8, travaux)
print(len(LOT), 'modèles complétés dans', DOSSIER)
