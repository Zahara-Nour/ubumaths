"""Écrit les 14 modèles neufs du chantier series-6e-angles (6e, « Mesurer une ouverture : les angles »)
dans scripts/questions/6e-series-angles/.

Phase 0 validée par David le 2026-12-14 : docs/archive/wip/series-6e-angles-progress.md, section
« Lot des modèles : phase 0 », groupes A à G.

Formes (comme le lot series-6e-cercle) :
- Cours : cartes à retourner (C1, C2, C4, C6 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C3, C5, C7 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite
  en premier, index 0), ou étapes à ranger (M3, M5, M6 : `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune case à saisie : pas d'erreur
prévue à écrire (cases choix et ranger), le piège de chaque proposition fausse est dit dans la correction.

Rangement : chaque modèle sous le nœud de son groupe (Angles, mesure en degrés, construction,
médiatrice et bissectrice).

Usage : python3 docs/wip/questions/series-6e-angles.py scripts/questions/6e-series-angles
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_ANGLES = 'Grandeurs et mesures > Angles'
N_MESURE = 'Grandeurs et mesures > Angles > mesure en degrés'
N_CONSTRUCTION = 'Grandeurs et mesures > Angles > construction'
N_BISSECTRICE = 'Géométrie > Figures planes > médiatrice et bissectrice'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-cercle)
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


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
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


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('35') → \\textcolor{…}{35}."""
    return PRIM + '{' + x + '}'


# Ordre affiché des étapes à ranger (ranger-attendus.ts, specs à variables fixées).
ORDRE_M3 = ['2', '0', '1']
ORDRE_M5 = ['3', '0', '1', '2']
ORDRE_M6 = ['2', '0', '1']

# Figures
FIG_C1 = '''

```figure
fenetre: -1 ; 7 ; -1.2 ; 4.6
grille: non
description: Un angle xOy de sommet O, ses deux côtés [Ox) et [Oy), marqué par un arc.
---
O = point(0, 0, etiquette="bas")
X = point(6, 0, visible=faux)
Y = point(O, longueur=5, angle=50, visible=faux)
demidroite(O, X, couleur="bleu")
demidroite(O, Y, couleur="bleu")
texte(X, "x", dx=0.1, dy=0.3)
texte(Y, "y", dx=0.3, dy=0)
angle(X, O, Y, couleur="rouge", arcRadiusPx=40)
```'''

FIG_C2 = '''

```figure
fenetre: -5 ; 5 ; -1 ; 4.6
grille: non
description: Trois points A, O, C alignés et une demi-droite [OB) ; les angles AOB (bleu) et BOC (rouge) ont le sommet O et le côté [OB) en commun, de part et d'autre de ce côté.
---
O = point(0, 0, etiquette="bas")
A = point(4.5, 0, etiquette="bas")
C = point(-4.5, 0, etiquette="bas")
B = point(O, longueur=4.2, angle=60, etiquette="haut")
segment(A, C)
demidroite(O, B)
angle(A, O, B, couleur="bleu", arcRadiusPx=40)
angle(B, O, C, couleur="rouge", arcRadiusPx=55)
T1 = point(O, longueur=1.6, angle=30, visible=faux)
texte(T1, "60°")
T2 = point(O, longueur=1.9, angle=120, visible=faux)
texte(T2, "120°")
```'''

FIG_C4 = '''

```figure
fenetre: -1 ; 7 ; -1.2 ; 4.6
grille: non
description: Un angle AOB de sommet O qui mesure 50 degrés, marqué par un arc.
---
O = point(0, 0, etiquette="bas")
A = point(6, 0, etiquette="bas")
B = point(O, longueur=5.5, angle=50, etiquette="haut")
demidroite(O, A)
demidroite(O, B)
angle(A, O, B, couleur="rouge", arcRadiusPx=40)
T = point(O, longueur=1.7, angle=25, visible=faux)
texte(T, "50°")
```'''

FIG_C6 = '''

```figure
fenetre: -1 ; 7 ; -1.2 ; 6.4
grille: non
description: Un angle AOB et sa bissectrice [Oz) ; les deux angles AOz et zOB sont codés par le même double arc.
---
O = point(0, 0, etiquette="bas")
A = point(6, 0, etiquette="bas")
B = point(O, longueur=6, angle=70, etiquette="droite")
Z = point(O, longueur=6, angle=35, visible=faux)
demidroite(O, A)
demidroite(O, B)
demidroite(O, Z, couleur="rouge")
texte(Z, "z", dx=0.2, dy=0.2)
angle(A, O, Z, marque="arcs2", arcRadiusPx=60)
angle(Z, O, B, marque="arcs2", arcRadiusPx=60)
```'''


# =============================================================================================
# A. Vocabulaire des angles · Cours
# =============================================================================================

# C1 — carte, 6-168
VERSO_C1 = [
    r'Un **angle** est formé de deux demi-droites de même origine : cette origine est son **sommet**,'
    r' les deux demi-droites sont ses **côtés**.',
    r'On le note $\widehat{xOy}$ ou $\widehat{AOB}$ : la lettre du **sommet** est toujours **au'
    r' milieu**.',
    r'Selon sa mesure : **nul** $0^\circ$ ; **aigu** entre $0^\circ$ et $90^\circ$ ; **droit**'
    r' $90^\circ$ (codé par un petit carré) ; **obtus** entre $90^\circ$ et $180^\circ$ ; **plat**'
    r' $180^\circ$ (ses côtés sont dans le prolongement l\'un de l\'autre) ; **plein** $360^\circ$.']
ajouter('C1-cours-carte-angle-et-nature', modele(
    'Cours : un angle, sa notation et sa nature', N_ANGLES, '6-168',
    [carte_v('Qu\'est-ce qu\'un angle ? Comment le note-t-on ? Quels noms donne-t-on à un angle'
             ' selon sa mesure ?' + FIG_C1, VERSO_C1,
             'Pense aux angles de référence : l\'angle droit et l\'angle plat.')],
    [], 'Carte de cours : sommet, côtés, notation avec le sommet au milieu ; angles nul, aigu, droit,'
    ' obtus, plat, plein', cours=True, carte=True))

# C2 — carte, 6-168
VERSO_C2 = [
    r'Deux angles sont **adjacents** s\'ils ont le **même sommet**, un **côté commun**, et s\'ils sont'
    r' **de part et d\'autre** de ce côté : ici $\widehat{AOB}$ et $\widehat{BOC}$.',
    r'Deux angles sont **opposés par le sommet** si les côtés de l\'un prolongent les côtés de'
    r' l\'autre : on les voit face à face quand deux droites se coupent.',
    r'Deux angles sont **supplémentaires** si la somme de leurs mesures est $180^\circ$ : ici'
    r' $60^\circ+120^\circ=' + P(r'180^\circ') + r'$. Ils ne sont pas forcément adjacents.']
ajouter('C2-cours-carte-adjacents-opposes-supplementaires', modele(
    'Cours : angles adjacents, opposés par le sommet, supplémentaires', N_ANGLES, '6-168',
    [carte_v('Que veulent dire « angles adjacents », « angles opposés par le sommet » et « angles'
             ' supplémentaires » ?' + FIG_C2, VERSO_C2,
             'Regarde ce que les deux angles ont en commun : le sommet, un côté, la somme de leurs'
             ' mesures.')],
    [], 'Carte de cours : angles adjacents, opposés par le sommet, supplémentaires (somme de'
    ' 180 degrés)', cours=True, carte=True))

# C3 — vrai ou faux, 6-168
ajouter('C3-cours-vrai-faux-angles', modele(
    'Cours : vrai ou faux sur le vocabulaire des angles', N_ANGLES, '6-168',
    [vrai_faux('Dans l\'angle $\\widehat{ABC}$, le sommet de l\'angle est le point $B$.', True,
               [r'Dans la notation d\'un angle, la lettre du **sommet** est toujours **au milieu** :'
                r' le sommet de $\widehat{ABC}$ est $' + P('B') + '$.'],
               'Où est écrite la lettre du sommet dans la notation d\'un angle ?'),
     vrai_faux('Un angle obtus mesure plus de $180^\\circ$.', False,
               [r'Un angle **obtus** mesure entre $90^\circ$ et $180^\circ$ : il est plus grand qu\'un'
                r' angle droit, mais plus petit qu\'un angle plat.'],
               'Compare un angle obtus à l\'angle droit et à l\'angle plat.'),
     vrai_faux('Deux angles supplémentaires sont toujours adjacents.', False,
               [r'Deux angles sont **supplémentaires** quand la somme de leurs mesures est'
                r' $180^\circ$, où qu\'ils soient.',
                r'Ils peuvent être adjacents, mais aussi éloignés, par exemple deux angles de deux'
                r' figures différentes.'],
               'La définition de « supplémentaires » parle-t-elle de la position des angles ?')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False),
    'Vrai ou faux : le sommet est la lettre du milieu, un angle obtus mesure moins de 180 degrés,'
    ' des angles supplémentaires ne sont pas forcément adjacents', cours=True))


# =============================================================================================
# B. Calculer un angle sur une figure · Méthodes
# =============================================================================================

# M1 — choix, 6-168
ajouter('M1-methode-complement-angle-droit-ou-plat', modele(
    'Méthode : quel calcul pour l\'angle qui reste dans un angle droit ou plat', N_ANGLES, '6-168',
    [choix('La demi-droite $[AD)$ partage l\'angle **droit** $\\widehat{BAC}$ en deux angles. On sait'
           ' que $\\widehat{BAD}={{x}}^\\circ$. Comment trouver $\\widehat{DAC}$ ?',
           'Calculer $90^\\circ-{{x}}^\\circ$',
           ['Calculer $180^\\circ-{{x}}^\\circ$', 'Calculer ${{x}}^\\circ+90^\\circ$',
            'Le mesurer au rapporteur sur la figure'],
           [r'Les deux angles $\widehat{BAD}$ et $\widehat{DAC}$ forment ensemble l\'angle droit :'
            r' $\widehat{BAD}+\widehat{DAC}=90^\circ$.',
            r'Donc $\widehat{DAC}=' + P(r'90^\circ-{{x}}^\circ') + r'$. $180^\circ$ irait pour un'
            r' angle plat ; on n\'ajoute pas, puisque $\widehat{DAC}$ est une partie de l\'angle droit.'],
           'Les deux angles mis ensemble forment l\'angle droit : combien mesure-t-il ?',
           [('x', '20..70')]),
     choix('Les points $B$, $A$ et $C$ sont alignés : l\'angle $\\widehat{BAC}$ est **plat**. La'
           ' demi-droite $[AD)$ le partage en deux angles, et $\\widehat{BAD}={{x}}^\\circ$. Comment'
           ' trouver $\\widehat{DAC}$ ?',
           'Calculer $180^\\circ-{{x}}^\\circ$',
           ['Calculer $90^\\circ-{{x}}^\\circ$', 'Calculer ${{x}}^\\circ+90^\\circ$',
            'Le mesurer au rapporteur sur la figure'],
           [r'Les deux angles $\widehat{BAD}$ et $\widehat{DAC}$ forment ensemble l\'angle plat :'
            r' $\widehat{BAD}+\widehat{DAC}=180^\circ$ (ils sont supplémentaires).',
            r'Donc $\widehat{DAC}=' + P(r'180^\circ-{{x}}^\circ') + r'$. $90^\circ$ irait pour un'
            r' angle droit.'],
           'Trois points alignés : combien mesure l\'angle plat ?',
           [('x', '20..160')], ['x!=90'])],
    specs_choix(0, '90 − x', ['180 − x', 'x + 90', 'rapporteur'], {'x': 35})
    + specs_choix(1, '180 − x', ['90 − x', 'x + 90', 'rapporteur'], {'x': 35}),
    'Choix de la démarche : dans un angle droit, 90 − x ; dans un angle plat, 180 − x (mesure'
    ' tirée ; pièges : l\'autre soustraction, x + 90, le rapporteur)', delay=45))

# M2 — choix, 6-168
ajouter('M2-methode-calculer-pas-mesurer', modele(
    'Méthode : calculer un angle plutôt que le mesurer sur une figure à main levée', N_ANGLES,
    '6-168',
    [choix('Sur une figure **tracée à main levée**, l\'angle $\\widehat{BAC}$ est codé droit et'
           ' $\\widehat{BAD}={{x}}^\\circ$, avec $[AD)$ entre $[AB)$ et $[AC)$. Pour connaître'
           ' $\\widehat{DAC}$, que faire ?',
           'Le calculer avec les mesures données',
           ['Le mesurer au rapporteur sur la figure', 'L\'estimer à l\'œil',
            'On ne peut pas le connaître'],
           [r'Une figure à main levée n\'est pas en vraie grandeur : ses angles ne sont pas'
            r' exacts, ni au rapporteur, ni à l\'œil.',
            r'On utilise les **données** : ici $\widehat{DAC}=' + P(r'90^\circ-{{x}}^\circ') + '$.'],
           'Une figure à main levée a-t-elle des angles exacts ?',
           [('x', '20..70')])],
    specs_choix(0, 'calculer', ['rapporteur', 'à l\'œil', 'impossible'], {'x': 35}),
    'Choix de la démarche : sur une figure à main levée, calculer un angle avec les données (pièges :'
    ' le mesurer, l\'estimer, impossible)', delay=45))


# =============================================================================================
# C. Mesurer un angle · Cours
# =============================================================================================

# C4 — carte, 6-169
VERSO_C4 = [
    r'Un angle se mesure en **degrés** ($^\circ$) avec un **rapporteur** : l\'angle droit mesure'
    r' $90^\circ$, l\'angle plat $180^\circ$.',
    r'On place le **centre** du rapporteur sur le **sommet** $O$ et un $0$ sur le côté $[OA)$. On'
    r' lit où passe l\'autre côté **sur la graduation qui part de ce $0$** : ici $' + P(r'50^\circ')
    + '$.',
    r'Un rapporteur a deux graduations : on **estime d\'abord** (aigu ou obtus ?) pour ne pas lire'
    r' $130^\circ$ au lieu de $50^\circ$.',
    r'La mesure d\'un angle ne dépend pas de la longueur de ses côtés.']
ajouter('C4-cours-carte-mesurer-rapporteur', modele(
    'Cours : mesurer un angle au rapporteur', N_MESURE, '6-169',
    [carte_v('Comment mesure-t-on l\'angle $\\widehat{AOB}$ avec un rapporteur ?' + FIG_C4, VERSO_C4,
             'Où place-t-on le centre du rapporteur ? Et le $0$ ?')],
    [], 'Carte de cours : le degré, placer le rapporteur (centre sur le sommet, 0 sur un côté), lire'
    ' sur la bonne graduation, estimer d\'abord', cours=True, carte=True))

# C5 — vrai ou faux, 6-169
ajouter('C5-cours-vrai-faux-mesure', modele(
    'Cours : vrai ou faux sur la mesure d\'un angle', N_MESURE, '6-169',
    [vrai_faux('Si on prolonge les côtés d\'un angle, sa mesure augmente.', False,
               [r'La mesure d\'un angle dit **l\'ouverture** entre ses côtés, pas leur longueur.',
                r'Prolonger les côtés ne change pas l\'ouverture : la mesure reste la même.'],
               'Les côtés d\'un angle sont des demi-droites : ont-ils une longueur ?'),
     vrai_faux('Pour mesurer un angle, on pose le centre du rapporteur sur le sommet de l\'angle.',
               True,
               [r'Le **centre** du rapporteur va sur le **sommet**, puis on aligne un $0$ sur un'
                r' côté.'],
               'D\'où partent les deux côtés d\'un angle ?'),
     vrai_faux('Un angle obtus se lit sur la graduation qui donne un nombre plus petit que $90$.',
               False,
               [r'Un angle **obtus** mesure plus de $90^\circ$ : sur le rapporteur, on lit le nombre'
                r' **plus grand** que $90$.',
                r'Estimer d\'abord si l\'angle est aigu ou obtus évite de lire la mauvaise'
                r' graduation.'],
               'Un angle obtus est-il plus petit ou plus grand qu\'un angle droit ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : la mesure ne dépend pas de la longueur des côtés, centre du rapporteur sur le'
    ' sommet, un angle obtus se lit au-delà de 90', cours=True))


# =============================================================================================
# D. Mesurer un angle · Méthodes
# =============================================================================================

# M3 — ranger, 6-169
ajouter('M3-methode-etapes-mesurer-angle', modele(
    'Méthode : les étapes pour mesurer un angle au rapporteur', N_MESURE, '6-169',
    [ranger('On veut mesurer l\'angle $\\widehat{AOB}$ au rapporteur. Range les étapes dans'
            ' l\'ordre.',
            ['Placer le centre du rapporteur sur le sommet $O$',
             'Aligner un $0$ du rapporteur sur le côté $[OA)$',
             'Lire, sur la graduation qui part de ce $0$, où passe le côté $[OB)$'],
            [r'On place d\'abord le rapporteur : son **centre** sur le sommet, puis un $0$ sur un'
             r' côté.',
             r'On lit enfin sur la graduation qui **part de ce $0$** : l\'autre graduation donnerait'
             r' $180^\circ$ moins la mesure.'],
            'On ne peut pas lire une mesure tant que le rapporteur n\'est pas posé.')],
    specs_ranger(0, ORDRE_M3),
    'Étapes à ranger : centre sur le sommet, 0 sur un côté, lire sur la graduation qui part de ce 0',
    delay=45))

# M4 — choix, 6-169 ; k = 0 : aigu, k = 1 : obtus ; n de 20 à 70, l'autre nombre 180 − n.
ajouter('M4-methode-quelle-graduation-lire', modele(
    'Méthode : quelle graduation du rapporteur lire', N_MESURE, '6-169',
    [choix('On mesure un angle **{{if:k==0|aigu|obtus}}** au rapporteur. Le second côté passe sur'
           ' la graduation où on lit ${{n}}$ sur une échelle et ${{eval:180-n}}$ sur l\'autre.'
           ' Quelle est la mesure de l\'angle ?',
           '${{if:k==0|{{n}}|{{eval:180-n}}}}^\\circ$',
           ['${{if:k==0|{{eval:180-n}}|{{n}}}}^\\circ$', '$180^\\circ$',
            'On ne peut pas savoir'],
           [r'Un angle {{if:k==0|aigu mesure moins|obtus mesure plus}} de $90^\circ$ : des deux'
            r' nombres lus, c\'est le {{if:k==0|plus petit|plus grand}}.',
            r'L\'angle mesure $' + P(r'{{if:k==0|{{n}}|{{eval:180-n}}}}^\circ') + r'$. L\'autre'
            r' nombre se lit sur la graduation qui ne part pas du $0$ placé sur le premier côté.'],
           'Un angle {{if:k==0|aigu|obtus}} est-il plus petit ou plus grand qu\'un angle droit ?',
           [('k', '0..1'), ('n', '20..70')])],
    specs_choix(0, 'la graduation qui va avec la nature', ['l\'autre nombre', '180', 'impossible'],
                {'k': 1, 'n': 50})
    + specs_choix(0, 'aigu : le plus petit nombre', ['l\'autre nombre', '180', 'impossible'],
                  {'k': 0, 'n': 50}),
    'Choix de la démarche : estimer aigu ou obtus pour choisir entre n et 180 − n (nombres tirés ;'
    ' pièges : l\'autre nombre, 180, impossible)', delay=45))


# =============================================================================================
# E. Construire un angle · Méthodes
# =============================================================================================

# M5 — ranger, 6-170
ajouter('M5-methode-etapes-construire-angle', modele(
    'Méthode : les étapes pour construire un angle de mesure donnée', N_CONSTRUCTION, '6-170',
    [ranger('On veut construire la demi-droite $[Oy)$ telle que $\\widehat{xOy}={{a}}^\\circ$,'
            ' à partir de la demi-droite $[Ox)$. Range les étapes dans l\'ordre.',
            ['Placer le centre du rapporteur sur le point $O$',
             'Aligner un $0$ du rapporteur sur la demi-droite $[Ox)$',
             'Marquer un point à ${{a}}^\\circ$ sur la graduation qui part de ce $0$',
             'Tracer la demi-droite d\'origine $O$ qui passe par ce point'],
            [r'On pose le rapporteur comme pour mesurer : centre sur $O$, un $0$ sur $[Ox)$.',
             r'On marque le point à $' + P(r'{{a}}^\circ') + r'$ sur la graduation qui part de ce'
             r' $0$, puis on retire le rapporteur et on trace $[Oy)$.'],
            'On ne peut rien marquer tant que le rapporteur n\'est pas posé.',
            [('a', '25..155')], ['a!=90'])],
    specs_ranger(0, ORDRE_M5, {'a': 65}),
    'Étapes à ranger : centre en O, 0 sur [Ox), marquer à a degrés, tracer (mesure tirée)',
    delay=45))


# =============================================================================================
# F. Bissectrice d'un angle · Cours
# =============================================================================================

# C6 — carte, 6-171
VERSO_C6 = [
    r'La **bissectrice** d\'un angle est la demi-droite qui **part du sommet** et partage l\'angle en'
    r' **deux angles de même mesure**.',
    r'Chacun des deux angles mesure **la moitié** de l\'angle : ici $70^\circ\div2=' + P(r'35^\circ')
    + '$.',
    r'Sur une figure, on **code** les deux angles égaux par la même marque.']
ajouter('C6-cours-carte-bissectrice', modele(
    'Cours : la bissectrice d\'un angle', N_BISSECTRICE, '6-171',
    [carte_v('L\'angle $\\widehat{AOB}$ mesure $70^\\circ$ et $[Oz)$ est sa bissectrice. Qu\'est-ce'
             ' que la bissectrice d\'un angle ? Combien mesure $\\widehat{AOz}$ ?' + FIG_C6, VERSO_C6,
             'Regarde le codage : que disent les deux marques identiques ?')],
    [], 'Carte de cours : la bissectrice part du sommet et partage l\'angle en deux angles de même'
    ' mesure, la moitié de l\'angle ; codage', cours=True, carte=True))

# C7 — vrai ou faux, 6-171 ; a = 2h, de 40 à 160.
ajouter('C7-cours-vrai-faux-bissectrice', modele(
    'Cours : vrai ou faux sur la bissectrice d\'un angle', N_BISSECTRICE, '6-171',
    [vrai_faux('La bissectrice d\'un angle de ${{eval:2*h}}^\\circ$ fait un angle de ${{h}}^\\circ$'
               ' avec chacun des côtés.', True,
               [r'La bissectrice partage l\'angle en deux angles de même mesure, la moitié de'
                r' l\'angle : ${{eval:2*h}}\div2=' + P('{{h}}') + r'$.'],
               'La bissectrice partage l\'angle en deux angles de même mesure.',
               [('h', '20..80')]),
     vrai_faux('Une demi-droite qui part du sommet d\'un angle, à l\'intérieur de l\'angle, est sa'
               ' bissectrice.', False,
               [r'Il faut en plus qu\'elle partage l\'angle en deux angles **de même mesure**.',
                r'Une demi-droite qui part du sommet peut couper l\'angle en deux parts inégales.'],
               'La définition de la bissectrice a deux conditions.'),
     vrai_faux('La bissectrice d\'un angle le partage en deux angles de même mesure.', True,
               [r'C\'est la définition : la bissectrice part du sommet et partage l\'angle en deux'
                r' angles **de même mesure**.'],
               'Relis la définition de la bissectrice.')],
    specs_vf(0, True, {'h': 35}) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : la bissectrice fait la moitié de l\'angle avec chaque côté (mesure tirée), partir'
    ' du sommet ne suffit pas, la définition', cours=True))


# =============================================================================================
# G. Bissectrice d'un angle · Méthodes
# =============================================================================================

# M6 — ranger, 6-172
ajouter('M6-methode-etapes-bissectrice-compas', modele(
    'Méthode : les étapes pour construire la bissectrice au compas', N_BISSECTRICE, '6-172',
    [ranger('On veut construire au compas la bissectrice de l\'angle $\\widehat{xOy}$. Range les'
            ' étapes dans l\'ordre.',
            ['Tracer un arc de centre $O$ qui coupe $[Ox)$ en $M$ et $[Oy)$ en $N$',
             'Tracer deux arcs de même rayon, de centres $M$ et $N$, qui se coupent en $P$',
             'Tracer la demi-droite $[OP)$'],
            [r'Le premier arc donne deux points $M$ et $N$ à la même distance de $O$, un sur chaque'
             r' côté.',
             r'Deux arcs de même rayon centrés en $M$ et $N$ se coupent en un point $P$ ; la'
             r' demi-droite $' + P('[OP)') + r'$ est la bissectrice.'],
            'Il faut d\'abord des points sur les côtés pour y piquer le compas.')],
    specs_ranger(0, ORDRE_M6),
    'Étapes à ranger : arc de centre O, deux arcs de même rayon depuis M et N, tracer [OP)',
    delay=45))

# M7 — choix, 6-172 ; a = 2h, de 40 à 160.
ajouter('M7-methode-bissectrice-rapporteur', modele(
    'Méthode : construire la bissectrice d\'un angle au rapporteur', N_BISSECTRICE, '6-172',
    [choix('L\'angle $\\widehat{xOy}$ mesure ${{eval:2*h}}^\\circ$. Pour construire sa bissectrice'
           ' au rapporteur, que faut-il faire ?',
           'À partir de $[Ox)$, construire un angle de ${{h}}^\\circ$ du côté de $[Oy)$',
           ['À partir de $[Ox)$, construire un angle de ${{eval:2*h}}^\\circ$',
            'À partir de $[Ox)$, construire un angle de ${{eval:4*h}}^\\circ$',
            'Joindre $O$ au milieu d\'un segment qui relie un point de $[Ox)$ à un point de $[Oy)$,'
            ' pris au hasard'],
           [r'La bissectrice fait avec chaque côté un angle égal à la moitié de l\'angle :'
            r' ${{eval:2*h}}\div2=' + P(r'{{h}}^\circ') + '$.',
            r'Un angle de ${{eval:2*h}}^\circ$ redonnerait $[Oy)$. Le milieu d\'un segment pris au'
            r' hasard ne marche que si les deux points sont à la même distance de $O$.'],
           'Quel angle la bissectrice fait-elle avec le côté $[Ox)$ ?',
           [('h', '20..80')])],
    specs_choix(0, 'la moitié de l\'angle', ['l\'angle entier', 'le double', 'milieu au hasard'],
                {'h': 32}),
    'Choix de la démarche : la bissectrice au rapporteur, construire la moitié de l\'angle (mesure'
    ' tirée ; pièges : l\'angle entier, le double, le milieu d\'un segment au hasard)', delay=45))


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


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
