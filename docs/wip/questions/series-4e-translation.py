"""Écrit les 9 modèles neufs du chantier series-4e-translation (4e, « Faire glisser une figure : la
translation ») dans scripts/questions/4e-series-translation/.

Phase 0 validée par David le 2026-12-19 : docs/wip/series-4e-translation-progress.md, section
« Lot des modèles : phase 0 », groupes A à F.

Formes (comme le lot series-4e-fractions) :
- Cours : cartes à retourner (C1, C3 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées). Intention `method`.
- Applications : cases numériques, trois erreurs prévues chacune (A1, A2).
- Algorithme : bloc tortue à modifier (T1), jugé sur la position du tracé. Intention `algorithm`.
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point : 4-030, 4-031, 4-032 → « Translations » ; 4-069 → « Variables et
instructions ».

Usage : python3 docs/wip/questions/series-4e-translation.py scripts/questions/4e-series-translation
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-4e-fractions)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, noeud, variations, specs, description, intent=None, carte=False,
           delay=20):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['4'], 'level': 1, 'delay': delay,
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


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None, apres=''):
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + apres + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def nombre(enonce, attendu, erreurs, steps, hint, variables=None, conditions=None):
    """Case numérique ; erreurs = [(label, réponse, message)]."""
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': attendu,
                               'expectedErrors': [{'label': l, 'answer': a, 'message': m}
                                                  for l, a, m in erreurs]}],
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


def specs_nombre(vi, juste, erreurs, variables):
    """erreurs = [(label, réponse, message obtenu)]."""
    out = [spec('Juste : ' + juste, vi, juste, 'correct', variables)]
    for l, a, m in erreurs:
        out.append(spec('Erreur prévue : ' + l, vi, a, 'incorrect', variables, m))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


N_TR = 'Géométrie > Translations'
N_ALGO = 'Algorithmique > Variables et instructions'


def fig(fenetre, description, lignes, grille=True):
    tete = 'fenetre: ' + fenetre + '\n' + ('grille: 1\n' if grille else '')
    return '\n\n```figure\n' + tete + 'description: ' + description + '\n---\n' + '\n'.join(lignes) + '\n```'


def polygone(nom, pts, couleur):
    lignes = [f'{nom}{k} = point({x}, {y}, visible=faux)' for k, (x, y) in enumerate(pts)]
    lignes.append('polygone(' + ', '.join(f'{nom}{k}' for k in range(len(pts)))
                  + f', remplissage="{couleur}")')
    return lignes


# Figure en L (sans symétrie), sur quadrillage.
L_F = [(2, 2), (4, 2), (4, 3), (3, 3), (3, 5), (2, 5)]
L_MIROIR = [(18 - x, y) for x, y in L_F]
L_DEMI_TOUR = [(18 - x, 7 - y) for x, y in L_F]

# Triangle ABC et son image DEF (figure d'e7ef2835).
FIG_TRIANGLES = fig('0 ; 12 ; 0 ; 7.5',
                    "Le triangle ABC et son image, le triangle DEF, par la translation qui transforme A en D.",
                    ['A = point(1, 1, etiquette="bas-gauche")', 'B = point(5, 1.5, etiquette="bas-droite")',
                     'C = point(2.5, 4, etiquette="haut")', 'D = point(6.5, 3.5, etiquette="bas-gauche")',
                     'E = point(10.5, 4, etiquette="bas-droite")', 'F = point(8, 6.5, etiquette="haut")',
                     'polygone(A, B, C)', 'polygone(D, E, F)', 'vecteur(A, D, trait="tirets")'],
                    grille=False)


def fig_paralleles(a, bleu, rouge):
    """Deux parallèles (d), (d') et une sécante (figure d'a69eb7f7) : angle bleu en E, angle rouge
    correspondant en F."""
    return fig('-6 ; 6 ; -3.8 ; 4.4',
               "Deux droites parallèles (d) et (d') coupées par une sécante ; un angle bleu en haut et"
               " l'angle correspondant, rouge, en bas.",
               ['E = point(0, 1.5, visible=faux)',
                f'F = point(-3*cos({a})/sin({a}), -1.5, visible=faux)',
                'D1 = point(-6, 1.5, visible=faux)', 'D2 = point(6, 1.5, visible=faux)',
                f'T1 = point(4*cos({a}), 1.5 + 4*sin({a}), visible=faux)',
                f'G1 = point(-3*cos({a})/sin({a}) - 6, -1.5, visible=faux)',
                f'G2 = point(-3*cos({a})/sin({a}) + 6, -1.5, visible=faux)',
                'droite(D1, D2)', 'droite(G1, G2)', 'droite(E, F)',
                'texte(-5.4, 1.85, "(d)")', 'texte(-5.4, -1.15, "(d\')")',
                'angle(D2, E, T1, couleur="bleu")', 'angle(G2, F, E, couleur="rouge")',
                f'texte(1.4*cos({a}/2), 1.5 + 1.4*sin({a}/2), "{bleu}", couleur="bleu")',
                f'texte(-3*cos({a})/sin({a}) + 1.4*cos({a}/2), -1.5 + 1.4*sin({a}/2), "{rouge}", couleur="rouge")'],
               grille=False)


# =============================================================================================
# A. Effet d'une translation · Cours (4-030)
# =============================================================================================

FIG_GLISSER = fig('0 ; 12 ; 0 ; 7', 'Quadrillage : la figure F, son image G et trois flèches parallèles de F vers G.',
                  polygone('F', [(1, 1), (3, 1), (3, 2), (2, 2), (2, 4), (1, 4)], 'bleu')
                  + polygone('G', [(8, 3), (10, 3), (10, 4), (9, 4), (9, 6), (8, 6)], 'rouge')
                  + ['P1 = point(1, 1, visible=faux)', 'Q1 = point(8, 3, visible=faux)', 'vecteur(P1, Q1)',
                     'P2 = point(3, 1, visible=faux)', 'Q2 = point(10, 3, visible=faux)', 'vecteur(P2, Q2)',
                     'P3 = point(2, 4, visible=faux)', 'Q3 = point(9, 6, visible=faux)', 'vecteur(P3, Q3)',
                     'texte(1.5, 2.5, "F")', 'texte(8.5, 4.5, "G")'])

ajouter('01-C1-carte-translation', modele(
    'Carte : la translation, faire glisser une figure', '4-030', N_TR,
    [carte_v(r'Que fait la **translation qui transforme $A$ en $B$** à une figure ?',
             [r'Elle fait **glisser** chaque point comme de $A$ à $B$ : même **direction**, même **sens**,'
              r' même **longueur**.' + FIG_GLISSER,
              r'La figure glisse **sans tourner ni se retourner** : elle garde son orientation. La symétrie'
              r' axiale, elle, retourne la figure ; le demi-tour la met tête en bas.',
              r'Sur un quadrillage, on compte les carreaux pour aller de $A$ à $B$ (par exemple $7$ vers la'
              r' droite et $2$ vers le haut), puis on refait ce déplacement depuis chaque sommet.'],
             r'Pense à un tiroir qu\'on ouvre : comment bouge-t-il ?')],
    [], 'Carte de cours : la translation fait glisser une figure (direction, sens, longueur), sans la'
    ' tourner ni la retourner ; sur quadrillage, compter les carreaux', intent='course', carte=True))

ajouter('02-C2-vrai-faux-effet', modele(
    "Cours : effet d'une translation, vrai ou faux", '4-030', N_TR,
    [vrai_faux(r'Une translation peut faire tourner une figure.', False,
               [r'Une translation fait seulement **glisser** la figure : elle ne la fait ni tourner ni'
                r' retourner.',
                r'Une figure qui a tourné est l\'image par une autre transformation (un demi-tour, par'
                r' exemple).'],
               r'Pense au mot « glisser ».'),
     vrai_faux(r'Les flèches qui vont de chaque point d\'une figure à son image par une translation ont'
               r' toutes la même direction, le même sens et la même longueur.', True,
               [r'Chaque point fait **le même déplacement**, celui de $A$ à $B$ : les flèches sont'
                r' parallèles, de même sens et de même longueur.'],
               r'Le déplacement de $A$ à $B$ change-t-il d\'un point à l\'autre ?'),
     vrai_faux(r'Une figure et son image par une translation ont la même orientation : on passe de l\'une à'
               r' l\'autre sans la retourner.', True,
               [r'La figure glisse sans tourner ni se retourner : elle garde son orientation.',
                r'C\'est ce qui la distingue de son image par une symétrie axiale, qui est retournée.'],
               r'Une figure qui glisse sur la table se retourne-t-elle ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True),
    'Vrai ou faux : une translation fait tourner (faux) ; flèches de même direction, sens, longueur ;'
    ' même orientation', intent='course'))

# =============================================================================================
# B. Effet d'une translation · Méthodes (4-030)
# =============================================================================================

FIG_MIROIR = fig('0 ; 18 ; 0 ; 7', 'Quadrillage : la figure F et la figure G.',
                 polygone('F', L_F, 'bleu') + polygone('G', L_MIROIR, 'rouge')
                 + ['texte(2.5, 4, "F")', 'texte(15.5, 4, "G")'])
FIG_DEMI_TOUR = fig('0 ; 18 ; 0 ; 7', 'Quadrillage : la figure F et la figure G.',
                    polygone('F', L_F, 'bleu') + polygone('G', L_DEMI_TOUR, 'rouge')
                    + ['texte(2.5, 4, "F")', 'texte(15.5, 3, "G")'])

ajouter('03-M1-methode-reconnaitre', modele(
    'Méthode : reconnaître une translation', '4-030', N_TR,
    [choix(r'Pour savoir si la figure $G$ est l\'image de la figure $F$ par une translation, on vérifie'
           r' que…',
           r'$G$ a glissé sans tourner ni se retourner : chaque point a fait le même déplacement.',
           [r'$F$ et $G$ ont la même forme.',
            r'$F$ et $G$ ont la même aire.',
            r'$G$ est plus loin que $F$.'],
           [r'Une translation fait faire à **chaque point le même déplacement** : la figure glisse, sans'
            r' tourner ni se retourner.',
            r'La même forme et la même aire ne suffisent pas : une figure retournée (symétrie axiale) ou'
            r' tête en bas (demi-tour) les garde aussi.'],
           r'Qu\'est-ce qui distingue une translation d\'une symétrie ?'),
     choix(r'Par quelle transformation passe-t-on de la figure $F$ à la figure $G$ ?',
           r'une symétrie axiale',
           [r'une translation', r'un demi-tour', r'aucune de ces transformations'],
           [r'$G$ est $F$ **retournée**, comme dans un miroir : c\'est une symétrie axiale (l\'axe est'
            r' vertical, à mi-chemin).',
            r'Une translation ne retourne pas la figure ; un demi-tour la mettrait tête en bas.'],
           r'Compare le pied du L : est-il du même côté dans $F$ et dans $G$ ?', apres=FIG_MIROIR),
     choix(r'Par quelle transformation passe-t-on de la figure $F$ à la figure $G$ ?',
           r'un demi-tour (une symétrie centrale)',
           [r'une translation', r'une symétrie axiale', r'aucune de ces transformations'],
           [r'$G$ est $F$ **tête en bas**, sans être retournée : c\'est un demi-tour.',
            r'Une translation garde la figure dans le même sens ; une symétrie axiale la retourne comme'
            r' dans un miroir.'],
           r'Tourne ta feuille d\'un demi-tour : que devient $F$ ?', apres=FIG_DEMI_TOUR)],
    specs_choix(0, 'même déplacement', ['même forme', 'même aire', 'plus loin'])
    + specs_choix(1, 'symétrie axiale', ['translation', 'demi-tour', 'aucune'])
    + specs_choix(2, 'demi-tour', ['translation', 'symétrie axiale', 'aucune']),
    'Choix de la démarche : reconnaître une translation (même déplacement), une symétrie axiale'
    ' (figure retournée), un demi-tour (tête en bas)', intent='method'))

# =============================================================================================
# C. Ce que conserve une translation · Cours (4-032)
# =============================================================================================

ajouter('04-C3-carte-conservation', modele(
    'Carte : ce que conserve une translation', '4-032', N_TR,
    [carte_v(r'Que **conserve** une translation ?',
             [r'Une figure et son image sont superposables : la translation conserve les **longueurs**, les'
              r' **angles**, les **périmètres** et les **aires**.',
              r'Elle conserve aussi l\'**alignement**, le **parallélisme** et les **milieux**.',
              r'L\'image d\'une droite est une droite **parallèle** ; l\'image d\'un cercle est un cercle de'
              r' **même rayon**, dont le centre est l\'image du centre.',
              r'Un angle qu\'on fait glisser le long d\'une sécante vient sur l\'angle **correspondant** :'
              r' les deux angles ont la même mesure.' + fig_paralleles(55, '55°', '55°')],
             r'Une figure qui glisse se déforme-t-elle ?')],
    [], 'Carte de cours : longueurs, angles, périmètres, aires, alignement, parallélisme, milieux ; image'
    " d'une droite, d'un cercle ; angles correspondants", intent='course', carte=True))

ajouter('05-C4-vrai-faux-conservation', modele(
    'Cours : ce que conserve une translation, vrai ou faux', '4-032', N_TR,
    [vrai_faux(r'L\'image d\'un cercle de rayon ${{r}}~\unit{cm}$ par une translation est un cercle de'
               r' rayon ${{r}}~\unit{cm}$.', True,
               [r'Une translation conserve les longueurs : le rayon ne change pas.',
                r'Le centre du cercle image est l\'image du centre.'],
               r'Le cercle grandit-il en glissant ?', [('r', '2..9')]),
     vrai_faux(r'Si $M$ est le milieu de $[AB]$, son image $M\'$ par une translation est le milieu de'
               r' $[A\'B\']$.', True,
               [r'Une translation conserve les longueurs : $A\'M\' = AM$ et $M\'B\' = MB$.',
                r'Comme $AM = MB$, on a $A\'M\' = M\'B\'$ : $M\'$ est le milieu de $[A\'B\']$.'],
               r'Compare $A\'M\'$ et $M\'B\'$.'),
     vrai_faux(r'L\'image par une translation d\'un triangle d\'aire ${{s}}~\unit{cm^2}$ peut avoir une'
               r' aire plus grande que ${{s}}~\unit{cm^2}$.', False,
               [r'Une translation conserve les aires : le triangle image a une aire de'
                r' ${{s}}~\unit{cm^2}$, ni plus ni moins.'],
               r'La figure se déforme-t-elle en glissant ?', [('s', '6..40')])],
    specs_vf(0, True, {'r': 4}) + specs_vf(1, True) + specs_vf(2, False, {'s': 12}),
    "Vrai ou faux : rayon de l'image d'un cercle ; image du milieu ; aire de l'image (faux si plus"
    ' grande)', intent='course'))

# =============================================================================================
# D. Ce que conserve une translation · Méthodes (4-032)
# =============================================================================================

ajouter('06-M2-methode-conservation', modele(
    'Méthode : une longueur ou un angle par translation', '4-032', N_TR,
    [choix(r'Le triangle $DEF$ est l\'image du triangle $ABC$ par la translation qui transforme $A$ en'
           r' $D$. On connaît la longueur $AB$ et on cherche $DE$. On…',
           r'utilise que la translation conserve les longueurs : $DE = AB$.',
           [r'mesure $DE$ sur la figure.',
            r'prend $DE = AD$, la longueur du glissement.',
            r'ne peut pas savoir sans autre donnée.'],
           [r'$[DE]$ est l\'image de $[AB]$, et une translation **conserve les longueurs** : $DE = AB$.',
            r'Une mesure sur la figure n\'est pas une preuve ; $AD$ est la longueur du glissement, pas celle'
            r' d\'un côté.'],
           r'De quel segment $[DE]$ est-il l\'image ?', apres=FIG_TRIANGLES),
     choix(r'Le triangle $DEF$ est l\'image du triangle $ABC$ par la translation qui transforme $A$ en'
           r' $D$. On connaît l\'angle $\widehat{ABC}$ et on cherche $\widehat{DEF}$. On…',
           r'utilise que la translation conserve les angles : $\widehat{DEF} = \widehat{ABC}$.',
           [r'calcule $180^\circ - \widehat{ABC}$.',
            r'prend $\widehat{DEF} = \widehat{BAC}$.',
            r'ne peut pas savoir sans autre donnée.'],
           [r'$\widehat{DEF}$ est l\'image de $\widehat{ABC}$ (les sommets dans le même ordre), et une'
            r' translation **conserve les angles**.',
            r'$180^\circ - \widehat{ABC}$ serait le supplémentaire ; $\widehat{BAC}$ a pour image'
            r' $\widehat{EDF}$, pas $\widehat{DEF}$.'],
           r'Quel est l\'angle de sommet $B$ dans le triangle $ABC$ ? Son image a pour sommet…',
           apres=FIG_TRIANGLES),
     choix(r'Le triangle $DEF$ est l\'image du triangle $ABC$ par la translation qui transforme $A$ en'
           r' $D$. Quel segment est l\'image du segment $[BC]$ ?',
           r'$[EF]$', [r'$[DE]$', r'$[DF]$', r'$[BE]$'],
           [r'Les images se lisent dans le même ordre : $A \to D$, $B \to E$, $C \to F$.',
            r'L\'image de $[BC]$ est donc $[EF]$ ; $[BE]$ joint un point à son image, c\'est une flèche du'
            r' glissement.'],
           r'Quelle est l\'image de $B$ ? Celle de $C$ ?', apres=FIG_TRIANGLES)],
    specs_choix(0, 'DE = AB', ['mesurer', 'DE = AD', 'impossible'])
    + specs_choix(1, 'angle conservé', ['supplémentaire', 'BAC', 'impossible'])
    + specs_choix(2, '[EF]', ['[DE]', '[DF]', '[BE]']),
    'Choix de la démarche : une longueur, un angle par une translation (conservation) ; repérer'
    " l'image d'un segment", intent='method'))

# =============================================================================================
# E. Ce que conserve une translation · Applications (4-031, 4-032)
# =============================================================================================

A_VAR = [('a', '35..80')]
A_COND = ['a!=45']

FIG_ANGLE = fig('0 ; 13 ; 0 ; 7.5',
                "L'angle UOV, de {{a}} degrés, et son image XAY par la translation qui transforme O en A.",
                ['O = point(1, 1, etiquette="bas-gauche")', 'U = point(5, 1, etiquette="bas")',
                 'V = point(1 + 4*cos({{a}}), 1 + 4*sin({{a}}), etiquette="haut")',
                 'A = point(7.5, 2.5, etiquette="bas-gauche")', 'X = point(11.5, 2.5, etiquette="bas")',
                 'Y = point(7.5 + 4*cos({{a}}), 2.5 + 4*sin({{a}}), etiquette="haut")',
                 'segment(O, U)', 'segment(O, V)', 'segment(A, X)', 'segment(A, Y)',
                 'vecteur(O, A, trait="tirets")',
                 'angle(U, O, V, couleur="bleu")', 'angle(X, A, Y, couleur="rouge")',
                 'texte(1 + 1.6*cos({{a}}/2), 1 + 1.6*sin({{a}}/2), "{{a}}°", couleur="bleu")',
                 'texte(7.5 + 1.6*cos({{a}}/2), 2.5 + 1.6*sin({{a}}/2), "?", couleur="rouge")'],
                grille=False)

ERR_ANGLE = [('180 − a', '{{eval:180-a}}',
              'Tu as calculé le supplémentaire : une translation conserve les angles, l\'angle image a la même'
              ' mesure.'),
             ('90 − a', '{{eval:90-a}}',
              'Tu as calculé le complémentaire : une translation conserve les angles, l\'angle image a la même'
              ' mesure.'),
             ('360 − a', '{{eval:360-a}}',
              'Un tour complet n\'a rien à voir ici : une translation conserve les angles, l\'angle image a la'
              ' même mesure.')]

ajouter('07-A1-angle-image', modele(
    'Angle image par une translation', '4-031', N_TR,
    [nombre(r'L\'angle $\widehat{XAY}$ est l\'image de l\'angle $\widehat{UOV}$ par la translation qui'
            r' transforme $O$ en $A$. On sait que $\widehat{UOV} = {{a}}^\circ$.' + FIG_ANGLE
            + '\n\n$\\widehat{XAY} = ?^\\circ$',
            '{{a}}', ERR_ANGLE,
            [r'Une translation **conserve les angles** : l\'angle image a la même mesure.',
             r'$\widehat{XAY} = \widehat{UOV} = {{a}}^\circ$.'],
            r'La translation déforme-t-elle l\'angle ?', A_VAR, A_COND),
     nombre(r'Les droites $(d)$ et $(d\')$ sont parallèles : $(d\')$ est l\'image de $(d)$ par une'
            r' translation qui la fait glisser le long de la sécante. L\'angle bleu mesure ${{a}}^\circ$.'
            + fig_paralleles('{{a}}', '{{a}}°', '?')
            + '\n\nCombien mesure l\'angle rouge ?\n\n$\\text{angle rouge} = ?^\\circ$',
            '{{a}}', ERR_ANGLE,
            [r'En glissant le long de la sécante, l\'angle bleu vient sur l\'angle rouge : ce sont des'
             r' angles **correspondants**.',
             r'Une translation conserve les angles : l\'angle rouge mesure ${{a}}^\circ$.'],
            r'Fais glisser l\'angle bleu le long de la sécante : où arrive-t-il ?', A_VAR, A_COND)],
    specs_nombre(0, '50', [('180 − a', '130', ERR_ANGLE[0][2]), ('90 − a', '40', ERR_ANGLE[1][2]),
                           ('360 − a', '310', ERR_ANGLE[2][2])], {'a': 50})
    + specs_nombre(1, '50', [('180 − a', '130', ERR_ANGLE[0][2]), ('90 − a', '40', ERR_ANGLE[1][2]),
                             ('360 − a', '310', ERR_ANGLE[2][2])], {'a': 50}),
    "Angle image par une translation : image d'un angle ; angles correspondants de deux parallèles,"
    " l'une image de l'autre", delay=30))

M_A2 = [
    'Tu as donné le diamètre : une translation conserve les longueurs, le rayon ne change pas.',
    "Le cercle glisse sans grandir : la longueur du glissement ne s\\'ajoute pas au rayon.",
    'Tu as donné la longueur du glissement : le rayon du cercle image est celui du cercle de départ.',
    'Le périmètre est la somme des trois côtés : tu en as oublié un.',
    "Le triangle glisse sans grandir : la longueur du glissement ne s\\'ajoute pas au périmètre.",
    "Tu as donné la longueur du glissement : le périmètre de l\\'image est celui du triangle de départ.",
    "Tu as calculé le périmètre : l\\'aire du rectangle, c\\'est longueur fois largeur.",
    "Le rectangle image ne s\\'ajoute pas au premier : une translation conserve l\\'aire.",
    "L\\'aire du rectangle, c\\'est longueur fois largeur, pas leur somme.",
]


ajouter('08-A2-rayon-perimetre-aire', modele(
    "Rayon, périmètre et aire de l'image par une translation", '4-032', N_TR,
    [nombre(r'Un cercle de centre $O$ a pour rayon ${{r}}~\unit{cm}$. Par une translation, son centre'
            r' $O$ vient en $O\'$, avec $OO\' = {{d}}~\unit{cm}$.' + '\n\nLe rayon du cercle image mesure'
            r' $?~\unit{cm}$.',
            '{{r}}',
            [('diamètre', '{{eval:2*r}}', M_A2[0]),
             ('rayon + glissement', '{{eval:r+d}}', M_A2[1]),
             ('glissement', '{{d}}', M_A2[2])],
            [r'Une translation **conserve les longueurs** : le cercle image a le même rayon.',
             r'Le rayon du cercle image mesure ${{r}}~\unit{cm}$ ; la longueur $OO\'$ ne sert pas.'],
            r'Le cercle se déforme-t-il en glissant ?',
            [('r', '2..9'), ('d', '3..15')], ['d!=r', 'd!=2*r']),
     nombre(r'Un triangle a des côtés de ${{a}}~\unit{cm}$, ${{b}}~\unit{cm}$ et ${{c}}~\unit{cm}$. On le'
            r' fait glisser de ${{d}}~\unit{cm}$ par une translation.' + '\n\nLe périmètre du triangle'
            r' image mesure $?~\unit{cm}$.',
            '{{eval:a+b+c}}',
            [('deux côtés', '{{eval:a+b}}', M_A2[3]),
             ('glissement ajouté', '{{eval:a+b+c+d}}', M_A2[4]),
             ('glissement', '{{d}}', M_A2[5])],
            [r'Une translation **conserve les longueurs** : les côtés du triangle image mesurent'
             r' ${{a}}~\unit{cm}$, ${{b}}~\unit{cm}$ et ${{c}}~\unit{cm}$.',
             r'Son périmètre : ${{a}} + {{b}} + {{c}} = {{eval:a+b+c}}~\unit{cm}$.'],
            r'Que deviennent les côtés du triangle ?',
            [('a', '3..9'), ('b', '3..9'), ('c', '3..9'), ('d', '4..20')],
            ['a<b+c', 'b<a+c', 'c<a+b', 'a<=b', 'b<=c', 'd!=a+b', 'd!=a+b+c']),
     nombre(r'Un rectangle mesure ${{lo}}~\unit{cm}$ sur ${{la}}~\unit{cm}$. On le fait glisser de'
            r' ${{d}}~\unit{cm}$ par une translation.' + '\n\nL\'aire du rectangle image mesure'
            r' $?~\unit{cm^2}$.',
            '{{eval:lo*la}}',
            [('périmètre', '{{eval:2*(lo+la)}}', M_A2[6]),
             ('aire doublée', '{{eval:2*lo*la}}', M_A2[7]),
             ('somme des côtés', '{{eval:lo+la}}', M_A2[8])],
            [r'Une translation **conserve les aires** : le rectangle image a la même aire.',
             r'Aire : ${{lo}} \times {{la}} = {{eval:lo*la}}~\unit{cm^2}$.'],
            r'Le rectangle se déforme-t-il en glissant ?',
            [('lo', '3..12'), ('la', '2..9'), ('d', '3..15')], ['la<lo', 'lo*la!=2*(lo+la)'])],
    specs_nombre(0, '4', [('diamètre', '8', M_A2[0]), ('rayon + glissement', '13', M_A2[1]),
                          ('glissement', '9', M_A2[2])], {'r': 4, 'd': 9})
    + specs_nombre(1, '15', [('deux côtés', '9', M_A2[3]), ('glissement ajouté', '27', M_A2[4]),
                             ('glissement', '12', M_A2[5])], {'a': 4, 'b': 5, 'c': 6, 'd': 12})
    + specs_nombre(2, '24', [('périmètre', '20', M_A2[6]), ('aire doublée', '48', M_A2[7]),
                             ('somme des côtés', '10', M_A2[8])], {'lo': 6, 'la': 4, 'd': 5}),
    "Rayon de l'image d'un cercle, périmètre de l'image d'un triangle, aire de l'image d'un"
    ' rectangle par une translation', delay=30))

# =============================================================================================
# F. Translater un tracé · Algorithmes (4-069)
# =============================================================================================

CARRE = 'répéter 4 [ avancer {{c}} ; tourner à gauche 90 ]'
RECT = 'répéter 2 [ avancer {{l}} ; tourner à gauche 90 ; avancer {{h}} ; tourner à gauche 90 ]'
L_TRACE = 'tourner à droite 90 ; avancer {{a}} ; tourner à gauche 90 ; avancer {{b}}'


def tortue(enonce, depart, attendu, steps, hint, variables, conditions=None):
    bloc = ('\n\n```tortue\nattendu: ' + attendu + '\nmontrer: oui\ncomparer: position\ndépart: '
            + depart + '\n```')
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [], 'blanks': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def concret(prog, valeurs):
    for k, v in valeurs.items():
        prog = prog.replace('{{' + k + '}}', str(v))
    return prog


V0 = {'c': 3, 'k': 5}
V1 = {'l': 4, 'h': 2, 'k': 4}
V2 = {'a': 3, 'b': 2, 'k': 4, 'm': 2}

ajouter('09-T1-translater-un-trace', modele(
    'Translater un tracé de la tortue', '4-069', N_ALGO,
    [tortue(r'Le programme posé dans l\'espace de travail fait tracer à la tortue un carré de côté ${{c}}$.'
            r' Au départ, elle regarde vers la droite.' + '\n\n' + r'Modifie-le pour qu\'elle trace l\'image'
            r' de ce carré par la translation de ${{k}}$ carreaux vers la droite (la figure en gris).',
            CARRE, 'lever le stylo ; avancer {{k}} ; baisser le stylo ; ' + CARRE,
            [r'On déplace d\'abord la tortue **sans tracer** : lever le stylo, avancer de ${{k}}$, baisser'
             r' le stylo.',
             r'Puis on garde le programme du carré tel quel : la translation ne change ni la forme ni'
             r' l\'orientation.'],
            r'Comment déplacer la tortue sans laisser de trait ?',
            [('c', '2..4'), ('k', '{{eval:c+1}}..{{eval:c+4}}')]),
     tortue(r'Le programme posé dans l\'espace de travail fait tracer à la tortue un rectangle de ${{l}}$'
            r' carreaux sur ${{h}}$. Au départ, elle regarde vers la droite.' + '\n\n' + r'Modifie-le pour'
            r' qu\'elle trace l\'image de ce rectangle par la translation de ${{k}}$ carreaux vers le haut'
            r' (la figure en gris).',
            RECT, 'lever le stylo ; tourner à gauche 90 ; avancer {{k}} ; tourner à droite 90 ; baisser le'
            ' stylo ; ' + RECT,
            [r'On monte la tortue **sans tracer** : lever le stylo, tourner à gauche de $90°$, avancer de'
             r' ${{k}}$, puis tourner à droite de $90°$ pour qu\'elle regarde de nouveau vers la droite.',
             r'On baisse le stylo et on garde le programme du rectangle : la translation ne le fait pas'
             r' tourner.'],
            r'Après le déplacement, la tortue doit regarder dans la même direction qu\'au départ.',
            [('l', '3..5'), ('h', '2..3'), ('k', '{{eval:h+1}}..{{eval:h+3}}')]),
     tortue(r'Le programme posé dans l\'espace de travail fait tracer à la tortue un L, qui descend de'
            r' ${{a}}$ carreaux puis va vers la droite sur ${{b}}$ carreaux. Au départ, elle regarde vers la'
            r' droite.' + '\n\n' + r'Modifie-le pour qu\'elle trace l\'image de ce L par la translation de'
            r' ${{k}}$ carreaux vers la droite et ${{m}}$ vers le haut (la figure en gris).',
            L_TRACE, 'lever le stylo ; avancer {{k}} ; tourner à gauche 90 ; avancer {{m}} ; tourner à'
            ' droite 90 ; baisser le stylo ; ' + L_TRACE,
            [r'On déplace la tortue **sans tracer** : lever le stylo, avancer de ${{k}}$ vers la droite,'
             r' tourner à gauche, avancer de ${{m}}$ vers le haut, puis tourner à droite pour retrouver la'
             r' direction du départ.',
             r'On baisse le stylo et on garde le programme du L.'],
            r'Fais d\'abord le glissement en deux temps : vers la droite, puis vers le haut.',
            [('a', '2..4'), ('b', '2..3'), ('k', '{{eval:b+1}}..{{eval:b+3}}'), ('m', '1..3')])],
    [spec('Juste', 0, concret('lever le stylo ; avancer {{k}} ; baisser le stylo ; ' + CARRE, V0), 'correct', V0),
     spec('Erreur : départ laissé tel quel', 0, concret(CARRE, V0), 'incorrect', V0),
     spec('Erreur : stylo baissé pendant le glissement', 0, concret('avancer {{k}} ; ' + CARRE, V0), 'incorrect', V0),
     spec('Erreur : glissement vers la gauche', 0,
          concret('lever le stylo ; reculer {{k}} ; baisser le stylo ; ' + CARRE, V0), 'incorrect', V0),
     spec('Juste', 1, concret('lever le stylo ; tourner à gauche 90 ; avancer {{k}} ; tourner à droite 90 ;'
                              ' baisser le stylo ; ' + RECT, V1), 'correct', V1),
     spec('Erreur : tortue pas remise vers la droite', 1,
          concret('lever le stylo ; tourner à gauche 90 ; avancer {{k}} ; baisser le stylo ; ' + RECT, V1),
          'incorrect', V1),
     spec('Erreur : départ laissé tel quel', 1, concret(RECT, V1), 'incorrect', V1),
     spec('Juste', 2, concret('lever le stylo ; avancer {{k}} ; tourner à gauche 90 ; avancer {{m}} ;'
                              ' tourner à droite 90 ; baisser le stylo ; ' + L_TRACE, V2), 'correct', V2),
     spec('Juste, glissement vers le haut d\'abord', 2,
          concret('lever le stylo ; tourner à gauche 90 ; avancer {{m}} ; tourner à droite 90 ; avancer'
                  ' {{k}} ; baisser le stylo ; ' + L_TRACE, V2), 'correct', V2),
     spec('Erreur : seulement vers la droite', 2,
          concret('lever le stylo ; avancer {{k}} ; baisser le stylo ; ' + L_TRACE, V2), 'incorrect', V2)],
    'Modifier un programme tortue pour tracer l\'image de la figure par une translation (lever le'
    ' stylo, glisser, baisser le stylo)', intent='algorithm', delay=120))


# =============================================================================================
# Écriture
# =============================================================================================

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
    with open(os.path.join(DOSSIER, nom + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
