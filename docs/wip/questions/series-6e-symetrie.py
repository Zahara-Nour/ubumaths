"""Écrit les 20 modèles neufs du chantier series-6e-symetrie (6e, « Construire en miroir : médiatrice et
symétrie axiale ») dans scripts/questions/6e-series-symetrie/.

Phase 0 validée par David le 2026-12-14 : docs/wip/series-6e-symetrie-progress.md, section
« Lot des modèles : phase 0 », groupes A à J.

Formes (comme le lot series-6e-angles) :
- Cours : cartes à retourner (C1, C3, C5, C7 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4, C6, C8 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite
  en premier, index 0), ou étapes à ranger (M2, M3, M7 : `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts). Problème P1 : choix simple sur une figure.
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune case à saisie : pas d'erreur
prévue à écrire (cases choix et ranger), le piège de chaque proposition fausse est dit dans la correction.

Rangement : partie 1 sous « médiatrice et bissectrice », partie 2 sous « Symétrie axiale ».

Usage : python3 docs/wip/questions/series-6e-symetrie.py scripts/questions/6e-series-symetrie
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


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


def PM(x):
    """Mise en valeur hors formule : entre $ (sinon l'élève lit le LaTeX brut)."""
    return '$' + P(x) + '$'

N_MED = 'Géométrie > Figures planes > médiatrice et bissectrice'
N_SYM = 'Géométrie > Symétrie axiale'

ORDRE_M2 = ['2', '0', '1']
ORDRE_M3 = ['2', '0', '1']
ORDRE_M7 = ['2', '0', '1']

FIG_C1 = '''

```figure
fenetre: -1 ; 7 ; -2.8 ; 2.8
grille: non
description: Un segment [AB], son milieu I et sa médiatrice d, perpendiculaire à [AB] en I ; AI et IB sont codés égaux, l'angle droit est codé.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(6, 0, etiquette="bas-droite")
I = point(3, 0, etiquette="bas-droite")
K = point(3, 2.5, visible=faux)
segment(A, B)
d = mediatrice(A, B, couleur="bleu")
texte(3.3, 2.3, "d")
marque_segment(A, I)
marque_segment(I, B)
angle(B, I, K, marque="carre")
```'''

FIG_C3 = '''

```figure
fenetre: -1 ; 7 ; -1.2 ; 4.6
grille: non
description: Un segment [AB], sa médiatrice d et un point M de d ; les segments [MA] et [MB] sont codés de même longueur.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(6, 0, etiquette="bas-droite")
I = point(3, 0, visible=faux)
M = point(3, 3.5, etiquette="droite")
segment(A, B)
d = mediatrice(A, B, couleur="bleu")
texte(3.3, 4.2, "d")
marque_segment(A, I)
marque_segment(I, B)
segment(M, A, trait="tirets")
segment(M, B, trait="tirets")
marque_segment(M, A, traits=2)
marque_segment(M, B, traits=2)
```'''

FIG_C5 = '''

```figure
fenetre: -0.5 ; 10.5 ; -0.5 ; 7.5
grille: non
description: Une droite d oblique, un point A d'un côté et son symétrique A' de l'autre côté ; le segment [AA'] est perpendiculaire à d et d le coupe en son milieu H (codages).
---
D1 = point(0.5, 1, visible=faux)
D2 = point(9.5, 6, visible=faux)
d = droite(D1, D2, couleur="bleu", epaisseur=2)
texte(9.3, 5.2, "d")
A = point(2.5, 6, etiquette="haut")
Ap = point(5.802, 0.057, etiquette="aucune")
texte(Ap, "A'", dx=0.25, dy=-0.25)
H = point(4.151, 3.028, visible=faux)
segment(A, Ap, trait="tirets")
marque_segment(A, H)
marque_segment(H, Ap)
angle(D2, H, A, marque="carre")
```'''

FIG_C7 = '''

```figure
fenetre: 0 ; 12 ; 0 ; 7
grille: non
description: Un triangle ABC à gauche d'une droite verticale d et son symétrique A'B'C' à droite : même forme, mêmes longueurs, mêmes angles, la figure est retournée.
---
D1 = point(6, 0, visible=faux)
D2 = point(6, 7, visible=faux)
d = droite(D1, D2, couleur="bleu", epaisseur=2)
texte(6.3, 6.6, "d")
A = point(1, 1, etiquette="bas-gauche")
B = point(4.5, 2, etiquette="bas")
C = point(2, 5.5, etiquette="haut")
Ap = point(11, 1, etiquette="aucune")
Bp = point(7.5, 2, etiquette="aucune")
Cp = point(10, 5.5, etiquette="aucune")
polygone(A, B, C)
polygone(Ap, Bp, Cp, couleur="rouge")
texte(Ap, "A'", dx=0.3, dy=-0.3)
texte(Bp, "B'", dx=0, dy=-0.4)
texte(Cp, "C'", dx=0, dy=0.4)
```'''

# P1 : A, B, puits P ; la médiatrice de [AB] est x = 3, P à 2 de cette droite, r de 3 à 5.
FIG_P1 = '''

```figure
fenetre: -1 ; 7 ; -1.5 ; 6.5
grille: non
description: Deux arbres A et B et un puits P, placés sur un plan ; rien d'autre n'est tracé.
---
A = point(0, 0, etiquette="bas")
B = point(6, 0, etiquette="bas")
P = point(1, 3, etiquette="haut")
texte(0, -0.9, "arbre")
texte(6, -0.9, "arbre")
texte(1, 3.9, "puits")
```'''

# M8 v0 : axe vertical x = 6, A = (6 − n, 4).
FIG_M8_V = '''

```figure
fenetre: 0 ; 12 ; 0 ; 8
grille: 1
description: Un quadrillage, une droite d verticale et un point A à gauche de d, à {{n}} carreaux de d.
---
D1 = point(6, 0, visible=faux)
D2 = point(6, 8, visible=faux)
d = droite(D1, D2, couleur="bleu", epaisseur=2)
texte(6.3, 7.6, "d")
A = point({{eval:6-n}}, 4, etiquette="haut")
```'''

# M8 v1 : axe y = x, A = (4 − n, 4 + n).
FIG_M8_D = '''

```figure
fenetre: 0 ; 9 ; 0 ; 9
grille: 1
description: Un quadrillage, une droite d qui suit les diagonales des carreaux et un point A au-dessus de d, à {{n}} diagonales de carreau de d.
---
D1 = point(0, 0, visible=faux)
D2 = point(9, 9, visible=faux)
d = droite(D1, D2, couleur="bleu", epaisseur=2)
texte(8.2, 8.7, "d")
A = point({{eval:4-n}}, {{eval:4+n}}, etiquette="haut")
```'''


# =============================================================================================
# A. Définition et construction de la médiatrice · Cours
# =============================================================================================

ajouter('C1-cours-carte-mediatrice', modele(
    'Cours : la médiatrice d\'un segment', N_MED, '6-165',
    [carte_v('Qu\'est-ce que la médiatrice d\'un segment ? Comment la code-t-on sur une figure ?'
             + FIG_C1,
             [r'La **médiatrice** d\'un segment est la **droite** qui est **perpendiculaire** au segment'
              r' et qui passe par son **milieu**.',
              r'On la code avec un **angle droit** et **deux longueurs égales** : ici $AI=IB$ et $d'
              r'\perp(AB)$.',
              r'La médiatrice est un **axe de symétrie** du segment : en pliant le long de $d$, $A$'
              r' vient sur $B$.'],
             'Deux mots à retenir : perpendiculaire, milieu.')],
    [], 'Carte de cours : la médiatrice, droite perpendiculaire au segment en son milieu ; codage ;'
    ' axe de symétrie du segment', cours=True, carte=True))

ajouter('C2-cours-vrai-faux-mediatrice', modele(
    'Cours : vrai ou faux sur la médiatrice d\'un segment', N_MED, '6-165',
    [vrai_faux('La médiatrice du segment $[{{if:k==0|AB|EF}}]$ passe par le milieu de'
               ' $[{{if:k==0|AB|EF}}]$.', True,
               [r'La médiatrice est perpendiculaire au segment **et passe par son milieu** : c\'est'
                r' sa définition.'],
               'Relis la définition : quels sont les deux mots-clés ?', [('k', '0..1')]),
     vrai_faux('Toute droite perpendiculaire au segment $[AB]$ est la médiatrice de $[AB]$.', False,
               [r'Il y a beaucoup de droites perpendiculaires à $[AB]$, mais **une seule** passe par'
                r' son milieu : c\'est la médiatrice.'],
               'La définition de la médiatrice a deux conditions.'),
     vrai_faux('La médiatrice d\'un segment est un segment.', False,
               [r'La médiatrice est une **droite** : elle n\'a pas d\'extrémités, on la prolonge des'
                r' deux côtés.'],
               'La médiatrice s\'arrête-t-elle quelque part ?')],
    specs_vf(0, True, {'k': 0}) + specs_vf(1, False) + specs_vf(2, False),
    'Vrai ou faux : la médiatrice passe par le milieu, perpendiculaire ne suffit pas, c\'est une droite',
    cours=True))


# =============================================================================================
# B. Définition et construction de la médiatrice · Méthodes
# =============================================================================================

ajouter('M1-methode-reconnaitre-mediatrice', modele(
    'Méthode : ce qu\'il faut vérifier pour reconnaître la médiatrice', N_MED, '6-165',
    [choix('Pour savoir si une droite $d$ est la médiatrice du segment $[AB]$, que faut-il vérifier ?',
           'Que $d$ est perpendiculaire à $[AB]$ et qu\'elle passe par le milieu de $[AB]$',
           ['Seulement que $d$ est perpendiculaire à $[AB]$',
            'Seulement que $d$ passe par le milieu de $[AB]$',
            'Que $d$ coupe le segment $[AB]$'],
           [r'La médiatrice est **à la fois** perpendiculaire au segment **et** passe par son milieu :'
            r' il faut vérifier ' + PM(r'\text{les deux}') + '.',
            r'Une perpendiculaire qui ne passe pas par le milieu, ou une droite qui passe par le'
            r' milieu sans être perpendiculaire, n\'est pas la médiatrice.'],
           'La définition de la médiatrice a deux conditions.')],
    specs_choix(0, 'les deux conditions', ['perpendiculaire seule', 'milieu seul', 'coupe']),
    'Choix de la démarche : vérifier perpendiculaire ET milieu (pièges : une seule des deux, couper'
    ' le segment)', delay=45))

ajouter('M2-methode-etapes-mediatrice-compas', modele(
    'Méthode : les étapes pour construire la médiatrice au compas', N_MED, '6-166',
    [ranger('On veut construire au compas la médiatrice du segment $[AB]$. Range les étapes dans'
            ' l\'ordre.',
            ['Tracer un arc de centre $A$, avec un écartement plus grand que la moitié de $AB$',
             'Avec le même écartement, tracer un arc de centre $B$ qui coupe le premier en deux points',
             'Tracer la droite qui passe par ces deux points'],
            [r'Les deux arcs ont le même rayon : chaque point où ils se coupent est à la même distance'
             r' de $A$ et de $B$.',
             r'Deux points suffisent pour tracer une droite : c\'est la ' + PM(r'\text{médiatrice}')
             + r' de $[AB]$.'],
            'Il faut d\'abord deux points pour pouvoir tracer une droite.')],
    specs_ranger(0, ORDRE_M2),
    'Étapes à ranger : arc de centre A, arc de centre B de même écartement, tracer la droite par les'
    ' deux points', delay=45))

ajouter('M3-methode-etapes-mediatrice-regle-equerre', modele(
    'Méthode : les étapes pour construire la médiatrice à la règle et à l\'équerre', N_MED, '6-165',
    [ranger('On veut construire la médiatrice du segment $[AB]$ avec la règle graduée et l\'équerre.'
            ' Range les étapes dans l\'ordre.',
            ['Mesurer la longueur $AB$',
             'Placer le milieu $I$ du segment $[AB]$',
             'Tracer avec l\'équerre la perpendiculaire à $[AB]$ qui passe par $I$'],
            [r'On mesure $AB$ pour placer le milieu $I$, à la moitié de cette longueur.',
             r'La perpendiculaire à $[AB]$ en $I$ est la ' + PM(r'\text{médiatrice}') + r' : elle est'
             r' perpendiculaire et passe par le milieu.'],
            'Pour tracer la perpendiculaire au bon endroit, il faut d\'abord le milieu.')],
    specs_ranger(0, ORDRE_M3),
    'Étapes à ranger : mesurer AB, placer le milieu, tracer la perpendiculaire en ce milieu',
    delay=45))

ajouter('M4-methode-pourquoi-compas-mediatrice', modele(
    'Méthode : pourquoi le compas donne la médiatrice', N_MED, '6-166',
    [choix('Pour construire la médiatrice de $[AB]$ au compas, on trace deux arcs de même rayon, de'
           ' centres $A$ et $B$. Ils se coupent en deux points. Pourquoi ces deux points sont-ils sur la'
           ' médiatrice de $[AB]$ ?',
           'Chacun est à la même distance de $A$ et de $B$',
           ['Ils sont sur le segment $[AB]$', 'Ils sont au milieu de $[AB]$',
            'Les arcs sont perpendiculaires à $[AB]$'],
           [r'Chaque point est sur un arc de centre $A$ et sur un arc de centre $B$ de même rayon :'
            r' il est ' + PM(r'\text{à la même distance de } A \text{ et de } B') + '.',
            r'Un point à la même distance de $A$ et de $B$ est sur la médiatrice de $[AB]$. Les deux'
            r' points ne sont ni sur le segment, ni en son milieu.'],
           'Que mesure le rayon d\'un arc de centre $A$ ?')],
    specs_choix(0, 'même distance', ['sur le segment', 'au milieu', 'arcs perpendiculaires']),
    'Choix : les points construits au compas sont à égale distance de A et B, donc sur la médiatrice'
    ' (pièges : sur le segment, au milieu, arcs perpendiculaires)', delay=45))


# =============================================================================================
# C. Propriété de la médiatrice · Cours
# =============================================================================================

ajouter('C3-cours-carte-propriete-mediatrice', modele(
    'Cours : la propriété de la médiatrice', N_MED, '6-166',
    [carte_v('Que sait-on d\'un point de la médiatrice de $[AB]$ ? Et d\'un point à la même distance'
             ' de $A$ et de $B$ ?' + FIG_C3,
             [r'Si un point est **sur la médiatrice** de $[AB]$, alors il est **à la même distance** de'
              r' $A$ et de $B$ : ici $' + P('MA=MB') + '$.',
              r'Si un point est **à la même distance** de $A$ et de $B$, alors il est **sur la'
              r' médiatrice** de $[AB]$.',
              r'La médiatrice de $[AB]$ est formée de **tous** les points à la même distance de $A$ et'
              r' de $B$.'],
             'Pense au compas : il reporte une même distance.')],
    [], 'Carte de cours : sur la médiatrice de [AB] équivaut à la même distance de A et de B',
    cours=True, carte=True))

ajouter('C4-cours-vrai-faux-propriete-mediatrice', modele(
    'Cours : vrai ou faux sur la propriété de la médiatrice', N_MED, '6-166',
    [vrai_faux('Si $MA=MB$, alors $M$ est le milieu du segment $[AB]$.', False,
               [r'$MA=MB$ dit que $M$ est **sur la médiatrice** de $[AB]$, pas forcément sur le'
                r' segment.',
                r'Le milieu est un seul de ces points : celui qui est aussi sur $[AB]$.'],
               'Un point à la même distance de $A$ et de $B$ est-il forcément sur le segment ?'),
     vrai_faux('Tout point de la médiatrice de $[AB]$ est à la même distance de $A$ et de $B$.', True,
               [r'C\'est la propriété de la médiatrice : si $M$ est sur la médiatrice de $[AB]$, alors'
                r' $MA=MB$.'],
               'Relis la propriété de la médiatrice.'),
     vrai_faux('Un point plus près de $A$ que de $B$ peut être sur la médiatrice de $[AB]$.', False,
               [r'Un point de la médiatrice est **à la même distance** de $A$ et de $B$.',
                r'Un point plus près de $A$ est du côté de $A$, il n\'est pas sur la médiatrice.'],
               'Que vaut $MA$ comparé à $MB$ pour un point de la médiatrice ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : MA = MB ne donne pas le milieu, tout point de la médiatrice est équidistant, un'
    ' point plus près de A n\'y est pas', cours=True))


# =============================================================================================
# D. Propriété de la médiatrice · Méthodes
# =============================================================================================

ajouter('M5-methode-point-sur-mediatrice', modele(
    'Méthode : savoir si un point est sur la médiatrice', N_MED, '6-166',
    [choix('Sans tracer la médiatrice de $[AB]$, comment savoir si le point $M$ est dessus ?',
           'Mesurer $MA$ et $MB$, et les comparer',
           ['Vérifier que $(AM)$ est perpendiculaire à $(AB)$',
            'Regarder si $M$ est au-dessus du milieu de $[AB]$',
            'Mesurer la longueur $AB$'],
           [r'D\'après la propriété de la médiatrice, $M$ est sur la médiatrice de $[AB]$ si et'
            r' seulement si ' + PM('MA=MB') + '.',
            r'« Au-dessus du milieu » se juge à l\'œil, ce n\'est pas une preuve ; $(AM)$'
            r' perpendiculaire à $(AB)$ ou la longueur $AB$ ne disent rien de $MA$ et $MB$.'],
           'Que sait-on des distances d\'un point de la médiatrice à $A$ et à $B$ ?')],
    specs_choix(0, 'comparer MA et MB', ['(AM) perpendiculaire', 'à l\'œil', 'mesurer AB']),
    'Choix de la démarche : comparer MA et MB pour savoir si M est sur la médiatrice (pièges :'
    ' perpendiculaire, à l\'œil, AB)', delay=45))

ajouter('M6-methode-distance-par-mediatrice', modele(
    'Méthode : trouver une distance avec la médiatrice', N_MED, '6-166',
    [choix('Le point $M$ est sur la médiatrice du segment $[AB]$, et $MA={{eval:a/10;d}}~\\unit{cm}$.'
           ' Comment trouver $MB$ ?',
           '$MB=MA$, donc $MB={{eval:a/10;d}}~\\unit{cm}$',
           ['La mesurer sur la figure', 'Calculer $AB-MA$',
            'Calculer $MA\\div2$'],
           [r'$M$ est sur la médiatrice de $[AB]$ : il est à la même distance de $A$ et de $B$.',
            r'Donc $MB=MA=' + P(r'{{eval:a/10;d}}~\unit{cm}') + r'$, sans mesurer ni calculer.'],
           'Que dit la propriété de la médiatrice ?',
           [('a', '25..75')])],
    specs_choix(0, 'MB = MA', ['mesurer', 'AB − MA', 'MA ÷ 2'], {'a': 42}),
    'Choix de la démarche : M sur la médiatrice, donc MB = MA (longueur tirée ; pièges : mesurer,'
    ' AB − MA, MA ÷ 2)', delay=45))


# =============================================================================================
# E. Problèmes avec la médiatrice · Problèmes
# =============================================================================================

ajouter('P1-probleme-tresor-mediatrice-cercle', modele(
    'Problème : le trésor, la médiatrice et le cercle', N_MED, '6-167',
    [choix('Sur ce plan, le trésor est **à la même distance des deux arbres** $A$ et $B$, et à'
           ' ${{r}}~\\unit{cm}$ **du puits** $P$.' + FIG_P1 + '\n\nOù faut-il le chercher ?',
           'Aux points communs à la médiatrice de $[AB]$ et au cercle de centre $P$ de rayon'
           ' ${{r}}~\\unit{cm}$',
           ['Au milieu du segment $[AB]$',
            'Sur le cercle de centre $A$ de rayon ${{r}}~\\unit{cm}$',
            'En un seul point de la droite $(AB)$'],
           [r'« À la même distance de $A$ et de $B$ » : le trésor est sur la **médiatrice** de $[AB]$.',
            r'« À ${{r}}~\unit{cm}$ du puits » : il est sur le **cercle** de centre $P$ de rayon'
            r' ${{r}}~\unit{cm}$.',
            r'Il est donc ' + PM(r'\text{là où la médiatrice coupe le cercle}') + r' : ici en deux'
            r' points. Le milieu de $[AB]$ n\'est pas à ${{r}}~\unit{cm}$ du puits.'],
           'Traduis chaque condition par une ligne : laquelle pour « même distance de $A$ et de $B$ » ?'
           ' Laquelle pour « à ${{r}}~\\unit{cm}$ de $P$ » ?',
           [('r', '3..5')])],
    specs_choix(0, 'médiatrice et cercle', ['milieu', 'cercle de centre A', 'un point de (AB)'],
                {'r': 4}),
    'Problème : un point équidistant de A et B et à r cm de P, intersection de la médiatrice et d\'un'
    ' cercle (rayon tiré)', delay=60))


# =============================================================================================
# F. Symétrique d'un point · Cours
# =============================================================================================

ajouter('C5-cours-carte-symetrique-point', modele(
    'Cours : le symétrique d\'un point par rapport à une droite', N_SYM, '6-179',
    [carte_v('Que veut dire « $A\'$ est le symétrique de $A$ par rapport à la droite $d$ » ?' + FIG_C5,
             [r'$A\'$ est le **symétrique** de $A$ par rapport à $d$ quand $d$ est la **médiatrice** du'
              r' segment $[AA\']$.',
              r'Autrement dit : $(AA\')$ est **perpendiculaire** à $d$, et $d$ coupe $[AA\']$ en son'
              r' **milieu** $H$.',
              r'Si $A$ est **sur** $d$, son symétrique est $A$ lui-même.'],
             'Pense à la médiatrice : perpendiculaire et milieu.')],
    [], 'Carte de cours : A\' symétrique de A par rapport à d quand d est la médiatrice de [AA\'] ; un'
    ' point de d est son propre symétrique', cours=True, carte=True))

ajouter('C6-cours-vrai-faux-symetrique-point', modele(
    'Cours : vrai ou faux sur le symétrique d\'un point', N_SYM, '6-179',
    [vrai_faux('Si le point $A$ est sur la droite $d$, son symétrique par rapport à $d$ est $A$.', True,
               [r'Un point de l\'axe ne bouge pas : en pliant le long de $d$, il reste à sa place.'],
               'Que devient un point de la pliure quand on plie ?'),
     vrai_faux('Un point et son symétrique par rapport à $d$ sont à la même distance de $d$.', True,
               [r'$d$ coupe $[AA\']$ en son **milieu** : $A$ et $A\'$ sont à la même distance de $d$, de'
                r' part et d\'autre.'],
               'La droite $d$ est la médiatrice de $[AA\']$ : où coupe-t-elle ce segment ?'),
     vrai_faux('Si $A\'$ est le symétrique de $A$ par rapport à $d$, la droite $(AA\')$ est parallèle'
               ' à $d$.', False,
               [r'$d$ est la médiatrice de $[AA\']$ : la droite $(AA\')$ est **perpendiculaire** à $d$,'
                r' pas parallèle.'],
               'La médiatrice d\'un segment est-elle parallèle ou perpendiculaire à ce segment ?')],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : un point de l\'axe est son propre symétrique, même distance à l\'axe, (AA\')'
    ' perpendiculaire à l\'axe', cours=True))


# =============================================================================================
# G. Symétrique d'un point · Méthodes
# =============================================================================================

ajouter('M7-methode-etapes-symetrique-point', modele(
    'Méthode : les étapes pour construire le symétrique d\'un point', N_SYM, '6-179',
    [ranger('On veut construire le symétrique $A\'$ du point $A$ par rapport à la droite $d$, avec'
            ' l\'équerre et la règle graduée. Range les étapes dans l\'ordre.',
            ['Tracer la perpendiculaire à $d$ qui passe par $A$ ; elle coupe $d$ en $H$',
             'Mesurer la longueur $AH$',
             'Placer $A\'$ sur cette perpendiculaire, de l\'autre côté de $d$, avec $HA\'=AH$'],
            [r'$(AA\')$ doit être perpendiculaire à $d$ : on trace d\'abord la perpendiculaire.',
             r'$H$ doit être le milieu de $[AA\']$ : on reporte $' + P(r"HA'=AH") + r'$ de l\'autre'
             r' côté.'],
            'Sur quelle ligne se trouve forcément $A\'$ ?')],
    specs_ranger(0, ORDRE_M7),
    'Étapes à ranger : perpendiculaire à d par A, mesurer AH, reporter de l\'autre côté',
    delay=45))

ajouter('M8-methode-symetrique-quadrillage', modele(
    'Méthode : placer un symétrique sur quadrillage', N_SYM, '6-179',
    [choix('Sur ce quadrillage, où faut-il placer le symétrique $A\'$ du point $A$ par rapport à la'
           ' droite $d$ ?' + FIG_M8_V,
           'Sur la même ligne que $A$, à ${{n}}$ carreaux à droite de $d$',
           ['À ${{eval:2*n}}$ carreaux à droite de $d$, sur la même ligne que $A$',
            'À ${{n}}$ carreaux à droite de $d$, une ligne plus haut que $A$',
            'À ${{n}}$ carreaux au-dessus de $A$'],
           [r'$(AA\')$ est perpendiculaire à $d$ : comme $d$ est verticale, $A\'$ est sur la même'
            r' **ligne horizontale** que $A$.',
            r'$d$ est au milieu de $[AA\']$ : $A$ est à ${{n}}$ carreaux de $d$, donc $A\'$ est'
            r' ' + PM(r'\text{à } {{n}} \text{ carreaux de l\'autre côté}') + '.'],
           'On compte les carreaux entre $A$ et $d$, pas entre $A$ et le bord.',
           [('n', '2..5')]),
     choix('Sur ce quadrillage, la droite $d$ suit les diagonales des carreaux. Où faut-il placer le'
           ' symétrique $A\'$ du point $A$ par rapport à $d$ ?' + FIG_M8_D,
           'À ${{n}}$ diagonales de carreau de l\'autre côté de $d$, en partant de $A$ vers $d$'
           ' en diagonale',
           ['Sur la même ligne horizontale que $A$, de l\'autre côté de $d$',
            'À ${{eval:2*n}}$ diagonales de carreau de l\'autre côté de $d$',
            'Sur la même colonne que $A$, de l\'autre côté de $d$'],
           [r'$(AA\')$ est perpendiculaire à $d$ : comme $d$ suit les diagonales des carreaux, on va'
            r' de $A$ vers $d$ **en diagonale**, dans l\'autre sens des diagonales.',
            r'$A$ est à ${{n}}$ diagonales de carreau de $d$ : on en compte '
            + PM(r'{{n}}') + r' de plus de l\'autre côté. Une ligne ou une colonne ne serait pas'
            r' perpendiculaire à $d$.'],
           'Quelle ligne du quadrillage est perpendiculaire à $d$ ?',
           [('n', '2..3')])],
    specs_choix(0, 'même ligne, n carreaux', ['2n', 'une ligne plus haut', 'au-dessus'], {'n': 3})
    + specs_choix(1, 'en diagonale, n', ['même ligne', '2n', 'même colonne'], {'n': 2}),
    'Choix : placer un symétrique sur quadrillage en suivant la perpendiculaire à l\'axe, axe'
    ' vertical ou diagonal (nombre tiré ; pièges : 2n, autre ligne, autre direction)', delay=45))


# =============================================================================================
# H. Construire le symétrique d'une figure · Méthodes
# =============================================================================================

ajouter('M9-methode-symetrique-triangle', modele(
    'Méthode : construire le symétrique d\'un triangle', N_SYM, '6-180',
    [choix('Pour construire le symétrique du triangle $ABC$ par rapport à la droite $d$, que faire ?',
           'Construire les symétriques $A\'$, $B\'$ et $C\'$ des trois sommets, puis tracer le triangle'
           ' $A\'B\'C\'$',
           ['Recopier le triangle de l\'autre côté de $d$, dans le même sens',
            'Construire le symétrique d\'un seul sommet, puis reporter les longueurs des côtés',
            'Retourner le triangle à l\'œil de l\'autre côté de $d$'],
           [r'Le symétrique d\'un triangle est le triangle formé par les **symétriques de ses'
            r' sommets** : on construit ' + PM(r"A', B', C'") + r' puis on les relie.',
            r'Recopié dans le même sens, le triangle n\'est pas retourné ; avec un seul sommet, on ne'
            r' sait pas dans quelle direction reporter les côtés ; à l\'œil, ce n\'est pas précis.'],
           'Un triangle est fixé par ses trois sommets.')],
    specs_choix(0, 'symétriques des sommets', ['recopier', 'un seul sommet', 'à l\'œil']),
    'Choix de la démarche : symétrique d\'un triangle par les symétriques des sommets (pièges :'
    ' recopier, un sommet, à l\'œil)', delay=45))

ajouter('M10-methode-symetrique-cercle', modele(
    'Méthode : construire le symétrique d\'un cercle', N_SYM, '6-180',
    [choix('Pour construire le symétrique d\'un cercle de centre $O$ et de rayon ${{r}}~\\unit{cm}$'
           ' par rapport à la droite $d$, que faire ?',
           'Construire le symétrique $O\'$ de $O$, puis le cercle de centre $O\'$ de rayon'
           ' ${{r}}~\\unit{cm}$',
           ['Construire les symétriques de trois points du cercle pris au hasard, et les relier',
            'Construire le symétrique $O\'$ de $O$, puis le cercle de centre $O\'$ de rayon'
            ' ${{eval:2*r}}~\\unit{cm}$',
            'Retracer le même cercle de centre $O$'],
           [r'La symétrie conserve les longueurs : le symétrique d\'un cercle est un **cercle de même'
            r' rayon**, centré au **symétrique du centre**.',
            r'On construit $O\'$, puis le cercle de centre $O\'$ de rayon ' + PM(r'{{r}}~\unit{cm}')
            + r'. Relier trois points donnerait un triangle, pas un cercle.'],
           'Un cercle est fixé par son centre et son rayon.',
           [('r', '2..5')])],
    specs_choix(0, 'centre symétrique, même rayon', ['trois points', 'rayon double', 'même cercle'],
                {'r': 3}),
    'Choix de la démarche : symétrique d\'un cercle, symétrique du centre et même rayon (rayon tiré ;'
    ' pièges : trois points, rayon double, même cercle)', delay=45))


# =============================================================================================
# I. Propriétés de la symétrie axiale · Cours
# =============================================================================================

ajouter('C7-cours-carte-symetrie-conserve', modele(
    'Cours : ce que conserve la symétrie axiale', N_SYM, '6-180',
    [carte_v('Le triangle $A\'B\'C\'$ est le symétrique du triangle $ABC$ par rapport à $d$. Qu\'est-ce'
             ' qui ne change pas ?' + FIG_C7,
             [r'La symétrie axiale **conserve** les **longueurs**, les **angles**, l\'**alignement**, les'
              r' **périmètres** et les **aires** : ici $A\'B\'=AB$ et $\widehat{A\'B\'C\'}='
              r'\widehat{ABC}$.',
              r'Le symétrique d\'une droite est une droite, d\'un segment un segment de **même'
              r' longueur**, d\'un cercle un cercle de **même rayon**.',
              r'Seul le **sens** change : la figure est **retournée**, comme dans un miroir.'],
             'Plie la feuille le long de $d$ : les deux triangles se superposent-ils ?')],
    [], 'Carte de cours : la symétrie conserve longueurs, angles, alignement, périmètres, aires ;'
    ' images d\'une droite, d\'un segment, d\'un cercle ; la figure est retournée', cours=True,
    carte=True))

ajouter('C8-cours-vrai-faux-symetrie', modele(
    'Cours : vrai ou faux sur la symétrie axiale', N_SYM, '6-180',
    [vrai_faux('Le symétrique d\'un segment de ${{l}}~\\unit{cm}$ par rapport à une droite mesure'
               ' ${{l}}~\\unit{cm}$.', True,
               [r'La symétrie axiale **conserve les longueurs** : le symétrique mesure aussi $'
                + P(r'{{l}}~\unit{cm}') + '$.'],
               'En pliant, les deux segments se superposent-ils ?', [('l', '3..9')]),
     vrai_faux('La symétrie axiale change la mesure des angles.', False,
               [r'La symétrie axiale **conserve les angles** : un angle et son symétrique ont la même'
                r' mesure. Seul le sens de la figure change.'],
               'En pliant, l\'angle et son symétrique se superposent-ils ?'),
     vrai_faux('Le symétrique d\'un cercle de rayon ${{r}}~\\unit{cm}$ par rapport à une droite est un'
               ' cercle de rayon ${{r}}~\\unit{cm}$.', True,
               [r'Le symétrique d\'un cercle est un cercle de **même rayon** $' + P(r'{{r}}~\unit{cm}')
                + r'$, centré au symétrique du centre.'],
               'La symétrie conserve-t-elle les longueurs ?', [('r', '2..6')])],
    specs_vf(0, True, {'l': 5}) + specs_vf(1, False) + specs_vf(2, True, {'r': 3}),
    'Vrai ou faux : longueurs conservées (tirée), angles conservés, cercle de même rayon (tiré)',
    cours=True))


# =============================================================================================
# J. Propriétés de la symétrie axiale · Méthodes
# =============================================================================================

ajouter('M11-methode-mesure-par-symetrie', modele(
    'Méthode : une longueur ou un angle par symétrie', N_SYM, '6-180',
    [choix('Le segment $[A\'B\']$ est le symétrique du segment $[AB]$ par rapport à la droite $d$, et'
           ' $AB={{eval:x/10;d}}~\\unit{cm}$. Comment trouver $A\'B\'$ ?',
           '$A\'B\'=AB$, la symétrie conserve les longueurs',
           ['La mesurer sur la figure', 'Calculer $2\\times AB$',
            'On ne peut pas, sans connaître la position de $d$'],
           [r'La symétrie axiale conserve les longueurs : $A\'B\'=AB='
            + P(r'{{eval:x/10;d}}~\unit{cm}') + '$.',
            r'La position de $d$ change l\'endroit du segment, pas sa longueur.'],
           'Qu\'est-ce qui ne change pas quand on prend le symétrique d\'une figure ?',
           [('x', '25..95')]),
     choix('Le triangle $A\'B\'C\'$ est le symétrique du triangle $ABC$ par rapport à la droite $d$, et'
           ' $\\widehat{ABC}={{g}}^\\circ$. Comment trouver $\\widehat{A\'B\'C\'}$ ?',
           '$\\widehat{A\'B\'C\'}=\\widehat{ABC}$, la symétrie conserve les angles',
           ['Le mesurer au rapporteur sur la figure',
            'Calculer $2\\times\\widehat{ABC}$',
            'On ne peut pas, sans connaître la position de $d$'],
           [r'La symétrie axiale conserve les angles : $\widehat{A\'B\'C\'}=\widehat{ABC}='
            + P(r'{{g}}^\circ') + '$.',
            r'La position de $d$ change l\'endroit de l\'angle, pas sa mesure.'],
           'Qu\'est-ce qui ne change pas quand on prend le symétrique d\'une figure ?',
           [('g', '25..85')])],
    specs_choix(0, 'même longueur', ['mesurer', 'double', 'impossible'], {'x': 42})
    + specs_choix(1, 'même angle', ['rapporteur', 'double', 'impossible'], {'g': 40}),
    'Choix de la démarche : une longueur ou un angle symétrique a la même mesure (mesure tirée ;'
    ' pièges : mesurer, le double, impossible)', delay=45))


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
