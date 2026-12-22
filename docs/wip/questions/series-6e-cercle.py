"""Écrit les 13 modèles neufs du chantier series-6e-cercle (6e, « Tracer à distance égale : le cercle »)
dans scripts/questions/6e-series-cercle/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-6e-cercle-progress.md, section
« Lot des modèles : phase 0 », groupes A à H.

Formes (comme les lots series-6e-decimaux et series-6e-operations) :
- Cours : cartes à retourner (C1, C3, C5, C7 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4, C6 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite
  en premier, index 0), ou étapes à ranger (M3, M4 : `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune case à saisie : pas d'erreur
prévue à écrire (cases choix et ranger), les pièges sont les propositions fausses.

Rangement : les 5 points du chapitre sont sous le même nœud, Géométrie › Figures planes › cercle.
Décimaux écrits avec un point dans `$…$` (rendus avec la virgule).

Usage : python3 docs/wip/questions/series-6e-cercle.py scripts/questions/6e-series-cercle
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-operations)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, point, level, variations, specs, description, cours=False, carte=False,
           delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': N_CERCLE, 'point': point}, 'title': title,
         'description': description, 'grades': ['6'], 'level': level, 'delay': delay,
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


N_CERCLE = 'Géométrie > Figures planes > cercle'

PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('3.5') → \\textcolor{…}{3.5}."""
    return PRIM + '{' + x + '}'


# Ordre affiché des étapes à ranger (ranger-attendus.ts, specs à variables fixées).
ORDRE_M3 = ['2', '0', '1']
ORDRE_M4 = ['2', '0', '1']

# Figures
FIG_C1 = '''

```figure
fenetre: -0.8 ; 7.8 ; -1.2 ; 3.6
description: Deux points A et B reliés par le segment [AB], et un chemin de A à B qui passe par un point C hors du segment.
---
A = point(0, 0, etiquette="bas")
B = point(7, 0, etiquette="bas")
C = point(2.5, 2.8, etiquette="haut")
segment(A, B, couleur="bleu", epaisseur=2)
segment(A, C, trait="tirets")
segment(C, B, trait="tirets")
```'''

FIG_C3 = '''

```figure
fenetre: -0.8 ; 7.8 ; -1.4 ; 1.4
description: Un segment [AB] et son milieu I, codé par deux traits égaux.
---
A = point(0, 0, etiquette="haut")
I = point(3.5, 0, etiquette="haut")
B = point(7, 0, etiquette="haut")
segment(A, B)
marque_segment(A, I)
marque_segment(I, B)
```'''

FIG_C5 = '''

```figure
fenetre: -4 ; 4 ; -3.8 ; 3.8
description: Un cercle de centre O ; trois segments tracés : [OA], [BC] qui passe par O, et [DE] qui ne passe pas par O.
---
O = point(0, 0, etiquette="bas-droite")
cercle(O, rayon=3)
A = point(2.6, 1.5, etiquette="haut-droite")
B = point(-2.12, 2.12, etiquette="haut-gauche")
C = point(2.12, -2.12, etiquette="bas-droite")
D = point(-2.82, -1.03, etiquette="gauche")
E = point(0.52, -2.95, etiquette="bas")
segment(O, A, couleur="bleu")
segment(B, C, couleur="bleu")
segment(D, E, couleur="bleu")
```'''

FIG_C7 = '''

```figure
fenetre: -4.5 ; 4.5 ; -4.2 ; 4.2
description: Un disque grisé de centre O et de rayon 3 cm ; un point M sur le cercle, un point N à l'intérieur, un point P à l'extérieur.
---
O = point(0, 0, etiquette="bas")
cercle(O, rayon=3, couleur="bleu", epaisseur=2, remplissage="gris", opacite_fond=0.3)
M = point(O, longueur=3, angle=60, etiquette="haut-droite", couleur="rouge")
N = point(O, longueur=1.6, angle=200, etiquette="gauche", couleur="rouge")
P = point(O, longueur=3.9, angle=-35, etiquette="droite", couleur="rouge")
```'''


# =============================================================================================
# A. Distance entre deux points · Cours
# =============================================================================================

# C1 — carte, 6-160
VERSO_C1 = [
    r'La **distance** entre les points $A$ et $B$ est la **longueur du segment** $[AB]$. On la note'
    r' $AB$, sans crochets.',
    r'$AB$ est un **nombre** (une longueur, en cm par exemple) ; $[AB]$ est un **segment** (un objet'
    r' qu\'on trace).',
    r'Le segment $[AB]$ est le chemin le plus court de $A$ à $B$ : si $C$ est sur $[AB]$, alors'
    r' $AC+CB=AB$ ; sinon, $AC+CB$ est **plus grand** que $AB$.']
ajouter('C1-cours-carte-distance-deux-points', modele(
    'Cours : la distance entre deux points', '6-160', 1,
    [carte_v('Qu\'est-ce que la distance entre deux points $A$ et $B$ ? Quel chemin de $A$ à $B$ est'
             ' le plus court ?' + FIG_C1, VERSO_C1,
             'Compare le trajet direct et le trajet qui passe par $C$.')],
    [], 'Carte de cours : la distance AB est la longueur du segment [AB], AB est un nombre et [AB] un'
    ' segment, AC + CB = AB si C est sur [AB], plus grand sinon', cours=True, carte=True))

# C2 — vrai ou faux, 6-160
H_C2 = 'Le segment $[AB]$ est le plus court chemin de $A$ à $B$.'
ajouter('C2-cours-vrai-faux-distance', modele(
    'Cours : vrai ou faux sur la distance entre deux points', '6-160', 1,
    [vrai_faux('La notation $[AB]$ désigne la longueur du segment qui relie $A$ et $B$.', False,
               [r'$[AB]$ désigne le **segment** lui-même ; sa longueur, la distance entre $A$ et $B$,'
                r' se note $AB$, sans crochets.'],
               'Les crochets désignent un objet qu\'on trace, pas un nombre.'),
     vrai_faux('Si $AC+CB=AB$, alors le point $C$ est sur le segment $[AB]$.', True,
               [r'Si $C$ n\'était pas sur $[AB]$, le chemin de $A$ à $B$ qui passe par $C$ serait plus'
                r' long que le segment : $AC+CB$ serait plus grand que $AB$.',
                r'Comme $AC+CB=AB$, le point $C$ est sur le segment $[AB]$.'], H_C2),
     vrai_faux('Pour n\'importe quel point $C$, on a $AC+CB=AB$.', False,
               [r'C\'est vrai seulement quand $C$ est sur le segment $[AB]$.',
                r'Si $C$ n\'est pas sur $[AB]$, le chemin qui passe par $C$ est plus long : $AC+CB$ est'
                r' plus grand que $AB$.'], H_C2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : [AB] est un segment et AB une longueur, AC + CB = AB quand C est sur [AB], pas'
    ' pour tout point C', cours=True, delay=30))


# =============================================================================================
# B. Distance entre deux points · Méthodes
# =============================================================================================

# M1 — choix, 6-160 ; n = a + b − k : k = 0 → C est sur [AB], sinon non.
ajouter('M1-methode-point-sur-segment', modele(
    'Méthode : savoir si un point est sur un segment d\'après trois longueurs', '6-160', 1,
    [choix('On sait que $AB={{n}}~\\unit{cm}$, $AC={{a}}~\\unit{cm}$ et $CB={{b}}~\\unit{cm}$.'
           ' Comment savoir si le point $C$ est sur le segment $[AB]$ ?',
           'Comparer $AC+CB$ et $AB$',
           ['Regarder si $AC=CB$', 'Comparer $AC$ et $AB$',
            'On ne peut pas savoir sans figure'],
           [r'Si $C$ est sur $[AB]$, alors $AC+CB=AB$ ; sinon, $AC+CB$ est plus grand que $AB$.',
            r'Ici, $AC+CB={{a}}+{{b}}={{eval:a+b}}~\unit{cm}$ et $AB={{n}}~\unit{cm}$ : '
            r'{{if:k==0|les deux sont égales, $C$ est sur $[AB]$|$AC+CB$ est plus grand, $C$ n\'est'
            r' pas sur $[AB]$}}.'],
           'Pense au chemin de $A$ à $B$ qui passe par $C$.',
           [('a', '2..7'), ('b', '2..7'), ('k', '0..2'), ('n', 'eval:a+b-k')])],
    specs_choix(0, 'comparer AC + CB et AB', ['AC = CB', 'AC et AB', 'sans figure'],
                {'a': 4, 'b': 3, 'k': 0, 'n': 7}),
    'Choix de la démarche : comparer AC + CB et AB pour savoir si C est sur [AB] (longueurs tirées ;'
    ' pièges : AC = CB, comparer AC et AB, impossible sans figure)', delay=45))


# =============================================================================================
# C. Milieu d'un segment · Cours
# =============================================================================================

# C3 — carte, 6-161
VERSO_C3 = [
    r'Le **milieu** $I$ du segment $[AB]$ est le point **du segment** $[AB]$ qui est **à la même'
    r' distance** de $A$ et de $B$ : $I$ est sur $[AB]$ et $IA=IB$.',
    r'Alors $IA=IB=AB\div2$ : pour un segment de $7~\unit{cm}$, $IA=IB=' + P('3.5') + r'~\unit{cm}$.',
    r'Sur une figure, on **code** les deux longueurs égales par le même petit trait.']
ajouter('C3-cours-carte-milieu-segment', modele(
    'Cours : le milieu d\'un segment', '6-161', 1,
    [carte_v('Qu\'est-ce que le milieu $I$ d\'un segment $[AB]$ ? Que dit le codage de la figure ?'
             + FIG_C3, VERSO_C3, 'Il y a deux conditions à vérifier.')],
    [], 'Carte de cours : le milieu I de [AB] est sur [AB] et IA = IB = AB ÷ 2, codage des longueurs'
    ' égales', cours=True, carte=True))

# C4 — vrai ou faux, 6-161
H_C4 = 'Le milieu doit être sur le segment et à la même distance des deux extrémités.'
ajouter('C4-cours-vrai-faux-milieu', modele(
    'Cours : vrai ou faux sur le milieu d\'un segment', '6-161', 1,
    [vrai_faux('Si $IA=IB$, alors le point $I$ est le milieu du segment $[AB]$.', False,
               [r'Il manque une condition : $I$ doit aussi être **sur** le segment $[AB]$.',
                r'Un point peut être à la même distance de $A$ et de $B$ sans être sur $[AB]$, par'
                r' exemple au-dessus du milieu.'], H_C4),
     vrai_faux('Le milieu d\'un segment de ${{L}}~\\unit{cm}$ est à ${{eval:L/2;d}}~\\unit{cm}$ de'
               ' chacune de ses extrémités.', True,
               [r'Le milieu partage le segment en deux longueurs égales : ${{L}}\div2='
                + P('{{eval:L/2;d}}') + r'~\unit{cm}$.'], H_C4, [('L', '5..15')]),
     vrai_faux('Si le point $I$ est sur le segment $[AB]$, alors $I$ est le milieu de $[AB]$.',
               False,
               [r'Il manque une condition : $I$ doit aussi être **à la même distance** de $A$ et de'
                r' $B$, c\'est-à-dire $IA=IB$.'], H_C4)],
    specs_vf(0, False) + specs_vf(1, True, {'L': 7}) + specs_vf(2, False),
    'Vrai ou faux : IA = IB ne suffit pas, le milieu est à la moitié de la longueur (longueur tirée),'
    ' être sur [AB] ne suffit pas', cours=True, delay=30))


# =============================================================================================
# D. Milieu d'un segment · Méthodes
# =============================================================================================

# M2 — choix, 6-161
ajouter('M2-methode-prouver-milieu', modele(
    'Méthode : ce qu\'il faut vérifier pour prouver qu\'un point est un milieu', '6-161', 1,
    [choix('Pour prouver que le point $I$ est le milieu du segment $[AB]$, que faut-il vérifier ?',
           '$I$ est sur $[AB]$ et $IA=IB$',
           ['Seulement $IA=IB$', 'Seulement que $I$ est sur $[AB]$', '$IA=AB$'],
           [r'Le milieu de $[AB]$ est le point **du segment** $[AB]$ qui est **à la même distance** de'
            r' $A$ et de $B$.',
            r'Il faut donc vérifier les deux : $' + P(r'I\in[AB]') + '$ et $' + P('IA=IB') + '$.'],
           'Relis la définition du milieu : combien de conditions contient-elle ?')],
    specs_choix(0, 'les deux conditions', ['IA = IB seul', 'sur [AB] seul', 'IA = AB']),
    'Choix de la démarche : prouver un milieu, I sur [AB] et IA = IB (pièges : une seule des deux'
    ' conditions, IA = AB)', delay=45))

# M3 — ranger, 6-161 ; AB = h/5 cm (de 4 cm à 15 cm, un chiffre après la virgule), moitié h/10.
ajouter('M3-methode-placer-milieu', modele(
    'Méthode : placer le milieu d\'un segment à la règle graduée', '6-161', 1,
    [ranger('On veut placer le milieu $I$ d\'un segment $[AB]$ de ${{eval:h/5;d}}~\\unit{cm}$.'
            ' Range les étapes dans l\'ordre.',
            ['Mesurer $AB$ : ${{eval:h/5;d}}~\\unit{cm}$',
             'Calculer la moitié : ${{eval:h/5;d}}\\div2={{eval:h/10;d}}$',
             'Placer $I$ sur $[AB]$, à ${{eval:h/10;d}}~\\unit{cm}$ de $A$'],
            [r'On mesure d\'abord la longueur du segment, puis on en prend la moitié.',
             r'On place enfin $I$ **sur** le segment, à $' + P('{{eval:h/10;d}}') + r'~\unit{cm}$ de $A$'
             r' : il est alors aussi à ${{eval:h/10;d}}~\unit{cm}$ de $B$.'],
            'On ne peut pas placer le point avant de savoir à quelle distance de $A$ il se trouve.',
            [('h', '20..75')])],
    specs_ranger(0, ORDRE_M3, {'h': 37}),
    'Étapes à ranger : mesurer AB, calculer la moitié, placer I sur [AB] (longueur tirée)', delay=45))


# =============================================================================================
# E. Vocabulaire du cercle · Cours
# =============================================================================================

# C5 — carte, 6-162
VERSO_C5 = [
    r'$O$ est le **centre** du cercle. $[OA]$ est **un rayon** : un segment qui joint le centre à un'
    r' point du cercle. Sa longueur $OA$ est **le rayon** du cercle.',
    r'$[BC]$ est **un diamètre** : un segment qui joint deux points du cercle en passant par le centre.'
    r' Sa longueur est **le diamètre** : $\text{diamètre}=2\times\text{rayon}$.',
    r'$[DE]$ est **une corde** : un segment qui joint deux points du cercle. Un diamètre est une corde'
    r' qui passe par le centre.',
    r'Le **disque** est formé du cercle et de tout son intérieur.']
ajouter('C5-cours-carte-vocabulaire-cercle', modele(
    'Cours : centre, rayon, diamètre, corde, disque', '6-162', 1,
    [carte_v('Voici un cercle de centre $O$. Comment s\'appellent les segments $[OA]$, $[BC]$ et'
             ' $[DE]$ ? Qu\'est-ce que le disque ?' + FIG_C5, VERSO_C5,
             'Regarde si le segment passe par le centre, et où sont ses extrémités.')],
    [], 'Carte de cours : centre, un rayon et le rayon, un diamètre et le diamètre (2 × rayon), une'
    ' corde, le disque', cours=True, carte=True))

# C6 — vrai ou faux, 6-162
H_C6 = 'Une corde joint deux points du cercle ; un diamètre passe en plus par le centre.'
ajouter('C6-cours-vrai-faux-vocabulaire-cercle', modele(
    'Cours : vrai ou faux sur le vocabulaire du cercle', '6-162', 1,
    [vrai_faux('Un diamètre d\'un cercle est aussi une corde de ce cercle.', True,
               [r'Une corde joint deux points du cercle. Un diamètre joint deux points du cercle en'
                r' passant par le centre : c\'est une corde particulière.'], H_C6),
     vrai_faux('Une corde d\'un cercle passe toujours par son centre.', False,
               [r'Une corde joint deux points du cercle, n\'importe lesquels : elle ne passe pas'
                r' forcément par le centre.',
                r'Les cordes qui passent par le centre sont les diamètres.'], H_C6),
     vrai_faux('Le rayon d\'un cercle est la moitié de son diamètre.', True,
               [r'Un diamètre est formé de deux rayons mis bout à bout : $\text{diamètre}=2\times'
                r'\text{rayon}$, donc le rayon est la moitié du diamètre.'],
               'Un diamètre passe par le centre : de combien de rayons est-il fait ?')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : un diamètre est une corde, une corde ne passe pas forcément par le centre, le'
    ' rayon est la moitié du diamètre', cours=True, delay=30))


# =============================================================================================
# F. Vocabulaire du cercle · Méthodes
# =============================================================================================

# M4 — ranger, 6-162
ajouter('M4-methode-cercle-de-diametre', modele(
    'Méthode : tracer le cercle de diamètre [AB]', '6-162', 1,
    [ranger('On veut tracer le cercle de diamètre $[AB]$. Range les étapes dans l\'ordre.',
            ['Placer le milieu $I$ du segment $[AB]$',
             'Piquer la pointe du compas en $I$ et l\'ouvrir jusqu\'à $A$',
             'Tracer le cercle'],
            [r'Le centre d\'un cercle est le milieu de chacun de ses diamètres : on place d\'abord le'
             r' milieu $I$ de $[AB]$.',
             r'Le rayon est $IA$, la moitié de $AB$ : on pique en $I$, on ouvre jusqu\'à $A$, et le'
             r' cercle passe aussi par $B$.'],
            'Où est le centre d\'un cercle par rapport à un de ses diamètres ?')],
    specs_ranger(0, ORDRE_M4),
    'Étapes à ranger : placer le milieu de [AB], ouvrir le compas de I à A, tracer', delay=45))

# M5 — choix, 6-162
ajouter('M5-methode-ouverture-compas-diametre', modele(
    'Méthode : choisir l\'ouverture du compas pour un diamètre donné', '6-162', 1,
    [choix('Pour tracer un cercle de diamètre ${{d}}~\\unit{cm}$, de combien faut-il ouvrir le'
           ' compas ?',
           '${{eval:d/2;d}}~\\unit{cm}$, la moitié du diamètre',
           ['${{d}}~\\unit{cm}$, le diamètre', '${{eval:2*d}}~\\unit{cm}$, le double du diamètre',
            '${{d}}~\\unit{cm}$, puis on ne trace que la moitié du cercle'],
           [r'L\'écartement du compas est le **rayon** : la distance entre la pointe (le centre) et la'
            r' mine (un point du cercle).',
            r'Le rayon est la moitié du diamètre : ${{d}}\div2=' + P('{{eval:d/2;d}}') + r'~\unit{cm}$.'],
           'La pointe du compas est au centre, la mine sur le cercle : quelle longueur sépare les'
           ' deux ?', [('d', '5..15')])],
    specs_choix(0, 'la moitié du diamètre', ['le diamètre', 'le double', 'demi-cercle'], {'d': 7}),
    'Choix de la démarche : ouverture du compas = rayon = diamètre ÷ 2 (diamètre tiré ; pièges : le'
    ' diamètre, le double, un demi-cercle)', delay=45))


# =============================================================================================
# G. Cercle et disque : ensembles de points · Cours
# =============================================================================================

# C7 — carte, 6-163
VERSO_C7 = [
    r'Le **cercle** de centre $O$ et de rayon $3~\unit{cm}$ est formé de **tous les points situés à'
    r' $3~\unit{cm}$ de $O$**, ni plus ni moins.',
    r'Le **disque** de centre $O$ et de rayon $3~\unit{cm}$ est formé de tous les points situés **à'
    r' $3~\unit{cm}$ de $O$ au plus**.',
    r'$OM=3~\unit{cm}$ : $M$ est $' + P(r'\text{sur le cercle}') + r'$ ; $ON<3~\unit{cm}$ : $N$ est'
    r' $' + P(r'\text{dans le disque}') + r'$ ; $OP>3~\unit{cm}$ : $P$ est $' + P(r'\text{hors du disque}')
    + '$.']
ajouter('C7-cours-carte-cercle-disque-ensembles', modele(
    'Cours : le cercle et le disque, des ensembles de points', '6-163', 1,
    [carte_v('Le disque grisé a pour centre $O$ et pour rayon $3~\\unit{cm}$. Quels points forment'
             ' le cercle ? le disque ? Où sont $M$, $N$ et $P$ ?' + FIG_C7, VERSO_C7,
             'Compare la distance de chaque point au centre avec le rayon.')],
    [], 'Carte de cours : cercle = points à r du centre, disque = points à r au plus ; sur le cercle,'
    ' dans le disque, hors du disque selon OM', cours=True, carte=True))


# =============================================================================================
# H. Problèmes de distances à un point · Méthodes
# =============================================================================================

# M6 — choix, 6-164
H_M6 = 'Les points situés à une distance donnée d\'un point forment un cercle.'
ajouter('M6-methode-points-a-distance-de-deux-points', modele(
    'Méthode : que tracer pour trouver des points à des distances données de deux points', '6-164',
    1,
    [choix('On cherche les points situés **à ${{a}}~\\unit{cm}$ de $A$** et **à ${{b}}~\\unit{cm}$'
           ' de $B$**. Que faut-il tracer ?',
           'Le cercle de centre $A$ et de rayon ${{a}}~\\unit{cm}$ et le cercle de centre $B$ et de'
           ' rayon ${{b}}~\\unit{cm}$, puis prendre leurs points communs',
           ['Le cercle de centre $A$ et de rayon ${{eval:a+b}}~\\unit{cm}$', 'Le segment $[AB]$',
            'Le milieu du segment $[AB]$'],
           [r'Les points à ${{a}}~\unit{cm}$ de $A$ forment le cercle de centre $A$ et de rayon'
            r' ${{a}}~\unit{cm}$ ; ceux à ${{b}}~\unit{cm}$ de $B$, le cercle de centre $B$ et de rayon'
            r' ${{b}}~\unit{cm}$.',
            r'Les points cherchés sont sur les deux cercles à la fois : ce sont leurs $'
            + P(r'\text{points communs}') + '$.'], H_M6,
           [('a', '2..5'), ('b', '2..5')], ['a!=b']),
     choix('On cherche les points situés **à ${{a}}~\\unit{cm}$ au plus de $A$** et **à'
           ' ${{b}}~\\unit{cm}$ au plus de $B$**. Que faut-il tracer ?',
           'Le disque de centre $A$ et de rayon ${{a}}~\\unit{cm}$ et le disque de centre $B$ et de'
           ' rayon ${{b}}~\\unit{cm}$, puis prendre leur partie commune',
           ['Le cercle de centre $A$ et de rayon ${{a}}~\\unit{cm}$ et le cercle de centre $B$ et de'
            ' rayon ${{b}}~\\unit{cm}$, puis prendre leurs points communs',
            'Le disque de centre $A$ et de rayon ${{eval:a+b}}~\\unit{cm}$', 'Le segment $[AB]$'],
           [r'« Au plus » : les points à ${{a}}~\unit{cm}$ au plus de $A$ forment le **disque** de'
            r' centre $A$ et de rayon ${{a}}~\unit{cm}$, pas seulement le cercle.',
            r'Les points cherchés sont dans les deux disques à la fois : c\'est leur $'
            + P(r'\text{partie commune}') + '$.'],
           '« Au plus » : le point peut être plus près. Cercle ou disque ?',
           [('a', '2..5'), ('b', '2..5')], ['a!=b'])],
    specs_choix(0, 'deux cercles', ['un cercle de rayon a + b', 'le segment', 'le milieu'],
                {'a': 3, 'b': 2})
    + specs_choix(1, 'deux disques', ['deux cercles', 'un disque de rayon a + b', 'le segment'],
                  {'a': 3, 'b': 2}),
    'Choix de la démarche : « à a de A et à b de B » → deux cercles et leurs points communs ; « au'
    ' plus » → deux disques et leur partie commune (distances tirées)', delay=45))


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
