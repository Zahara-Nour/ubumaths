"""Écrit les 15 modèles neufs de la partie Aires du chantier series-6e-perimetres-aires (6e, « Faire le tour
et couvrir : périmètres et aires ») dans scripts/questions/6e-series-perimetres-aires/.

Phase 0 validée par David le 2026-12-14 : docs/wip/series-6e-perimetres-aires-progress.md, section
« Lot des modèles : phase 0 », groupes E à H (C4 à C9, M9 à M13, A1, P5 à P7). La partie Périmètres
(C1 à C3, M1 à M8, P1 à P4) est écrite par un autre générateur, dans le même dossier.

Formes (comme le lot series-6e-symetrie) :
- Cours : cartes à retourner (C4, C6, C8 : `courseCard`, non évaluables) et vrai/faux (C5, C7, C9 :
  `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes (M9 à M13) : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier,
  index 0, case mélangée) ; le piège de chaque mauvaise proposition est dit dans la correction.
- Application A1 et Problèmes P5 à P7 : saisie, trois erreurs prévues par case (message au tutoiement,
  en mots), une spec `correct` et une spec `incorrect` par erreur. Aucune erreur ne coïncide avec la
  bonne réponse, ni avec une autre erreur, sur aucun tirage : conditions vérifiées par
  `verifier_tirages()` en fin de script (tous les tirages parcourus).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Plages (réponses sous 10 000, pas d'espace des milliers à exiger) :
- A1 v1 : d ∈ 11..99, d non multiple de 10 ; d/100 m² → 100·d cm² (1 100 à 9 900).
- A1 v2 : k ∈ 101..999, k non multiple de 10 ; b = 10·k cm² (1 010 à 9 990) → k/1 000 m².
- P5 : L ∈ 3..8, l ∈ 2..6, l < L, (L − 2)(l − 2) ≠ 4 ; 4·L·l dalles.
- P6 : L ∈ 4..12, h ∈ 3..4, porte a ∈ 1..3 sur b ∈ 2..3, b < h ; S = L·h − a·b non multiple de
  10, erreurs d'aire distinctes, pots ⌈S/10⌉ ≠ ⌈L·h/10⌉.
- P7 : L ∈ 10..25, l ∈ 6..15, l < L, p ∈ 4..30 ; L·l·p < 10 000, (L + l)·p et 2(L + l)·p ≠ L·l.

Rangement : E, G, H sous « Aires » ; F (C6, C7, M9, M10, A1) sous « Aires > unités et conversions ».

Usage : python3 docs/wip/questions/series-6e-perimetres-aires-b.py scripts/questions/6e-series-perimetres-aires
"""
import json
import math
import os
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-symetrie, saisie de series-6e-fractions)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, variations, specs, description, cours=False, carte=False,
           delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['6'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': e} for n, e in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def case(attendu, erreurs):
    """Une case à saisie ; erreurs = [(réponse, message, étiquette)]."""
    return {'expectedAnswer': attendu,
            'expectedErrors': [{'label': l, 'answer': a, 'message': m} for a, m, l in erreurs]}


def saisie(enonce, cases, steps, hint, variables=None, conditions=None):
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': cases,
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_saisie(vi, justes, erreurs, variables):
    """justes = réponses d'élève, une par case ; erreurs = [(n° de case, réponse, message)] :
    les autres cases gardent la bonne réponse."""
    out = [spec('Réponse juste : ' + ' ; '.join(justes), vi, list(justes), 'correct', variables)]
    for ci, rep, msg in erreurs:
        reps = list(justes)
        reps[ci] = rep
        s = spec('Erreur prévue : ' + msg, vi, reps, 'incorrect', variables)
        s['expected']['expectedErrorMessage'] = msg
        out.append(s)
    return out


def fr(x):
    """Nombre décimal exact → saisie d'élève (virgule)."""
    x = F(x)
    n = 0
    while x.denominator != 1 and n < 10:
        x *= 10
        n += 1
    assert x.denominator == 1, 'non décimal'
    s = str(abs(x.numerator)).rjust(n + 1, '0')
    ent, dec = (s[:-n], s[-n:]) if n else (s, '')
    dec = dec.rstrip('0')
    return ('-' if x < 0 else '') + ent + ('{,}' + dec if dec else '')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('35') → \\textcolor{…}{35}."""
    return PRIM + '{' + x + '}'


def PM(x):
    """Mise en valeur hors formule : entre $ (sinon l'élève lit le LaTeX brut)."""
    return '$' + P(x) + '$'


N_AIR = 'Grandeurs et mesures > Aires'
N_CONV = 'Grandeurs et mesures > Aires > unités et conversions'

# Unité tirée u : 0 → cm, 1 → dm, 2 → m
U_LONG = '{{if:u==0|cm|{{if:u==1|dm|m}}}}'
U_AIRE = '{{if:u==0|cm^2|{{if:u==1|dm^2|m^2}}}}'

# C4 : quadrillage de 1 cm, un rectangle de 4 sur 2 et une bande de 8 sur 1 (8 carreaux chacun).
FIG_C4 = '''

```figure
fenetre: 0 ; 15 ; 0 ; 5
grille: 1
description: Un quadrillage de carreaux de 1 cm. La figure A est un rectangle de 4 carreaux sur 2 ; la figure B est une bande de 8 carreaux sur 1. Chacune couvre 8 carreaux.
---
a1 = point(1, 1, visible=faux)
a2 = point(5, 1, visible=faux)
a3 = point(5, 3, visible=faux)
a4 = point(1, 3, visible=faux)
polygone(a1, a2, a3, a4, couleur="bleu", remplissage="bleu")
texte(3, 3.6, "A")
b1 = point(6, 2, visible=faux)
b2 = point(14, 2, visible=faux)
b3 = point(14, 3, visible=faux)
b4 = point(6, 3, visible=faux)
polygone(b1, b2, b3, b4, couleur="rouge", remplissage="rouge")
texte(10, 3.6, "B")
```'''

# C8 : quadrillage de 1 cm, un rectangle de 5 sur 3 et un carré de 3 sur 3.
FIG_C8 = '''

```figure
fenetre: 0 ; 12 ; 0 ; 5.5
grille: 1
description: Un quadrillage de carreaux de 1 cm. Un rectangle de 5 cm de longueur et 3 cm de largeur couvre 15 carreaux ; un carré de 3 cm de côté couvre 9 carreaux.
---
r1 = point(1, 1, visible=faux)
r2 = point(6, 1, visible=faux)
r3 = point(6, 4, visible=faux)
r4 = point(1, 4, visible=faux)
polygone(r1, r2, r3, r4, couleur="bleu", remplissage="bleu")
texte(3.5, 4.6, "5 cm")
texte(6.9, 2.5, "3 cm")
c1 = point(8, 1, visible=faux)
c2 = point(11, 1, visible=faux)
c3 = point(11, 4, visible=faux)
c4 = point(8, 4, visible=faux)
polygone(c1, c2, c3, c4, couleur="rouge", remplissage="rouge")
texte(9.5, 4.6, "3 cm")
```'''


# =============================================================================================
# E. Mesurer une aire (nœud « Aires »)
# =============================================================================================

ajouter('C4-cours-carte-aire-unites', modele(
    'Cours : l\'aire d\'une surface et ses unités', N_AIR, '6-150',
    [carte_v('Qu\'est-ce que l\'aire d\'une surface ? Comment la mesurer ? Les figures A et B ont-elles la'
             ' même aire ? Le même périmètre ?' + FIG_C4,
             [r'L\'**aire** d\'une surface mesure la **place qu\'elle occupe**.',
              r'Pour comparer deux aires sans mesurer, on **superpose** les surfaces, ou on **découpe'
              r' et recolle** l\'une sur l\'autre.',
              r'On mesure une aire avec une **unité d\'aire** : $1~\unit{cm^2}$ est l\'aire d\'un carré de'
              r' $1~\unit{cm}$ de côté ; de même $1~\unit{dm^2}$ et $1~\unit{m^2}$.',
              r'Sur un quadrillage de $1~\unit{cm}$, on **compte les carreaux** : A et B couvrent chacune'
              r' $8$ carreaux, leur aire est $' + P(r'8~\unit{cm^2}') + '$.',
              r'Mais le périmètre de A est $12~\unit{cm}$, celui de B $18~\unit{cm}$ : l\'aire et le'
              r' périmètre **ne varient pas ensemble**.'],
             'Compte les carreaux de chaque figure, puis les côtés de carreau de son contour.')],
    [], 'Carte de cours : l\'aire, place occupée ; comparer en superposant, en découpant et recollant ;'
    ' cm², dm², m² ; compter les carreaux ; même aire, périmètres différents', cours=True, carte=True))

ajouter('C5-cours-vrai-faux-aire', modele(
    'Cours : vrai ou faux sur l\'aire d\'une surface', N_AIR, '6-150',
    [vrai_faux('Deux figures qui ont la même aire ont forcément le même périmètre.', False,
               [r'Un rectangle de $4$ carreaux sur $2$ et une bande de $8$ carreaux sur $1$ ont la même'
                r' aire, $8$ carreaux, mais pas le même périmètre : $12$ et $18$ côtés de carreau.',
                r'L\'aire et le périmètre ne varient pas ensemble.'],
               'Dessine deux figures de $8$ carreaux, de formes différentes, et compare leurs contours.'),
     vrai_faux('On découpe une figure en morceaux et on les recolle autrement, sans qu\'ils se'
               ' chevauchent et sans en perdre : l\'aire de la nouvelle figure est la même.', True,
               [r'Les morceaux occupent toujours la même place : l\'aire **ne change pas**.',
                r'C\'est ainsi qu\'on compare deux aires sans mesurer. Le périmètre, lui, peut changer.'],
               'Les morceaux recollés couvrent-ils plus, ou moins, de place qu\'avant ?'),
     vrai_faux('$1~\\unit{' + U_AIRE + '}$ est l\'aire d\'un carré de $1~\\unit{' + U_LONG
               + '}$ de côté.', True,
               [r'C\'est la définition de l\'unité d\'aire : $1~\unit{' + U_AIRE + r'}$ est l\'aire d\'un'
                r' $' + P(r'\text{carré de } 1~\unit{' + U_LONG + r'} \text{ de côté}') + '$.'],
               'Une unité d\'aire porte le nom d\'une unité de longueur : pour quelle figure ?',
               [('u', '0..2')])],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True, {'u': 2}),
    'Vrai ou faux : même aire n\'implique pas même périmètre, découper et recoller garde l\'aire, une'
    ' unité d\'aire est l\'aire d\'un carré de côté 1 (unité tirée)', cours=True))


# =============================================================================================
# F. Conversions d'aire (nœud « unités et conversions »)
# =============================================================================================

TABLE_C6 = (r'Dans un tableau de conversion d\'aires, chaque unité a **deux colonnes** : $3~\unit{m^2}$'
            r' s\'écrit $3$ sous les $\unit{m^2}$ et $3~\unit{m^2}=300~\unit{dm^2}=30\,000~\unit{cm^2}$.'
            '\n\n| | $\\unit{m^2}$ | | $\\unit{dm^2}$ | | $\\unit{cm^2}$ |\n'
            '|---|---|---|---|---|---|\n'
            '| | $3$ | $0$ | $0$ | $0$ | $0$ |')

ajouter('C6-cours-carte-convertir-aires', modele(
    'Cours : convertir des aires', N_CONV, '6-150',
    [carte_v('Combien de $\\unit{cm^2}$ dans $1~\\unit{dm^2}$ ? Comment passe-t-on d\'une unité d\'aire à'
             ' l\'unité voisine ?',
             [r'Un carré de $1~\unit{dm}$ de côté mesure $10~\unit{cm}$ de côté : il contient $10\times10$'
              r' carrés de $1~\unit{cm^2}$. Donc $1~\unit{dm^2}=' + P(r'100~\unit{cm^2}') + '$, et de même'
              r' $1~\unit{m^2}=100~\unit{dm^2}$.',
              r'Dans l\'autre sens : $1~\unit{cm^2}=0.01~\unit{dm^2}$ et $1~\unit{dm^2}=0.01~\unit{m^2}$.',
              r'D\'une unité d\'aire à l\'unité voisine plus petite, on **multiplie par $100$** ; vers'
              r' l\'unité voisine plus grande, on **divise par $100$**.',
              TABLE_C6],
             'Dessine un carré de $1~\\unit{dm}$ de côté découpé en carrés de $1~\\unit{cm}$ de côté.')],
    [], 'Carte de cours : 1 m² = 100 dm², 1 dm² = 100 cm², 1 cm² = 0,01 dm², 1 dm² = 0,01 m² ; × 100 ou'
    ' ÷ 100 d\'une unité à la suivante ; tableau à deux colonnes par unité', cours=True, carte=True))

ajouter('C7-cours-vrai-faux-conversions-aires', modele(
    'Cours : vrai ou faux sur les conversions d\'aire', N_CONV, '6-150',
    [vrai_faux('$1~\\unit{m^2}=10~\\unit{dm^2}$', False,
               [r'Un carré de $1~\unit{m}$ de côté contient $10$ rangées de $10$ carrés de $1~\unit{dm}$'
                r' de côté : $1~\unit{m^2}=' + P(r'100~\unit{dm^2}') + '$.',
                r'$10$ est le rapport des **longueurs** : $1~\unit{m}=10~\unit{dm}$.'],
               'Dessine un carré de $1~\\unit{m}$ de côté découpé en carrés de $1~\\unit{dm}$ de côté :'
               ' combien de rangées, et combien dans chaque rangée ?'),
     vrai_faux('$1~\\unit{dm^2}=0.01~\\unit{m^2}$', True,
               [r'$1~\unit{m^2}=100~\unit{dm^2}$, donc $1~\unit{dm^2}$ est le centième de $1~\unit{m^2}$ :'
                r' $1~\unit{dm^2}=' + P(r'0.01~\unit{m^2}') + '$.'],
               'Combien de $\\unit{dm^2}$ dans $1~\\unit{m^2}$ ?'),
     vrai_faux('$1~\\unit{m^2}=10\\,000~\\unit{cm^2}$', True,
               [r'$1~\unit{m^2}=100~\unit{dm^2}$ et $1~\unit{dm^2}=100~\unit{cm^2}$ : on multiplie deux'
                r' fois par $100$, $1~\unit{m^2}=' + P(r'10\,000~\unit{cm^2}') + '$.'],
               'Passe par les $\\unit{dm^2}$.')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True),
    'Vrai ou faux : 1 m² n\'est pas 10 dm², 1 dm² = 0,01 m², 1 m² = 10 000 cm²', cours=True))

# g : 0 → m² et dm², 1 → dm² et cm²
U_GRAND = '{{if:g==0|m^2|dm^2}}'
U_PETIT = '{{if:g==0|dm^2|cm^2}}'
ajouter('M9-methode-convertir-aires-multiplier-diviser', modele(
    'Méthode : convertir des aires, multiplier ou diviser', N_CONV, '6-150',
    [choix('Pour convertir ${{n}}~\\unit{' + U_GRAND + '}$ en $\\unit{' + U_PETIT + '}$, que faut-il'
           ' faire ?',
           'Multiplier par $100$',
           ['Multiplier par $10$', 'Diviser par $100$', 'Multiplier par $1\\,000$'],
           [r'$1~\unit{' + U_GRAND + r'}=100~\unit{' + U_PETIT + r'}$ : l\'unité demandée est plus petite,'
            r' le nombre devient plus grand, on ' + PM(r'\text{multiplie par } 100') + '.',
            r'$10$ est le rapport des longueurs, pas des aires ; diviser ferait diminuer le nombre ;'
            r' $1\,000$ sert pour les volumes.'],
           'L\'unité demandée est-elle plus grande ou plus petite ? Combien de petits carrés dans un'
           ' grand ?',
           [('g', '0..1'), ('n', '2..95')]),
     choix('Pour convertir ${{n}}~\\unit{' + U_PETIT + '}$ en $\\unit{' + U_GRAND + '}$, que faut-il'
           ' faire ?',
           'Diviser par $100$',
           ['Diviser par $10$', 'Multiplier par $100$', 'Diviser par $1\\,000$'],
           [r'$1~\unit{' + U_GRAND + r'}=100~\unit{' + U_PETIT + r'}$ : l\'unité demandée est plus grande,'
            r' le nombre devient plus petit, on ' + PM(r'\text{divise par } 100') + '.',
            r'$10$ est le rapport des longueurs, pas des aires ; multiplier ferait grandir le nombre ;'
            r' $1\,000$ sert pour les volumes.'],
           'L\'unité demandée est-elle plus grande ou plus petite ? Combien de petits carrés dans un'
           ' grand ?',
           [('g', '0..1'), ('n', '2..95')])],
    specs_choix(0, '× 100', ['× 10', '÷ 100', '× 1 000'], {'g': 0, 'n': 7})
    + specs_choix(1, '÷ 100', ['÷ 10', '× 100', '÷ 1 000'], {'g': 1, 'n': 45}),
    'Choix de la démarche : vers une unité d\'aire voisine plus petite × 100, plus grande ÷ 100 (pièges :'
    ' 10, le sens inverse, 1 000)', delay=45))

ajouter('M10-methode-convertir-m2-en-cm2', modele(
    'Méthode : convertir des m² en cm²', N_CONV, '6-150',
    [choix('Pour convertir ${{n}}~\\unit{m^2}$ en $\\unit{cm^2}$, que faut-il faire ?',
           'Multiplier par $100$ deux fois, donc par $10\\,000$',
           ['Multiplier par $100$', 'Multiplier par $1\\,000$', 'Diviser par $10\\,000$'],
           [r'$1~\unit{m^2}=100~\unit{dm^2}$, puis $1~\unit{dm^2}=100~\unit{cm^2}$ : on saute **deux**'
            r' unités, on multiplie deux fois par $100$, ' + PM(r'\text{donc par } 10\,000') + '.',
            r'Multiplier une seule fois par $100$ donne des $\unit{dm^2}$ ; $1\,000$ sert pour les'
            r' volumes ; diviser ferait diminuer le nombre alors que l\'unité est plus petite.'],
           'Passe par les $\\unit{dm^2}$ : combien d\'étapes de $\\unit{m^2}$ à $\\unit{cm^2}$ ?',
           [('n', '2..9')])],
    specs_choix(0, '× 10 000', ['× 100', '× 1 000', '÷ 10 000'], {'n': 3}),
    'Choix de la démarche : de m² à cm², deux fois × 100 donc × 10 000 (pièges : × 100, × 1 000,'
    ' ÷ 10 000)', delay=45))

# A1 — messages en mots (pas de formule, pas de variable)
A1_CENT = ('Tu as multiplié par 100 : ça donne des dm². Pour aller jusqu\'aux cm², il faut encore'
           ' multiplier par 100.')
A1_MILLE = ('Tu as multiplié par 1 000 : entre deux unités d\'aire voisines on passe par 100, donc par'
            ' 10 000 des m² aux cm².')
A1_SENS_1 = ('Tu as divisé : l\'unité demandée est plus petite, le nombre doit devenir plus grand.')
A1_CENT_2 = ('Tu as divisé par 100 : ça donne des dm². Pour aller jusqu\'aux m², il faut encore diviser'
             ' par 100.')
A1_MILLE_2 = ('Tu as divisé par 1 000 : entre deux unités d\'aire voisines on passe par 100, donc par'
              ' 10 000 des cm² aux m².')
A1_SENS_2 = ('Tu as multiplié : l\'unité demandée est plus grande, le nombre doit devenir plus petit.')

ajouter('A1-convertir-aires-sauter-une-unite', modele(
    'Convertir des aires en sautant une unité', N_CONV, '6-150',
    [saisie('Convertis en $\\unit{cm^2}$.\n\n$${{eval:d/100;d}}~\\unit{m^2}=?~\\unit{cm^2}$$',
            [case('{{eval:d*100}}',
                  [('{{eval:d}}', A1_CENT, 'Multiplié par 100 une seule fois'),
                   ('{{eval:d*10}}', A1_MILLE, 'Multiplié par 1 000'),
                   ('{{eval:d/1000000;d}}', A1_SENS_1, 'Divisé au lieu de multiplier')])],
            [r'$1~\unit{m^2}=100~\unit{dm^2}$ et $1~\unit{dm^2}=100~\unit{cm^2}$, donc'
             r' $1~\unit{m^2}=10\,000~\unit{cm^2}$ : on multiplie par $10\,000$.',
             r'${{eval:d/100;d}}\times10\,000=' + P('{{eval:d*100}}') + r'$, donc'
             r' ${{eval:d/100;d}}~\unit{m^2}={{eval:d*100}}~\unit{cm^2}$.'],
            'Passe par les $\\unit{dm^2}$ : combien de fois multiplies-tu par $100$ ?',
            [('d', '11..99')], ['mod(d,10)!=0']),
     saisie('Convertis en $\\unit{m^2}$.\n\n$${{eval:10*k}}~\\unit{cm^2}=?~\\unit{m^2}$$',
            [case('{{eval:k/1000;d}}',
                  [('{{eval:k/10;d}}', A1_CENT_2, 'Divisé par 100 une seule fois'),
                   ('{{eval:k/100;d}}', A1_MILLE_2, 'Divisé par 1 000'),
                   ('{{eval:k*100000}}', A1_SENS_2, 'Multiplié au lieu de diviser')])],
            [r'$1~\unit{m^2}=100~\unit{dm^2}=10\,000~\unit{cm^2}$ : des $\unit{cm^2}$ aux $\unit{m^2}$, on'
             r' divise par $10\,000$.',
             r'${{eval:10*k}}\div10\,000=' + P('{{eval:k/1000;d}}') + r'$, donc'
             r' ${{eval:10*k}}~\unit{cm^2}={{eval:k/1000;d}}~\unit{m^2}$.'],
            'Passe par les $\\unit{dm^2}$ : combien de fois divises-tu par $100$ ?',
            [('k', '101..999')], ['mod(k,10)!=0'])],
    specs_saisie(0, ['3700'], [(0, '37', A1_CENT), (0, '370', A1_MILLE),
                               (0, fr(F(37, 1000000)), A1_SENS_1)], {'d': 37})
    + specs_saisie(1, [fr(F(453, 1000))], [(0, fr(F(453, 10)), A1_CENT_2), (0, fr(F(453, 100)), A1_MILLE_2),
                                          (0, '45300000', A1_SENS_2)], {'k': 453}),
    'Saisie : m² en cm² (× 10 000) et cm² en m² (÷ 10 000) ; erreurs prévues : 100 une seule fois,'
    ' 1 000, le sens inverse', delay=60))


# =============================================================================================
# G. Aire du carré et du rectangle (nœud « Aires »)
# =============================================================================================

ajouter('C8-cours-carte-aire-carre-rectangle', modele(
    'Cours : l\'aire du carré et du rectangle', N_AIR, '6-200',
    [carte_v('Comment calcule-t-on l\'aire d\'un carré ? D\'un rectangle ? Dans quelle unité ?' + FIG_C8,
             [r'Aire d\'un **carré** de côté $c$ : $\mathcal{A}=' + P(r'c\times c') + '$.',
              r'Aire d\'un **rectangle** de longueur $L$ et de largeur $\ell$ : $\mathcal{A}='
              + P(r'L\times \ell') + '$.',
              r'Les deux longueurs doivent être dans la **même unité**. Des $\unit{cm}$ multipliés par'
              r' des $\unit{cm}$ donnent des $\unit{cm^2}$.',
              r'Ici : $5\times3=15$, le rectangle a une aire de $15~\unit{cm^2}$ (il couvre $15$'
              r' carreaux) ; $3\times3=9$, le carré a une aire de $9~\unit{cm^2}$.'],
             'Compte les carreaux du rectangle rangée par rangée : combien de rangées, combien dans'
             ' chacune ?')],
    [], 'Carte de cours : aire du carré c × c, du rectangle L × l ; même unité ; cm × cm donne des cm²',
    cours=True, carte=True))

ajouter('C9-cours-vrai-faux-aire-carre-rectangle', modele(
    'Cours : vrai ou faux sur l\'aire du carré et du rectangle', N_AIR, '6-200',
    [vrai_faux('L\'aire d\'un carré de ${{c}}~\\unit{cm}$ de côté est ${{eval:4*c}}~\\unit{cm^2}$.', False,
               [r'$4\times{{c}}={{eval:4*c}}$ est le **périmètre** du carré, en $\unit{cm}$.',
                r'Son aire est ${{c}}\times{{c}}=' + P(r'{{eval:c*c}}~\unit{cm^2}') + '$.'],
               'L\'aire d\'un carré : faut-il ajouter les côtés, ou multiplier le côté par lui-même ?',
               [('c', '3..9')], ['c!=4']),
     vrai_faux('L\'aire d\'un rectangle de $6~\\unit{cm}$ sur $4~\\unit{cm}$ s\'exprime en $\\unit{cm}$.',
               False,
               [r'Une aire s\'exprime dans une **unité d\'aire** : $6\times4=24$, l\'aire est $'
                + P(r'24~\unit{cm^2}') + '$.',
                r'Le $\unit{cm}$ est une unité de longueur, celle du périmètre.'],
               'Des $\\unit{cm}$ multipliés par des $\\unit{cm}$ donnent quelle unité ?'),
     vrai_faux('Si on double la longueur d\'un rectangle sans changer sa largeur, son aire double.', True,
               [r'$\mathcal{A}=L\times\ell$ : avec une longueur deux fois plus grande, l\'aire est'
                r' $2\times L\times\ell$, elle ' + PM(r'\text{double}') + '.',
                r'Par exemple, $3\times2=6$ et $6\times2=12$.'],
               'Essaie avec un rectangle de $3$ sur $2$, puis de $6$ sur $2$.')],
    specs_vf(0, False, {'c': 5}) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : l\'aire d\'un carré n\'est pas 4 × c (côté tiré), une aire ne s\'écrit pas en cm,'
    ' doubler la longueur double l\'aire', cours=True))

ajouter('M11-methode-aire-ou-perimetre', modele(
    'Méthode : aire ou périmètre ?', N_AIR, '6-201',
    [choix('On veut poser de la moquette sur tout le sol d\'une chambre rectangulaire. Que faut-il'
           ' calculer ?',
           'L\'aire du sol',
           ['Le périmètre du sol', 'L\'aire d\'un mur', 'La longueur de la chambre'],
           [r'La moquette **couvre** toute la surface du sol : on calcule ' + PM(r'\text{l\'aire du sol}')
            + '.',
            r'Le périmètre est le tour du sol (pour des plinthes) ; la moquette ne va pas sur les murs ;'
            r' la longueur seule ne dit pas la surface à couvrir.'],
           'La moquette fait-elle le tour de la pièce, ou couvre-t-elle tout le sol ?'),
     choix('On veut poser des plinthes, des baguettes de bois, au bas des murs, tout autour d\'une'
           ' chambre rectangulaire. Que faut-il calculer ?',
           'Le périmètre du sol',
           ['L\'aire du sol', 'L\'aire des murs', 'La longueur de la chambre'],
           [r'Les plinthes **font le tour** de la pièce : on calcule ' + PM(r'\text{le périmètre du sol}')
            + '.',
            r'L\'aire du sol servirait pour la moquette, celle des murs pour la peinture ; une longueur'
            r' seule ne fait pas tout le tour.'],
           'Les plinthes couvrent-elles une surface, ou suivent-elles le bord de la pièce ?'),
     choix('On veut peindre un mur rectangulaire. Pour savoir combien de peinture acheter, que faut-il'
           ' calculer ?',
           'L\'aire du mur',
           ['Le périmètre du mur', 'L\'aire du sol', 'La hauteur du mur'],
           [r'La peinture **couvre** toute la surface du mur : on calcule ' + PM(r'\text{l\'aire du mur}')
            + '.',
            r'Le périmètre est le tour du mur (pour une bordure) ; on ne peint pas le sol ; la hauteur'
            r' seule ne dit pas la surface à couvrir.'],
           'La peinture suit-elle le bord du mur, ou couvre-t-elle tout le mur ?')],
    specs_choix(0, 'aire du sol', ['périmètre', 'aire d\'un mur', 'longueur'])
    + specs_choix(1, 'périmètre du sol', ['aire du sol', 'aire des murs', 'longueur'])
    + specs_choix(2, 'aire du mur', ['périmètre', 'aire du sol', 'hauteur']),
    'Choix : aire ou périmètre selon la situation (moquette → aire, plinthes → périmètre, peinture d\'un'
    ' mur → aire)', delay=45))

ajouter('M12-methode-meme-unite-aire-rectangle', modele(
    'Méthode : la même unité avant l\'aire d\'un rectangle', N_AIR, '6-201',
    [choix('Un rectangle mesure ${{a}}~\\unit{m}$ de longueur et ${{b}}~\\unit{cm}$ de largeur. Pour'
           ' calculer son aire, que faut-il faire ?',
           'Écrire les deux longueurs dans la même unité, puis les multiplier',
           ['Multiplier ${{a}}$ par ${{b}}$',
            'Multiplier ${{a}}$ par ${{b}}$, puis convertir le résultat en $\\unit{m^2}$',
            'Ajouter les deux longueurs'],
           [r'Les deux longueurs sont dans des unités différentes : on les écrit d\'abord ' +
            PM(r'\text{dans la même unité}') + r', par exemple en $\unit{m}$ ou en $\unit{cm}$, puis'
            r' on multiplie.',
            r'${{a}}\times{{b}}$ mélange des $\unit{m}$ et des $\unit{cm}$ : ce n\'est ni des $\unit{m^2}$,'
            r' ni des $\unit{cm^2}$, et le convertir ensuite ne corrige rien. Ajouter les longueurs'
            r' donne un demi-périmètre, pas une aire.'],
           'Peut-on multiplier des $\\unit{m}$ par des $\\unit{cm}$ ?',
           [('a', '2..9'), ('b', '20..95')])],
    specs_choix(0, 'même unité puis produit', ['a × b', 'a × b puis convertir', 'somme'],
                {'a': 3, 'b': 40}),
    'Choix de la démarche : rectangle de a m sur b cm, la même unité avant de multiplier (pièges :'
    ' a × b, convertir le résultat, ajouter)', delay=45))

ajouter('M13-methode-cote-d-apres-aire', modele(
    'Méthode : un côté d\'après l\'aire', N_AIR, '6-200',
    [choix('Un rectangle a une aire de ${{eval:L*w}}~\\unit{cm^2}$ et une longueur de ${{L}}~\\unit{cm}$.'
           ' Comment trouver sa largeur ?',
           'Diviser ${{eval:L*w}}$ par ${{L}}$',
           ['Calculer ${{eval:L*w}}-{{L}}$', 'Diviser ${{eval:L*w}}$ par $2$',
            'Multiplier ${{eval:L*w}}$ par ${{L}}$'],
           [r'L\'aire est la longueur multipliée par la largeur : ${{L}}\times\ell={{eval:L*w}}$.',
            r'La largeur est donc le nombre qui, multiplié par ${{L}}$, donne ${{eval:L*w}}$ : on '
            + PM(r'\text{divise } {{eval:L*w}} \text{ par } {{L}}') + '.',
            r'Soustraire ou diviser par $2$ ne défait pas une multiplication ; multiplier encore par'
            r' ${{L}}$ l\'agrandit.'],
           'Quelle opération défait une multiplication ?',
           [('L', '6..12'), ('w', '2..5')]),
     choix('Un carré a une aire de ${{eval:c*c}}~\\unit{cm^2}$. Comment trouver la longueur de son côté ?',
           'Chercher le nombre qui, multiplié par lui-même, donne ${{eval:c*c}}$',
           ['Diviser ${{eval:c*c}}$ par $4$', 'Diviser ${{eval:c*c}}$ par $2$',
            'Le côté mesure ${{eval:c*c}}~\\unit{cm}$'],
           [r'L\'aire d\'un carré est le côté multiplié par lui-même : $c\times c={{eval:c*c}}$.',
            r'On ' + PM(r'\text{cherche le nombre qui, multiplié par lui-même, donne } {{eval:c*c}}')
            + '.',
            r'Diviser par $4$ retrouve le côté à partir du **périmètre**, pas de l\'aire ; diviser par'
            r' $2$ ne défait pas $c\times c$ ; l\'aire et le côté ne sont pas la même mesure.'],
           'L\'aire d\'un carré, c\'est le côté multiplié par quoi ?',
           [('c', '3..9')], ['c!=4'])],
    specs_choix(0, 'A ÷ L', ['A − L', 'A ÷ 2', 'A × L'], {'L': 8, 'w': 3})
    + specs_choix(1, 'nombre qui multiplié par lui-même', ['÷ 4', '÷ 2', 'A'], {'c': 6}),
    'Choix de la démarche : largeur = A ÷ L ; côté d\'un carré = le nombre qui multiplié par lui-même'
    ' donne A (pièges : A − L, A ÷ 2, A × L ; A ÷ 4, A ÷ 2, A)', delay=45))


# =============================================================================================
# H. Problèmes d'aires (nœud « Aires »)
# =============================================================================================

P5_AIRE = ('Tu as trouvé l\'aire de la pièce en m². Une dalle est plus petite que 1 m² : combien de dalles'
           ' faut-il pour couvrir 1 m² ?')
P5_PERI = ('Tu as utilisé le périmètre de la pièce. Les dalles couvrent tout le sol : il faut son aire.')
P5_DEUX = ('Une dalle de 50 cm de côté : il en faut 2 sur la longueur de 1 m et 2 sur la largeur, donc 4'
           ' pour couvrir 1 m², pas 2.')

ajouter('P5-probleme-carreler-une-piece', modele(
    'Problème : carreler une pièce', N_AIR, '6-201',
    [saisie('On veut carreler le sol d\'une pièce rectangulaire de ${{L}}~\\unit{m}$ sur ${{l}}~\\unit{m}$'
            ' avec des dalles carrées de $50~\\unit{cm}$ de côté. Combien de dalles faut-il ?\n\n'
            '$$?~\\text{dalles}$$',
            [case('{{eval:4*L*l}}',
                  [('{{eval:L*l}}', P5_AIRE, 'Aire seule'),
                   ('{{eval:8*(L+l)}}', P5_PERI, 'Périmètre au lieu de l\'aire'),
                   ('{{eval:2*L*l}}', P5_DEUX, '2 dalles par m²')])],
            [r'Aire du sol : ${{L}}\times{{l}}={{eval:L*l}}~\unit{m^2}$.',
             r'Un carré de $1~\unit{m}$ de côté se couvre avec $2$ rangées de $2$ dalles de'
             r' $50~\unit{cm}$ : $4$ dalles par $\unit{m^2}$.',
             r'${{eval:L*l}}\times4=' + P('{{eval:4*L*l}}') + r'$ : il faut ${{eval:4*L*l}}$ dalles.'],
            'Commence par l\'aire du sol. Combien de dalles de $50~\\unit{cm}$ de côté couvrent un carré'
            ' de $1~\\unit{m}$ de côté ?',
            [('L', '3..8'), ('l', '2..6')], ['l<L', '(L-2)*(l-2)!=4'])],
    specs_saisie(0, ['60'], [(0, '15', P5_AIRE), (0, '64', P5_PERI), (0, '30', P5_DEUX)],
                 {'L': 5, 'l': 3}),
    'Problème : nombre de dalles de 50 cm pour une pièce de L m sur l m, 4 dalles par m² ; erreurs'
    ' prévues : aire seule, périmètre, 2 dalles par m²', delay=90))

P6_PORTE = ('Tu n\'as pas retiré la porte : on ne la peint pas, enlève son aire de celle du mur.')
P6_AJOUT = ('Tu as ajouté l\'aire de la porte : on ne la peint pas, il faut l\'enlever.')
P6_PERI = ('Tu as utilisé le périmètre du mur : la peinture couvre toute sa surface, il faut son aire.')
P6_DESSOUS = ('Tu as arrondi au-dessous : avec ce nombre de pots, il manquerait de la peinture. On achète'
              ' un pot de plus.')
P6_DECIMAL = ('On achète des pots entiers : arrondis au nombre entier de pots qui suffit.')
P6_PORTE_POTS = ('Tu as compté les pots pour tout le mur, porte comprise : calcule-les avec l\'aire à'
                 ' peindre, sans la porte.')

ajouter('P6-probleme-peindre-un-mur', modele(
    'Problème : peindre un mur', N_AIR, '6-201',
    [saisie('Un mur rectangulaire mesure ${{L}}~\\unit{m}$ de long et ${{h}}~\\unit{m}$ de haut. Il a une'
            ' porte de ${{a}}~\\unit{m}$ de large et ${{b}}~\\unit{m}$ de haut, qu\'on ne peint pas. Un pot de'
            ' peinture couvre $10~\\unit{m^2}$.\n\nAire à peindre : $?~\\unit{m^2}$\n\n'
            'Nombre de pots à acheter : $?$',
            [case('{{S}}',
                  [('{{eval:L*h}}', P6_PORTE, 'Porte pas retirée'),
                   ('{{eval:L*h+a*b}}', P6_AJOUT, 'Porte ajoutée'),
                   ('{{eval:2*(L+h)-a*b}}', P6_PERI, 'Périmètre au lieu de l\'aire')]),
             case('{{eval:ceil(S/10)}}',
                  [('{{eval:floor(S/10)}}', P6_DESSOUS, 'Arrondi au-dessous'),
                   ('{{eval:S/10;d}}', P6_DECIMAL, 'Pas arrondi'),
                   ('{{eval:ceil(L*h/10)}}', P6_PORTE_POTS, 'Pots de la porte comprise')])],
            [r'Aire du mur : ${{L}}\times{{h}}={{eval:L*h}}~\unit{m^2}$ ; aire de la porte :'
             r' ${{a}}\times{{b}}={{eval:a*b}}~\unit{m^2}$.',
             r'Aire à peindre : ${{eval:L*h}}-{{eval:a*b}}=' + P(r'{{S}}~\unit{m^2}') + '$.',
             r'${{S}}\div10={{eval:S/10;d}}$ : ${{eval:floor(S/10)}}$ pots ne suffisent pas, il en faut '
             + PM('{{eval:ceil(S/10)}}') + '.'],
            'Calcule l\'aire du mur, puis enlève celle de la porte. Pour les pots, peut-on acheter un'
            ' morceau de pot ?',
            [('L', '4..12'), ('h', '3..4'), ('a', '1..3'), ('b', '2..3'), ('S', 'eval:L*h-a*b')],
            ['b<h', 'mod(S,10)!=0', 'L*h!=2*(L+h)', 'L*h!=2*(L+h)-a*b', 'L*h+a*b!=2*(L+h)-a*b',
             'ceil(S/10)!=ceil(L*h/10)'])],
    specs_saisie(0, ['19', '2'], [(0, '21', P6_PORTE), (0, '23', P6_AJOUT), (0, '18', P6_PERI),
                                  (1, '1', P6_DESSOUS), (1, fr(F(19, 10)), P6_DECIMAL),
                                  (1, '3', P6_PORTE_POTS)],
                 {'L': 7, 'h': 3, 'a': 1, 'b': 2, 'S': 19}),
    'Problème : aire d\'un mur moins une porte, puis pots de 10 m² arrondis au-dessus (2 cases) ;'
    ' erreurs prévues : porte pas retirée ou ajoutée, périmètre ; arrondi au-dessous, pas arrondi, porte'
    ' comprise', delay=120))

P7_PERI = ('Tu as utilisé le périmètre du terrain : le prix se compte au m², il faut son aire.')
P7_SOMME = ('Tu as ajouté la longueur et la largeur : l\'aire d\'un rectangle est leur produit.')
P7_PRIX = ('Tu as trouvé l\'aire du terrain en m², mais pas son prix : multiplie par le prix d\'un m².')

ajouter('P7-probleme-prix-d-un-terrain', modele(
    'Problème : le prix d\'un terrain', N_AIR, '6-201',
    [saisie('Un terrain rectangulaire mesure ${{L}}~\\unit{m}$ sur ${{l}}~\\unit{m}$. Il est vendu'
            ' ${{p}}$ euros le mètre carré. Quel est son prix ?\n\n$$?~\\text{euros}$$',
            [case('{{eval:L*l*p}}',
                  [('{{eval:2*(L+l)*p}}', P7_PERI, 'Périmètre au lieu de l\'aire'),
                   ('{{eval:(L+l)*p}}', P7_SOMME, 'Somme des côtés'),
                   ('{{eval:L*l}}', P7_PRIX, 'Prix oublié')])],
            [r'Aire du terrain : ${{L}}\times{{l}}={{eval:L*l}}~\unit{m^2}$.',
             r'Chaque $\unit{m^2}$ coûte ${{p}}$ euros : ${{eval:L*l}}\times{{p}}=' + P('{{eval:L*l*p}}')
             + r'$, le terrain coûte ${{eval:L*l*p}}$ euros.'],
            'Le prix est donné pour $1~\\unit{m^2}$ : combien de $\\unit{m^2}$ le terrain mesure-t-il ?',
            [('L', '10..25'), ('l', '6..15'), ('p', '4..30')], ['l<L', 'L*l*p<10000', '(L+l)*p!=L*l', '2*(L+l)*p!=L*l'])],
    specs_saisie(0, ['3600'], [(0, '1080', P7_PERI), (0, '540', P7_SOMME), (0, '180', P7_PRIX)],
                 {'L': 15, 'l': 12, 'p': 20}),
    'Problème : prix d\'un terrain de L m sur l m à p euros le m² ; erreurs prévues : périmètre, somme'
    ' des côtés, prix oublié', delay=90))


# ---------------------------------------------------------------------------------------------
# Vérification des tirages : aucune erreur ne coïncide avec la bonne réponse ni avec une autre
# erreur de sa case, réponses sous 10 000.
# ---------------------------------------------------------------------------------------------


def verifier_tirages():
    def ceil(x):
        return math.ceil(x)

    def floor(x):
        return math.floor(x)

    cas = []
    # A1 v1
    for d in range(11, 100):
        if d % 10:
            cas.append(('A1 v1', [[F(d * 100), F(d), F(d * 10), F(d, 1000000)]]))
    # A1 v2
    for k in range(101, 1000):
        if k % 10:
            cas.append(('A1 v2', [[F(k, 1000), F(k, 10), F(k, 100), F(k * 100000)]]))
    # P5
    for L in range(3, 9):
        for l in range(2, 7):
            if l < L and (L - 2) * (l - 2) != 4:
                cas.append(('P5', [[4 * L * l, L * l, 8 * (L + l), 2 * L * l]]))
    # P6
    n6 = 0
    for L in range(4, 13):
        for h in range(3, 5):
            for a in range(1, 4):
                for b in range(2, 4):
                    S = L * h - a * b
                    if not (b < h and S % 10 and L * h != 2 * (L + h)
                            and L * h != 2 * (L + h) - a * b and L * h + a * b != 2 * (L + h) - a * b
                            and ceil(S / 10) != ceil(L * h / 10)):
                        continue
                    n6 += 1
                    cas.append(('P6', [[S, L * h, L * h + a * b, 2 * (L + h) - a * b],
                                       [ceil(F(S, 10)), floor(F(S, 10)), F(S, 10), ceil(F(L * h, 10))]]))
    # P7
    for L in range(10, 26):
        for l in range(6, 16):
            for p in range(4, 31):
                if (l < L and L * l * p < 10000 and (L + l) * p != L * l
                        and 2 * (L + l) * p != L * l):
                    cas.append(('P7', [[L * l * p, 2 * (L + l) * p, (L + l) * p, L * l]]))
    tot = {}
    for nom, cases in cas:
        tot[nom] = tot.get(nom, 0) + 1
        for c in cases:
            assert len(set(c)) == len(c), (nom, c)
            assert 0 < c[0] < 10000, (nom, c)
    print('Tirages vérifiés :', tot)


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_barre(m)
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


verifier_tirages()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
