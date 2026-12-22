"""Écrit les 15 modèles neufs de la partie « Périmètres » du chantier series-6e-perimetres-aires (6e,
« Faire le tour et couvrir : périmètres et aires ») dans scripts/questions/6e-series-perimetres-aires/.

Phase 0 validée par David le 2026-12-14 : docs/wip/series-6e-perimetres-aires-progress.md, section
« Lot des modèles : phase 0 », groupes A à D (C1, C2, M1 à M3 ; C3, M4 à M6 ; M7, M8 ; P1 à P4).

Formes (comme le lot series-6e-symetrie) :
- Cours : cartes à retourner (C1, C3 : `courseCard`, modèles à part, non évaluables) et vrai/faux (C2 :
  `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite
  en premier, index 0) ; le piège de chaque proposition fausse est dit dans la correction.
- Problèmes : une case à saisie (nombre seul, unité écrite après la case), trois erreurs prévues par
  case, une spec `correct` et une spec `incorrect` par erreur. Messages en mots, sans formule ni
  variable, pour qu'ils ne soient pas réécrits à la résolution.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Plages des problèmes (aucune erreur prévue n'égale la bonne réponse sur aucun tirage : vérifié par
`verifier_plages()` en fin de script, sur tous les tirages) :
- P1 : L 20..60, l 10..35 (L > l), p 2..5 ; réponse 2(L + l) − p.
- P2 : D = 10 j (j 4..7, de 40 à 70 cm), n = 100 k (k 1..3) ; réponse 31,4 × j × k m (un chiffre
  après la virgule, moins de 5 chiffres).
- P3 : D = 5 m (m 2..6, de 10 à 30 cm), nœud n 20..40 ; réponse 15,7 × m + n cm.
- P4 : a 1..2 m, b 30..90 cm ; réponse 2(100a + b) cm.

Rangement : groupes A, C, D sous « Périmètres » ; groupe B (C3, M4, M5, M6) sous « Périmètres > disque ».

Usage : python3 docs/wip/questions/series-6e-perimetres-aires-a.py scripts/questions/6e-series-perimetres-aires
"""
import json
import os
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-symetrie)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, noeud, point, variations, specs, description, cours=False, carte=False,
           delay=30, shared=None):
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
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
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


def saisie(enonce, attendue, erreurs, steps, hint, variables=None, conditions=None):
    """Case à saisie : un nombre, l'unité est écrite dans l'énoncé après la case."""
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': attendue, 'expectedErrors': erreurs}],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def fr(x):
    """Nombre décimal exact → saisie d'élève (virgule)."""
    x = F(x)
    n = 0
    while x.denominator != 1 and n < 8:
        x *= 10
        n += 1
    assert x.denominator == 1, 'non décimal'
    s = str(x.numerator).rjust(n + 1, '0')
    ent, dec = (s[:-n], s[-n:]) if n else (s, '')
    dec = dec.rstrip('0')
    return ent + ('{,}' + dec if dec else '')


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_saisie(vi, variables, juste, erreurs):
    """`erreurs` = [(valeur, message)] ; une spec `incorrect` par erreur prévue."""
    out = [spec('Réponse juste : ' + fr(juste), vi, fr(juste), 'correct', variables)]
    for valeur, message in erreurs:
        out.append(spec('Erreur prévue : ' + message, vi, fr(valeur), 'incorrect', variables,
                        message))
    return out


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


N_PER = 'Grandeurs et mesures > Périmètres'
N_DISQ = 'Grandeurs et mesures > Périmètres > disque'

DECIMAL = {'blankDefaults': {'acceptDecimal': True}}

FIG_C1 = '''

```figure
fenetre: -0.8 ; 12.4 ; -1.2 ; 3.8
grille: non
description: À gauche, un carré dont les quatre côtés sont codés égaux, de côté c ; à droite, un rectangle de longueur L et de largeur l.
---
A = point(0, 0, visible=faux)
B = point(3, 0, visible=faux)
C = point(3, 3, visible=faux)
D = point(0, 3, visible=faux)
polygone(A, B, C, D, couleur="noir", epaisseur=2)
marque_segment(A, B)
marque_segment(B, C)
marque_segment(C, D)
marque_segment(D, A)
texte(1.5, -0.6, "c")
G = point(5, 0, visible=faux)
H = point(11, 0, visible=faux)
J = point(11, 3, visible=faux)
K = point(5, 3, visible=faux)
polygone(G, H, J, K, couleur="noir", epaisseur=2)
texte(8, -0.6, "L")
texte(11.6, 1.5, "l")
```'''

FIG_C3 = '''

```figure
fenetre: -4 ; 4 ; -4 ; 4
grille: non
description: Un disque de centre O ; un diamètre horizontal, noté D, et un rayon, noté R.
---
O = point(0, 0, etiquette="bas")
cercle(O, rayon=3, couleur="noir", epaisseur=2, remplissage="bleu", opacite_fond=0.2)
A = point(-3, 0, visible=faux)
B = point(3, 0, visible=faux)
segment(A, B, couleur="noir", epaisseur=2)
C = point(2.121, 2.121, visible=faux)
segment(O, C, couleur="rouge", epaisseur=2)
texte(-1.6, -0.5, "D")
texte(0.7, 1.5, "R")
```'''

FIG_M7 = '''

```figure
fenetre: -1 ; 9 ; -1 ; 5
grille: non
description: Une figure formée d'un rectangle ABCD et d'un demi-disque accolé au côté [BC] ; le segment [BC] est tracé à l'intérieur de la figure.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(6, 0, etiquette="bas")
C = point(6, 4, etiquette="haut")
D = point(0, 4, etiquette="haut-gauche")
segment(A, B, couleur="noir", epaisseur=2)
segment(D, C, couleur="noir", epaisseur=2)
segment(A, D, couleur="noir", epaisseur=2)
segment(B, C, couleur="noir")
O = point(6, 2, visible=faux)
arc(O, rayon=2, debut=-90, fin=90, couleur="noir", epaisseur=2)
```'''


# =============================================================================================
# A. Périmètre du carré et du rectangle · Cours
# =============================================================================================

ajouter('C1-cours-carte-perimetre-carre-rectangle', modele(
    'Cours : le périmètre d\'une figure, du carré et du rectangle', N_PER, '6-199',
    [carte_v('Qu\'est-ce que le périmètre d\'une figure ? Comment calculer celui d\'un carré et celui'
             ' d\'un rectangle ?' + FIG_C1,
             [r'Le **périmètre** d\'une figure est la **longueur de son contour** : la longueur du tour'
              r' de la figure.',
              r'Carré de côté $c$ : $P = 4 \times c$. Rectangle de longueur $L$ et de largeur $l$ :'
              r' $P = 2 \times (L + l)$.',
              r'Les longueurs doivent être écrites dans la **même unité** ; le périmètre est une'
              r' longueur, il s\'écrit dans cette unité ($\unit{cm}$, $\unit{m}$…).'],
             'Fais le tour de la figure avec le doigt : combien de côtés rencontres-tu ?')],
    [], 'Carte de cours : le périmètre, longueur du contour ; P = 4 × c ; P = 2 × (L + l) ; même unité',
    cours=True, carte=True))

ajouter('C2-cours-vrai-faux-perimetre-carre-rectangle', modele(
    'Cours : vrai ou faux sur le périmètre du carré et du rectangle', N_PER, '6-199',
    [vrai_faux('Un rectangle de ${{L}}~\\unit{cm}$ sur ${{l}}~\\unit{cm}$ a un périmètre de'
               ' ${{eval:L+l}}~\\unit{cm}$.', False,
               [r'Le tour du rectangle passe par **deux** longueurs et **deux** largeurs :'
                r' $P = 2 \times ({{L}} + {{l}}) = ' + P(r'{{eval:2*(L+l)}}~\unit{cm}') + '$.',
                r'${{L}} + {{l}}$, c\'est seulement la moitié du tour.'],
               'Fais le tour du rectangle : combien de longueurs et combien de largeurs ?',
               [('L', '5..9'), ('l', '2..4')]),
     vrai_faux('Le périmètre d\'un carré de côté ${{c}}~\\unit{cm}$ est égal à'
               ' $4 \\times {{c}} = {{eval:4*c}}~\\unit{cm}$.', True,
               [r'Un carré a **quatre côtés de même longueur** : $P = 4 \times {{c}} = '
                + P(r'{{eval:4*c}}~\unit{cm}') + '$.'],
               'Combien de côtés a un carré ? Sont-ils de même longueur ?', [('c', '3..9')]),
     vrai_faux('Un périmètre peut s\'écrire en $\\unit{cm^2}$.', False,
               [r'Un périmètre est une **longueur** : il s\'écrit en $\unit{mm}$, $\unit{cm}$,'
                r' $\unit{m}$…',
                r'Le $\unit{cm^2}$ est une unité d\'**aire**, pas de longueur.'],
               'Un périmètre mesure-t-il une longueur ou une surface ?')],
    specs_vf(0, False, {'L': 7, 'l': 3}) + specs_vf(1, True, {'c': 5}) + specs_vf(2, False),
    'Vrai ou faux : L + l n\'est que la moitié du tour, P = 4 × c (côté tiré), un périmètre ne'
    ' s\'écrit pas en cm²', cours=True))


# =============================================================================================
# A. Périmètre du carré et du rectangle · Méthodes
# =============================================================================================

ajouter('M1-methode-meme-unite-perimetre-rectangle', modele(
    'Méthode : la même unité avant le périmètre d\'un rectangle', N_PER, '6-199',
    [choix('Un rectangle mesure ${{a}}~\\unit{m}$ sur ${{b}}~\\unit{cm}$. Avant de calculer son'
           ' périmètre, que faut-il faire ?',
           'Écrire les deux longueurs dans la même unité',
           ['Ajouter directement ${{a}}$ et ${{b}}$',
            'Multiplier ${{a}}$ par ${{b}}$',
            'Garder ${{a}}~\\unit{m}$ et ${{b}}~\\unit{cm}$ tels quels dans le même calcul'],
           [r'On ne peut additionner que des longueurs écrites dans la ' + PM(r'\text{même unité}')
            + r' : ici ${{a}}~\unit{m} = {{eval:100*a}}~\unit{cm}$, puis'
            r' $P = 2 \times ({{eval:100*a}} + {{b}})$ en $\unit{cm}$.',
            r'Ajouter ${{a}}$ et ${{b}}$, c\'est ajouter des mètres et des centimètres : le résultat'
            r' ne veut rien dire. Multiplier les longueurs donne une aire, pas un périmètre. Et un'
            r' calcul ne peut pas garder deux unités différentes.'],
           'Peut-on ajouter des mètres et des centimètres sans rien changer ?',
           [('a', '2..9'), ('b', '15..95')])],
    specs_choix(0, 'même unité', ['ajouter a et b', 'a × b', 'deux unités'], {'a': 3, 'b': 40}),
    'Choix de la démarche : écrire les longueurs dans la même unité avant le périmètre (longueurs'
    ' tirées ; pièges : ajouter, multiplier, garder deux unités)', delay=45))

ajouter('M2-methode-cote-carre-perimetre', modele(
    'Méthode : le côté d\'un carré d\'après son périmètre', N_PER, '6-144',
    [choix('Un carré a un périmètre de ${{p}}~\\unit{cm}$. Comment trouver la longueur de son côté ?',
           'Diviser ${{p}}$ par $4$',
           ['Diviser ${{p}}$ par $2$', 'Multiplier ${{p}}$ par $4$', 'Soustraire $4$ à ${{p}}$'],
           [r'Un carré a quatre côtés de même longueur : $P = 4 \times c$. Le côté est donc'
            r' ' + PM(r'{{p}} \div 4') + '.',
            r'Diviser par $2$ donne deux côtés, la moitié du tour. Multiplier par $4$ donne une'
            r' longueur plus grande que le tour entier. Retirer $4$ ne partage pas le tour en quatre.'],
           'Le tour d\'un carré est fait de combien de côtés égaux ?',
           [('c', '3..15'), ('p', 'eval:4*c')])],
    specs_choix(0, '÷ 4', ['÷ 2', '× 4', '− 4'], {'c': 6}),
    'Choix de la démarche : côté d\'un carré = périmètre ÷ 4 (périmètre tiré ; pièges : ÷ 2, × 4,'
    ' − 4)', delay=45))

ajouter('M3-methode-largeur-rectangle-perimetre', modele(
    'Méthode : la largeur d\'un rectangle d\'après son périmètre', N_PER, '6-199',
    [choix('Un rectangle a un périmètre de ${{p}}~\\unit{cm}$ et une longueur de ${{L}}~\\unit{cm}$.'
           ' Comment trouver sa largeur ?',
           'Diviser ${{p}}$ par $2$, puis retirer ${{L}}$',
           ['Retirer ${{L}}$ de ${{p}}$', 'Diviser ${{p}}$ par $4$',
            'Diviser ${{p}}$ par $2$, et s\'arrêter là'],
           [r'Le tour du rectangle, c\'est deux fois « une longueur plus une largeur ». La moitié du'
            r' périmètre, ${{p}} \div 2$, vaut donc une longueur plus une largeur.',
            r'On retire ensuite la longueur : la largeur est ' + PM(r'{{p}} \div 2 - {{L}}') + '.',
            r'Retirer ${{L}}$ de ${{p}}$ oublie qu\'il y a deux longueurs et deux largeurs. Diviser'
            r' par $4$ ne marche que pour un carré. La moitié du périmètre contient encore la'
            r' longueur.'],
           'La moitié du tour du rectangle, c\'est quelles longueurs ?',
           [('L', '6..12'), ('l', '2..5'), ('p', 'eval:2*(L+l)')])],
    specs_choix(0, '÷ 2 puis − L', ['P − L', '÷ 4', '÷ 2 seulement'], {'L': 8, 'l': 3}),
    'Choix de la démarche : largeur = périmètre ÷ 2 − longueur (valeurs tirées ; pièges : P − L,'
    ' ÷ 4, ÷ 2 seulement)', delay=45))


# =============================================================================================
# B. Périmètre du disque · Cours
# =============================================================================================

ajouter('C3-cours-carte-perimetre-disque', modele(
    'Cours : le périmètre d\'un disque', N_DISQ, '6-146',
    [carte_v('Comment calculer le périmètre d\'un disque de diamètre $D$ et de rayon $R$ ?' + FIG_C3,
             [r'Le **périmètre d\'un disque** (on dit aussi « périmètre du cercle ») est la longueur'
              r' du cercle qui le borde : $P = \pi \times D = 2 \times \pi \times R$.',
              r'Le périmètre est **proportionnel au diamètre** : le coefficient est le nombre $\pi$,'
              r' avec $\pi \approx 3{,}14$.',
              r'Pour un diamètre de $12~\unit{cm}$ : **valeur exacte** $P = 12\pi~\unit{cm}$ ; **valeur'
              r' approchée** $P \approx 3{,}14 \times 12 \approx 37{,}7~\unit{cm}$.'],
             'Le diamètre est le double du rayon.')],
    [], 'Carte de cours : P = π × D = 2 × π × R ; proportionnel au diamètre, π ≈ 3,14 ; valeur'
    ' exacte et valeur approchée', cours=True, carte=True))


# =============================================================================================
# B. Périmètre du disque · Méthodes
# =============================================================================================

ajouter('M4-methode-perimetre-disque-rayon', modele(
    'Méthode : le périmètre d\'un disque d\'après son rayon', N_DISQ, '6-147',
    [choix('Un disque a un rayon de ${{r}}~\\unit{cm}$. Comment calculer son périmètre ?',
           'Calculer $2 \\times \\pi \\times {{r}}$ : doubler le rayon pour avoir le diamètre, puis'
           ' multiplier par $\\pi$',
           ['Calculer $\\pi \\times {{r}}$', 'Calculer $\\pi \\times {{r}} \\times {{r}}$',
            'Calculer $2 \\times {{r}}$'],
           [r'Le périmètre d\'un disque est $\pi \times D$, et le diamètre est le double du rayon :'
            r' $P = ' + P(r'2 \times \pi \times {{r}}') + '$.',
            r'$\pi \times {{r}}$ n\'est que la moitié du tour : c\'est le diamètre qu\'on multiplie'
            r' par $\pi$. $\pi \times {{r}} \times {{r}}$ est l\'aire du disque. $2 \times {{r}}$ est'
            r' le diamètre, pas le tour.'],
           'Avec quelle longueur multiplie-t-on par $\\pi$ : le rayon ou le diamètre ?',
           [('r', '2..9')])],
    specs_choix(0, '2 × π × R', ['π × R', 'π × R × R', '2 × R'], {'r': 4}),
    'Choix de la démarche : périmètre d\'un disque de rayon R = 2 × π × R (rayon tiré ; pièges :'
    ' π × R, π × R × R, 2 × R)', delay=45))

ajouter('M5-methode-perimetre-disque-exacte-approchee', modele(
    'Méthode : périmètre d\'un disque, valeur exacte ou approchée', N_DISQ, '6-147',
    [choix('Un disque a un diamètre de ${{eval:k+0.5;d}}~\\unit{cm}$. On demande la **valeur exacte**'
           ' de son périmètre. Que faut-il faire ?',
           'Garder $\\pi$ dans le résultat : écrire ${{eval:k+0.5;d}}\\pi~\\unit{cm}$',
           ['Remplacer $\\pi$ par $3$',
            'Remplacer $\\pi$ par $3{,}14$',
            'Arrondir ${{eval:k+0.5;d}}$ à l\'unité, puis multiplier par $\\pi$'],
           [r'$\pi$ n\'a pas d\'écriture décimale exacte : la **valeur exacte** du périmètre garde'
            r' $\pi$, ' + PM(r'P = {{eval:k+0.5;d}}\pi~\unit{cm}') + '.',
            r'Remplacer $\pi$ par $3$ ou par $3{,}14$ donne une valeur **approchée**, pas la valeur'
            r' exacte. Arrondir le diamètre change la longueur du disque : le résultat n\'est plus'
            r' exact.'],
           'Le nombre $3{,}14$ est-il exactement égal à $\\pi$ ?',
           [('k', '3..9')]),
     choix('Un disque a un diamètre de ${{eval:k+0.5;d}}~\\unit{cm}$. On demande son périmètre **avec'
           ' $\\pi \\approx 3{,}14$**. Que faut-il faire ?',
           'Multiplier ${{eval:k+0.5;d}}$ par $3{,}14$',
           ['Multiplier ${{eval:k+0.5;d}}$ par $3$',
            'Écrire ${{eval:k+0.5;d}}\\pi$ sans remplacer $\\pi$',
            'Arrondir ${{eval:k+0.5;d}}$ à l\'unité, puis multiplier par $3{,}14$'],
           [r'On demande une valeur approchée avec $\pi \approx 3{,}14$ : on calcule'
            r' ' + PM(r'3{,}14 \times {{eval:k+0.5;d}}') + r', en $\unit{cm}$.',
            r'Remplacer $\pi$ par $3$ n\'est pas ce qui est demandé, et c\'est moins précis. Écrire'
            r' ${{eval:k+0.5;d}}\pi$ donne la valeur exacte, pas la valeur avec $3{,}14$. Arrondir le'
            r' diamètre d\'abord ajoute une erreur avant même le calcul.'],
           'Quelle valeur de $\\pi$ l\'énoncé te dit-il d\'utiliser ?',
           [('k', '3..9')])],
    specs_choix(0, 'garder π', ['π = 3', 'π = 3,14', 'arrondir le diamètre'], {'k': 7})
    + specs_choix(1, '× 3,14', ['× 3', 'garder π', 'arrondir le diamètre'], {'k': 7}),
    'Choix de la démarche : valeur exacte (garder π) ou approchée (× 3,14) du périmètre d\'un disque'
    ' (diamètre décimal tiré ; pièges : π = 3, 3,14 dans une valeur exacte, arrondir le diamètre)',
    delay=45))

ajouter('M6-methode-perimetre-disque-plus-grand', modele(
    'Méthode : périmètre d\'un disque plus grand, sans π', N_DISQ, '6-145',
    [choix('Un disque a un périmètre de ${{p}}~\\unit{cm}$. Un autre disque a un diamètre ${{k}}$ fois'
           ' plus grand. Comment trouver le périmètre du second disque ?',
           'Multiplier ${{p}}$ par ${{k}}$',
           ['Ajouter ${{k}}$ à ${{p}}$',
            'Multiplier ${{p}}$ par ${{k}}$, puis encore par ${{k}}$',
            'On ne peut pas, sans connaître le diamètre du premier disque'],
           [r'Le périmètre d\'un disque est **proportionnel à son diamètre** ($P = \pi \times D$) :'
            r' si le diamètre est ${{k}}$ fois plus grand, le périmètre aussi. On calcule'
            r' ' + PM(r'{{p}} \times {{k}}') + '.',
            r'Ajouter ${{k}}$ ne tient pas compte de la proportionnalité. Multiplier deux fois par'
            r' ${{k}}$, c\'est ce qui arrive à l\'aire, pas au périmètre. Et la proportionnalité suffit :'
            r' pas besoin de connaître le diamètre.'],
           'Quand le diamètre est multiplié par un nombre, que devient le périmètre ?',
           [('p', '12..40'), ('k', '2..5')])],
    specs_choix(0, '× k', ['+ k', '× k × k', 'impossible'], {'p': 25, 'k': 3}),
    'Choix de la démarche : diamètre k fois plus grand, périmètre k fois plus grand (valeurs tirées ;'
    ' pièges : + k, × k × k, impossible sans le diamètre)', delay=45))


# =============================================================================================
# C. Périmètres de figures composées · Méthodes
# =============================================================================================

ajouter('M7-methode-longueurs-contour', modele(
    'Méthode : quelles longueurs compter dans un périmètre', N_PER, '6-148',
    [choix('Cette figure est formée d\'un rectangle $ABCD$ et d\'un demi-disque accolé au côté $[BC]$.'
           + FIG_M7 + '\n\nPour calculer son périmètre, quelles longueurs faut-il additionner ?',
           'Les longueurs $AB$, $AD$, $DC$ et celle du demi-cercle',
           ['Les longueurs des quatre côtés $AB$, $BC$, $CD$ et $DA$',
            'Le périmètre du rectangle $ABCD$ et le périmètre du disque de diamètre $[BC]$',
            'Les longueurs $AB$, $AD$, $DC$, celle du demi-cercle et la longueur $BC$'],
           [r'Le périmètre est la longueur du **contour** : on suit le bord de la figure et on ne'
            r' compte que ce qu\'on rencontre, ' + PM(r'AB, AD, DC \text{ et le demi-cercle}') + '.',
            r'Le segment $[BC]$ est **à l\'intérieur** de la figure : il n\'est pas sur le contour.'
            r' Compter tous les segments tracés oublie le demi-cercle et compte $[BC]$ ; ajouter les'
            r' deux périmètres compte $[BC]$ et un cercle entier.'],
           'Suis le bord de la figure avec le doigt : le segment $[BC]$ est-il sur ton chemin ?')],
    specs_choix(0, 'contour seulement', ['tous les segments', 'deux périmètres',
                                          'contour et segment intérieur']),
    'Choix de la démarche : ne compter que les morceaux du contour d\'un rectangle et d\'un'
    ' demi-disque accolés (pièges : tous les segments tracés, les deux périmètres, le segment'
    ' intérieur)', delay=45))

ajouter('M8-methode-perimetre-demi-disque', modele(
    'Méthode : le périmètre d\'un demi-disque', N_PER, '6-148',
    [choix('Un demi-disque a un diamètre de ${{d}}~\\unit{cm}$. Comment calculer son périmètre ?',
           'Prendre la moitié de $\\pi \\times {{d}}$, puis ajouter ${{d}}$',
           ['Prendre la moitié de $\\pi \\times {{d}}$, et s\'arrêter là',
            'Calculer $\\pi \\times {{d}}$, puis ajouter ${{d}}$',
            'Prendre la moitié de $\\pi \\times {{d}}$, puis ajouter ${{eval:d/2}}$'],
           [r'Le contour d\'un demi-disque est fait d\'un **demi-cercle** et de son **diamètre**.',
            r'Le demi-cercle mesure la moitié de $\pi \times {{d}}$ ; on ajoute le diamètre :'
            r' ' + PM(r'\pi \times {{d}} \div 2 + {{d}}') + '.',
            r'Sans ajouter ${{d}}$, on oublie le bord droit. $\pi \times {{d}}$ est le cercle entier.'
            r' ${{eval:d/2}}$ est le rayon, alors que le bord droit est le diamètre.'],
           'Suis le contour d\'un demi-disque : il y a une partie courbe et une partie droite.',
           [('h', '2..10'), ('d', 'eval:2*h')])],
    specs_choix(0, 'moitié de π × D + D', ['moitié seulement', 'π × D + D', 'moitié + R'],
                {'h': 4}),
    'Choix de la démarche : périmètre d\'un demi-disque = moitié de π × D + D (diamètre tiré ;'
    ' pièges : moitié seulement, π × D + D, + R)', delay=45))


# =============================================================================================
# D. Problèmes de longueurs · Problèmes
# =============================================================================================

P1_PORTAIL = ('Tu as oublié de retirer le portail : le grillage fait tout le tour du terrain, sauf la'
              ' largeur du portail.')
P1_DEMI = 'Tu n\'as fait que la moitié du tour : un rectangle a deux longueurs et deux largeurs.'
P1_DEUX = ('Tu as retiré le portail deux fois : il n\'y a qu\'un portail, on enlève sa largeur une'
           ' seule fois.')

ajouter('P1-probleme-cloture-portail', modele(
    'Problème : une clôture avec un portail', N_PER, '6-149',
    [saisie('Un terrain rectangulaire mesure ${{L}}~\\unit{m}$ sur ${{l}}~\\unit{m}$. On veut'
            ' l\'entourer d\'un grillage, sauf à l\'endroit du portail, large de ${{p}}~\\unit{m}$.\n\n'
            'Quelle longueur de grillage faut-il ?\n\n$$?~\\unit{m}$$',
            '{{eval:2*(L+l)-p}}',
            [E('{{eval:2*(L+l)}}', P1_PORTAIL, 'Portail pas retiré'),
             E('{{eval:L+l-p}}', P1_DEMI, 'Moitié du tour'),
             E('{{eval:2*(L+l)-2*p}}', P1_DEUX, 'Portail retiré deux fois')],
            [r'**Le tour du terrain** : $2 \times ({{L}} + {{l}}) = {{eval:2*(L+l)}}~\unit{m}$.',
             r'**Sans le portail** : ${{eval:2*(L+l)}} - {{p}} = ' + P(r'{{eval:2*(L+l)-p}}~\unit{m}')
             + r'$ de grillage.'],
            'Commence par le tour complet du terrain. Que faut-il faire ensuite pour le portail ?',
            [('L', '20..60'), ('l', '10..35'), ('p', '2..5')], ['L>l'])],
    specs_saisie(0, {'L': 40, 'l': 25, 'p': 3}, 127,
                 [(130, P1_PORTAIL), (62, P1_DEMI), (124, P1_DEUX)]),
    'Problème : grillage autour d\'un terrain rectangulaire, portail retiré, 2 × (L + l) − p'
    ' (valeurs tirées ; erreurs prévues : portail pas retiré, moitié du tour, portail retiré deux'
    ' fois)', delay=90))

P2_TOURS = ('Tu as trouvé la distance pour un seul tour de roue : il faut encore la multiplier par le'
            ' nombre de tours.')
P2_RAYON = ('Tu as multiplié le rayon par 3,14 : pour un tour de roue, c\'est le diamètre qu\'on'
            ' multiplie par 3,14.')
P2_DOUBLE = ('Tu as multiplié le diamètre par deux fois 3,14 : un tour de roue mesure 3,14 fois le'
             ' diamètre, sans doubler.')

ajouter('P2-probleme-distance-roue', modele(
    'Problème : la distance parcourue par une roue', N_PER, '6-149',
    [saisie('La roue d\'un vélo a un diamètre de ${{D}}~\\unit{cm}$. Elle fait ${{n}}$ tours sans'
            ' glisser. On prend $\\pi \\approx 3{,}14$.\n\nQuelle distance le vélo a-t-il parcourue, en'
            ' mètres ?\n\n$$?~\\unit{m}$$',
            '{{eval:314*j*k/10;d}}',
            [E('{{eval:314*j/1000;d}}', P2_TOURS, 'Nombre de tours oublié'),
             E('{{eval:157*j*k/10;d}}', P2_RAYON, 'π × R au lieu de π × D'),
             E('{{eval:628*j*k/10;d}}', P2_DOUBLE, '2 × π × D')],
            [r'**Un tour de roue** : le périmètre de la roue, $3{,}14 \times {{D}} ='
             r' {{eval:314*j/10;d}}~\unit{cm}$.',
             r'**${{n}}$ tours** : ${{eval:314*j/10;d}} \times {{n}} = {{eval:314*j*k*10;d}}~\unit{cm}$.',
             r'**En mètres** ($1~\unit{m} = 100~\unit{cm}$) : ${{eval:314*j*k*10;d}} \div 100 = '
             + P(r'{{eval:314*j*k/10;d}}~\unit{m}') + '$.'],
            'Quand la roue fait un tour, quelle longueur parcourt-elle ? Pense ensuite au nombre de'
            ' tours, puis à l\'unité demandée.',
            [('j', '4..7'), ('k', '1..3'), ('D', 'eval:10*j'), ('n', 'eval:100*k')])],
    specs_saisie(0, {'j': 5, 'k': 2}, F(314, 1),
                 [(F(157, 100), P2_TOURS), (157, P2_RAYON), (628, P2_DOUBLE)]),
    'Problème : distance parcourue par une roue de diamètre D en n tours, π ≈ 3,14, réponse en m'
    ' (valeurs tirées ; erreurs prévues : n oublié, π × R, 2 × π × D)', delay=90, shared=DECIMAL))

P3_NOEUD = ('Tu as oublié le nœud : le ruban fait le tour du couvercle, puis il en faut encore pour le'
            ' nœud.')
P3_DOUBLE = ('Tu as doublé le tour du couvercle : avec le diamètre, le tour se calcule en multipliant'
             ' par 3,14, sans multiplier par deux.')
P3_MOITIE = 'Tu n\'as compté que la moitié du tour : le ruban fait tout le tour du couvercle.'

ajouter('P3-probleme-ruban-boite-ronde', modele(
    'Problème : le ruban d\'une boîte ronde', N_PER, '6-149',
    [saisie('Le couvercle d\'une boîte ronde a un diamètre de ${{D}}~\\unit{cm}$. On colle un ruban'
            ' tout autour du couvercle, et on garde ${{n}}~\\unit{cm}$ de plus pour faire un nœud. On'
            ' prend $\\pi \\approx 3{,}14$.\n\nQuelle longueur de ruban faut-il ?\n\n'
            '$$?~\\unit{cm}$$',
            '{{eval:157*m/10+n;d}}',
            [E('{{eval:157*m/10;d}}', P3_NOEUD, 'Nœud oublié'),
             E('{{eval:314*m/10+n;d}}', P3_DOUBLE, '2 × π × D'),
             E('{{eval:157*m/20+n;d}}', P3_MOITIE, 'Moitié du tour')],
            [r'**Le tour du couvercle** : $3{,}14 \times {{D}} = {{eval:157*m/10;d}}~\unit{cm}$.',
             r'**Avec le nœud** : ${{eval:157*m/10;d}} + {{n}} = ' + P(r'{{eval:157*m/10+n;d}}~\unit{cm}')
             + r'$ de ruban.'],
            'Le ruban fait le tour d\'un disque : quelle formule donne ce tour avec le diamètre ?'
            ' N\'oublie pas le nœud.',
            [('m', '2..6'), ('D', 'eval:5*m'), ('n', '20..40')])],
    specs_saisie(0, {'m': 4, 'n': 25}, F(878, 10),
                 [(F(628, 10), P3_NOEUD), (F(1506, 10), P3_DOUBLE), (F(564, 10), P3_MOITIE)]),
    'Problème : ruban autour d\'un couvercle rond de diamètre D, plus n cm pour le nœud, π ≈ 3,14'
    ' (valeurs tirées ; erreurs prévues : nœud oublié, 2 × π × D, moitié du tour)', delay=90,
    shared=DECIMAL))

P4_MELANGE = ('Tu as additionné des mètres et des centimètres : écris d\'abord la longueur du cadre en'
              ' centimètres.')
P4_DEMI = ('Tu n\'as fait que la moitié du tour : la bordure longe les deux longueurs et les deux'
           ' largeurs du cadre.')
P4_DIX = 'Un mètre fait cent centimètres, pas dix : reprends la conversion de la longueur.'

ajouter('P4-probleme-bordure-cadre', modele(
    'Problème : la bordure d\'un cadre', N_PER, '6-149',
    [saisie('Un cadre rectangulaire mesure ${{a}}~\\unit{m}$ sur ${{b}}~\\unit{cm}$. On colle une'
            ' bordure dorée tout autour.\n\nQuelle longueur de bordure faut-il, en centimètres ?\n\n'
            '$$?~\\unit{cm}$$',
            '{{eval:2*(100*a+b)}}',
            [E('{{eval:2*(a+b)}}', P4_MELANGE, 'Unités mélangées'),
             E('{{eval:100*a+b}}', P4_DEMI, 'Moitié du tour'),
             E('{{eval:2*(10*a+b)}}', P4_DIX, '1 m = 10 cm')],
            [r'**Même unité** : ${{a}}~\unit{m} = {{eval:100*a}}~\unit{cm}$.',
             r'**Le tour du cadre** : $2 \times ({{eval:100*a}} + {{b}}) = '
             + P(r'{{eval:2*(100*a+b)}}~\unit{cm}') + r'$ de bordure.'],
            'Les deux longueurs ne sont pas dans la même unité : que faut-il faire avant de calculer'
            ' le tour ?',
            [('a', '1..2'), ('b', '30..90')])],
    specs_saisie(0, {'a': 2, 'b': 45}, 490, [(94, P4_MELANGE), (245, P4_DEMI), (130, P4_DIX)]),
    'Problème : bordure d\'un cadre de a m sur b cm, en cm (valeurs tirées ; erreurs prévues :'
    ' unités mélangées, moitié du tour, 1 m = 10 cm)', delay=90))


# ---------------------------------------------------------------------------------------------
# Vérification des plages : aucune erreur prévue n'égale la bonne réponse, sur aucun tirage
# ---------------------------------------------------------------------------------------------


def verifier_plages():
    n = 0
    for L in range(20, 61):
        for l in range(10, 36):
            if not L > l:
                continue
            for p in range(2, 6):
                juste = 2 * (L + l) - p
                for err in (2 * (L + l), L + l - p, 2 * (L + l) - 2 * p):
                    assert err != juste, ('P1', L, l, p)
                n += 1
    for j in range(4, 8):
        for k in range(1, 4):
            juste = F(314 * j * k, 10)
            for err in (F(314 * j, 1000), F(157 * j * k, 10), F(628 * j * k, 10)):
                assert err != juste, ('P2', j, k)
            n += 1
    for m in range(2, 7):
        for nn in range(20, 41):
            juste = F(157 * m, 10) + nn
            for err in (F(157 * m, 10), F(314 * m, 10) + nn, F(157 * m, 20) + nn):
                assert err != juste, ('P3', m, nn)
            assert juste < 10000
            n += 1
    for a in range(1, 3):
        for b in range(30, 91):
            juste = 2 * (100 * a + b)
            for err in (2 * (a + b), 100 * a + b, 2 * (10 * a + b)):
                assert err != juste, ('P4', a, b)
            n += 1
    return n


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


print(verifier_plages(), 'tirages des problèmes vérifiés (aucune erreur prévue = bonne réponse)')
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
