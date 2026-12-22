"""Écrit les 23 modèles neufs du chantier series-6e-triangles (6e, « Calculer un angle sans le
mesurer : les triangles ») dans scripts/questions/6e-series-triangles/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-6e-triangles-progress.md, section
« Lot des modèles : phase 0 », groupes A à G.

Formes (comme le lot series-6e-angles) :
- Cours : cartes à retourner (C1, C4, C6, C8 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C3, C5, C7 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (bonne proposition écrite en premier, index 0),
  ou étapes à ranger (M2, M3, M10 : ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Problèmes : cases à saisie, erreurs prévues par case (P1 à P3), ou choix (P4).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : tous sous « Géométrie > Figures planes > triangles », nœud des 7 points du chapitre.

Usage : python3 docs/wip/questions/series-6e-triangles.py scripts/questions/6e-series-triangles
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_TRI = 'Géométrie > Figures planes > triangles'


# ---------------------------------------------------------------------------------------------
# Briques (celles des lots series-6e-angles et series-6e-algebre)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, variations, specs, description, cours=False, carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': N_TRI, 'point': point}, 'title': title,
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


def saisies(enonce, cases, steps, hint, variables=None, conditions=None):
    """Cases à saisie : `cases` = [(réponse attendue, [erreurs prévues])]."""
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': a, 'expectedErrors': errs} for a, errs in cases],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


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


def specs_cases(vi, variables, justes, erreurs_par_case):
    """Une spec `incorrect` par erreur prévue : la case fautive, les autres justes."""
    out = [spec('Réponses justes : ' + ', '.join(str(j) for j in justes), vi,
                [str(j) for j in justes], 'correct', variables)]
    for i, erreurs in enumerate(erreurs_par_case):
        for valeur, message in erreurs:
            reponses = [str(j) for j in justes]
            reponses[i] = str(valeur)
            out.append(spec(f'Case {i + 1}, erreur prévue : ' + message, vi, reponses,
                            'incorrect', variables, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('35') → \\textcolor{…}{35}."""
    return PRIM + '{' + x + '}'


def ang(x):
    return r'\widehat{' + x + '}'


# Ordre affiché des étapes à ranger (ranger-attendus.ts, specs à variables fixées).
ORDRE_M2 = ['3', '0', '1', '2']
ORDRE_M3 = ['3', '0', '1', '2']
ORDRE_M10 = ['3', '0', '1', '2']


# ---------------------------------------------------------------------------------------------
# Figures : coordonnées calculées ici, écrites en clair dans le bloc
# ---------------------------------------------------------------------------------------------


def sommet(base, a, b):
    """C du triangle A(0, 0), B(base, 0), d'angles a en A et b en B (degrés)."""
    ta, tb = math.tan(math.radians(a)), math.tan(math.radians(b))
    x = base * tb / (ta + tb)
    return round(x, 2), round(x * ta, 2)


def pt(p, r, deg):
    return (round(p[0] + r * math.cos(math.radians(deg)), 2),
            round(p[1] + r * math.sin(math.radians(deg)), 2))


def fig(fenetre, description, lignes):
    return ('\n\n```figure\nfenetre: ' + fenetre + '\ngrille: non\ndescription: ' + description
            + '\n---\n' + '\n'.join(lignes) + '\n```')


def fig_triangle_angles(a, b, textes, description):
    """Triangle ABC, A(0, 0), B(6, 0), angles a et b ; `textes` = (A, B, C) écrits près des
    sommets, None pour ne rien écrire."""
    cx, cy = sommet(6, a, b)
    c = 180 - a - b
    tA, tB = pt((0, 0), 1.2, a / 2), pt((6, 0), 1.2, 180 - b / 2)
    dirC = 180 + a + c / 2  # bissectrice en C : de CA (180 + a) vers CB
    tC = pt((cx, cy), 1.1, dirC)
    lignes = [f'A = point(0, 0, etiquette="bas-gauche")', f'B = point(6, 0, etiquette="bas-droite")',
              f'C = point({cx}, {cy}, etiquette="haut")',
              'polygone(A, B, C, couleur="noir", epaisseur=2)',
              'angle(B, A, C, arcRadiusPx=30)', 'angle(C, B, A, arcRadiusPx=30)',
              'angle(A, C, B, arcRadiusPx=26)']
    for nom, t, txt in (('TA', tA, textes[0]), ('TB', tB, textes[1]), ('TC', tC, textes[2])):
        if txt:
            lignes += [f'{nom} = point({t[0]}, {t[1]}, visible=faux)', f'texte({nom}, "{txt}")']
    haut = max(cy + 1, 3)
    return fig(f'-1 ; 7 ; -1 ; {round(haut, 1)}', description, lignes)


# Carte C1 : triangle construit au compas, deux arcs qui se coupent en C
def fig_c1():
    cx, cy = sommet(6, 55, 65)
    ra = round(math.hypot(cx, cy), 2)
    rb = round(math.hypot(6 - cx, cy), 2)
    da = math.degrees(math.atan2(cy, cx))
    db = math.degrees(math.atan2(cy, cx - 6))
    return fig('-1 ; 7 ; -1 ; 6.5',
               'Le triangle ABC construit au compas : le côté [AB] tracé, un arc de centre A et un'
               ' arc de centre B qui se coupent en C.',
               ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(6, 0, etiquette="bas-droite")',
                f'C = point({cx}, {cy}, etiquette="haut")',
                'polygone(A, B, C, couleur="noir", epaisseur=2)',
                f'arc(A, rayon={ra}, debut={round(da - 12)}, fin={round(da + 12)}, couleur="bleu")',
                f'arc(B, rayon={rb}, debut={round(db - 12)}, fin={round(db + 12)}, couleur="bleu")'])


def fig_c6():
    """Triangle isocèle en A, angles à la base codés de la même façon."""
    return fig('-1 ; 7 ; -1 ; 5.2',
               'Un triangle ABC isocèle en A : les côtés [AB] et [AC] sont codés égaux, les angles'
               ' en B et en C sont codés égaux.',
               ['B = point(0, 0, etiquette="bas-gauche")', 'C = point(6, 0, etiquette="bas-droite")',
                'A = point(3, 4, etiquette="haut")',
                'polygone(A, B, C, couleur="noir", epaisseur=2)',
                'marque_segment(A, B)', 'marque_segment(A, C)',
                'angle(C, B, A, marque="arcs2", arcRadiusPx=30)',
                'angle(A, C, B, marque="arcs2", arcRadiusPx=30)'])


def fig_c8():
    return fig('-1 ; 10 ; -2.5 ; 8.5',
               'Un triangle ABC, les médiatrices de ses trois côtés qui se coupent en O, et le cercle'
               ' de centre O qui passe par A, B et C.',
               ['A = point(1, 1, etiquette="bas-gauche")', 'B = point(8, 1.5, etiquette="bas-droite")',
                'C = point(4, 7, etiquette="haut")',
                'polygone(A, B, C, couleur="noir", epaisseur=2)',
                'm1 = mediatrice(A, B, couleur="bleu")', 'm2 = mediatrice(B, C, couleur="bleu")',
                'm3 = mediatrice(A, C, couleur="bleu")',
                'O = intersection(m1, m2, etiquette="bas-droite")',
                'cercle(O, passant=A, couleur="rouge")'])


# =============================================================================================
# A. Construire un triangle · Cours (6-173)
# =============================================================================================

VERSO_C1 = [
    r'On commence par un **croquis à main levée**, codé, avec les mesures données : il montre où'
    r' placer chaque point.',
    r'**Trois longueurs** : on trace un côté à la règle, puis deux **arcs de cercle** au compas,'
    r' centrés aux deux bouts, de rayons les deux autres longueurs ; le troisième sommet est au point'
    r' commun des arcs.',
    r'**Deux longueurs et l\'angle entre elles** : règle et **rapporteur**. **Un côté et les deux'
    r' angles à ses bouts** : on trace le côté, puis un angle au rapporteur à chaque bout.',
    r'Triangle **isocèle**, **équilatéral**, **rectangle** : leurs codes donnent les mesures qui'
    r' manquent (côtés égaux, angle droit à l\'équerre).']
ajouter('A-C1-cours-carte-construire-un-triangle', modele(
    'Cours : construire un triangle', '6-173',
    [carte_v('Comment construit-on un triangle quand on connaît ses trois côtés ? Deux côtés et un'
             ' angle ? Un côté et deux angles ?' + fig_c1(), VERSO_C1,
             'Pense aux instruments : la règle, le compas, le rapporteur, l\'équerre.')],
    [], 'Carte de cours : croquis codé, trois longueurs au compas, deux longueurs et un angle, un'
    ' côté et deux angles au rapporteur, triangles particuliers', cours=True, carte=True))

ajouter('A-C2-vrai-faux-construire-un-triangle', modele(
    'Vrai ou faux : construire un triangle', '6-173',
    [vrai_faux('Le croquis à main levée d\'un triangle doit être tracé en vraie grandeur.', False,
               [r'Le croquis sert à **voir** la figure et à y écrire les mesures et les codes.',
                r'Il est tracé à main levée, sans instrument : il n\'est **pas** en vraie grandeur.'],
               'À quoi sert un croquis ? Avec quels instruments le trace-t-on ?'),
     vrai_faux('Pour construire un triangle de côtés ${{a}}\\,\\text{cm}$, ${{eval:a+1}}\\,\\text{cm}$'
               ' et ${{eval:a+2}}\\,\\text{cm}$, on trace un côté, puis deux arcs de cercle au compas.',
               True,
               [r'On trace un côté à la règle, par exemple celui de ${{eval:a+2}}\,\text{cm}$.',
                r'Le troisième sommet est à ${{a}}\,\text{cm}$ d\'un bout et à'
                r' ${{eval:a+1}}\,\text{cm}$ de l\'autre : il est sur deux **arcs de cercle**, à leur'
                r' point commun.'],
               'Le troisième sommet est à une distance donnée de chaque bout du premier côté.',
               [('a', '3..5')]),
     vrai_faux('Si on connaît un côté d\'un triangle et les deux angles à ses extrémités, on peut'
               ' construire ce triangle.', True,
               [r'On trace le côté, puis, au rapporteur, une demi-droite à chaque bout avec l\'angle'
                r' donné.',
                r'Le troisième sommet est le **point commun** des deux demi-droites.'],
               'Trace le côté : que peut-on tracer à chacun de ses bouts ?')],
    specs_vf(0, False) + specs_vf(1, True, {'a': 4}) + specs_vf(2, True),
    'Vrai ou faux : le croquis n\'est pas en vraie grandeur, trois longueurs au compas (tirées), un'
    ' côté et deux angles suffisent', cours=True))


# =============================================================================================
# B. Construire un triangle · Méthodes (6-173)
# =============================================================================================

ajouter('B-M1-methode-instruments-construire-un-triangle', modele(
    'Méthode : quels instruments pour construire un triangle ?', '6-173',
    [choix('On veut construire le triangle $ABC$ tel que $AB={{a}}\\,\\text{cm}$,'
           ' $AC={{b}}\\,\\text{cm}$ et $BC={{c}}\\,\\text{cm}$. De quels instruments a-t-on besoin ?',
           'La règle graduée et le compas',
           ['La règle graduée et le rapporteur', 'Le compas seul', 'L\'équerre seule'],
           [r'On connaît **trois longueurs** : on trace $[AB]$ à la règle, puis deux arcs de cercle'
            r' au **compas**, de centres $A$ et $B$.',
            r'Le rapporteur sert à tracer des angles : ici, aucun angle n\'est donné. Le compas seul ne'
            r' trace pas le premier côté.'],
           'Les données sont-elles des longueurs ou des angles ?',
           [('a', '5..7'), ('b', '3..5'), ('c', '4..6')]),
     choix('On veut construire le triangle $ABC$ tel que $AB={{a}}\\,\\text{cm}$,'
           ' $AC={{b}}\\,\\text{cm}$ et $' + ang('BAC') + '={{x}}^\\circ$. De quels instruments'
           ' a-t-on besoin ?',
           'La règle graduée et le rapporteur',
           ['La règle graduée et le compas', 'Le rapporteur seul', 'L\'équerre seule'],
           [r'On trace $[AB]$ à la règle, puis l\'angle de ${{x}}^\circ$ en $A$ au **rapporteur**, et'
            r' on reporte $AC={{b}}\,\text{cm}$ à la règle sur ce côté.',
            r'Sans rapporteur, on ne trace pas l\'angle ; sans règle, on ne trace pas les côtés.'],
           'Un angle est donné : quel instrument trace un angle ?',
           [('a', '5..7'), ('b', '3..5'), ('x', '35..75')]),
     choix('On veut construire le triangle $ABC$ tel que $AB={{a}}\\,\\text{cm}$,'
           ' $' + ang('BAC') + '={{x}}^\\circ$ et $' + ang('ABC') + '={{y}}^\\circ$. De quels'
           ' instruments a-t-on besoin ?',
           'La règle graduée et le rapporteur',
           ['La règle graduée et le compas', 'Le compas seul', 'L\'équerre seule'],
           [r'On trace $[AB]$ à la règle, puis un angle au **rapporteur** à chaque bout : en $A$'
            r' ${{x}}^\circ$, en $B$ ${{y}}^\circ$.',
            r'Le compas reporte des longueurs : ici, on ne connaît qu\'une longueur.'],
           'Deux angles sont donnés : quel instrument trace un angle ?',
           [('a', '5..7'), ('x', '30..60'), ('y', '40..70')])],
    specs_choix(0, 'règle et compas', ['règle et rapporteur', 'compas seul', 'équerre seule'],
                {'a': 6, 'b': 4, 'c': 5})
    + specs_choix(1, 'règle et rapporteur', ['règle et compas', 'rapporteur seul',
                                             'équerre seule'], {'a': 6, 'b': 4, 'x': 50})
    + specs_choix(2, 'règle et rapporteur', ['règle et compas', 'compas seul', 'équerre seule'],
                  {'a': 6, 'x': 40, 'y': 60}),
    'Choix des instruments : trois longueurs → règle et compas ; deux longueurs et un angle, un côté'
    ' et deux angles → règle et rapporteur (mesures tirées)', delay=45))

ajouter('B-M2-methode-etapes-trois-cotes', modele(
    'Méthode : construire un triangle de trois côtés donnés', '6-173',
    [ranger('On veut construire le triangle $ABC$ tel que $AB={{a}}\\,\\text{cm}$,'
            ' $AC={{b}}\\,\\text{cm}$ et $BC={{c}}\\,\\text{cm}$. Range les étapes dans l\'ordre.',
            ['Tracer le segment $[AB]$ de ${{a}}\\,\\text{cm}$',
             'Tracer un arc de cercle de centre $A$ et de rayon ${{b}}\\,\\text{cm}$',
             'Tracer un arc de cercle de centre $B$ et de rayon ${{c}}\\,\\text{cm}$',
             'Placer $C$ au point commun des deux arcs, puis tracer $[AC]$ et $[BC]$'],
            [r'On trace d\'abord un côté : les arcs ont besoin de leurs centres $A$ et $B$.',
             r'$C$ est à ${{b}}\,\text{cm}$ de $A$ : il est sur l\'arc de centre $A$. Il est à'
             r' ${{c}}\,\text{cm}$ de $B$ : il est sur l\'arc de centre $B$. Donc $C$ est au'
             r' ' + 'point commun des deux arcs.'],
            'Les arcs de cercle ont pour centres les deux bouts d\'un côté déjà tracé.',
            [('a', '5..7'), ('b', '3..5'), ('c', '4..6')])],
    specs_ranger(0, ORDRE_M2, {'a': 6, 'b': 4, 'c': 5}),
    'Étapes à ranger : [AB], arc de centre A, arc de centre B, C au point commun (longueurs tirées)',
    delay=45))

ajouter('B-M3-methode-etapes-un-cote-deux-angles', modele(
    'Méthode : construire un triangle d\'un côté et deux angles', '6-173',
    [ranger('On veut construire le triangle $ABC$ tel que $AB={{a}}\\,\\text{cm}$,'
            ' $' + ang('BAC') + '={{x}}^\\circ$ et $' + ang('ABC') + '={{y}}^\\circ$. Range les'
            ' étapes dans l\'ordre.',
            ['Tracer le segment $[AB]$ de ${{a}}\\,\\text{cm}$',
             'Au rapporteur, tracer en $A$ une demi-droite qui fait ${{x}}^\\circ$ avec $[AB]$',
             'Au rapporteur, tracer en $B$ une demi-droite qui fait ${{y}}^\\circ$ avec $[BA]$',
             'Placer $C$ au point commun des deux demi-droites'],
            [r'On trace d\'abord le côté connu : les angles se construisent à ses deux bouts.',
             r'$C$ est sur les deux demi-droites, donc à leur $' + P(r'\text{point commun}') + '$.'],
            'Les angles donnés ont leur sommet en $A$ et en $B$ : que faut-il tracer avant ?',
            [('a', '5..7'), ('x', '30..60'), ('y', '40..70')])],
    specs_ranger(0, ORDRE_M3, {'a': 6, 'x': 40, 'y': 60}),
    'Étapes à ranger : [AB], angle en A, angle en B, C au point commun (mesures tirées)', delay=45))


# =============================================================================================
# C. Trois longueurs, un triangle ? · Cours et Méthodes (6-173)
# =============================================================================================

ajouter('C-C3-vrai-faux-trois-longueurs', modele(
    'Vrai ou faux : trois longueurs, un triangle ?', '6-173',
    [vrai_faux('Avec trois longueurs, on peut toujours construire un triangle.', False,
               [r'Avec $3\,\text{cm}$, $4\,\text{cm}$ et $8\,\text{cm}$, on trace le côté de'
                r' $8\,\text{cm}$ : les arcs de rayons $3\,\text{cm}$ et $4\,\text{cm}$ ne se'
                r' rejoignent pas.',
                r'Il n\'y a pas de point commun, donc **pas de triangle**.'],
               'Essaie avec un très long côté et deux petits.'),
     vrai_faux('On trace un segment de ${{c}}\\,\\text{cm}$. Les arcs de cercle de rayons'
               ' ${{a}}\\,\\text{cm}$ et ${{b}}\\,\\text{cm}$, centrés à ses deux bouts, ne se'
               ' coupent pas.', True,
               [r'Les deux rayons réunis font ${{a}}+{{b}}={{eval:a+b}}\,\text{cm}$, moins que'
                r' ${{c}}\,\text{cm}$ : les arcs ne se rejoignent pas.',
                r'On ne peut pas construire de triangle de côtés ${{a}}\,\text{cm}$,'
                r' ${{b}}\,\text{cm}$ et ${{c}}\,\text{cm}$.'],
               'Compare la longueur du segment aux deux rayons mis bout à bout.',
               [('a', '2..4'), ('b', '3..5'), ('d', '1..3'), ('c', 'eval:a+b+d')]),
     vrai_faux('Si le plus long des trois côtés est plus court que les deux autres réunis, les deux'
               ' arcs de cercle se coupent et le triangle existe.', True,
               [r'Les deux autres côtés, mis bout à bout, dépassent le plus long : les arcs se'
                r' rejoignent au-dessus du côté tracé.',
                r'Leur point commun est le troisième sommet : le triangle existe.'],
               'Pense aux deux arcs centrés aux bouts du plus long côté.')],
    specs_vf(0, False) + specs_vf(1, True, {'a': 3, 'b': 4, 'd': 1}) + specs_vf(2, True),
    'Vrai ou faux : trois longueurs ne donnent pas toujours un triangle, arcs qui ne se coupent pas'
    ' (longueurs tirées), le plus long plus court que les deux autres réunis', cours=True))

ajouter('C-M4-methode-trois-longueurs-un-triangle', modele(
    'Méthode : trois longueurs donnent-elles un triangle ?', '6-173',
    [choix('Peut-on construire un triangle de côtés ${{a}}\\,\\text{cm}$, ${{b}}\\,\\text{cm}$ et'
           ' ${{c}}\\,\\text{cm}$ ? Pour le savoir sans le construire, que faire ?',
           'Comparer la plus grande longueur à la somme des deux autres',
           ['Comparer les deux plus petites longueurs entre elles', 'Ajouter les trois longueurs',
            'Regarder si une des longueurs dépasse $10\\,\\text{cm}$'],
           [r'On trace le plus long côté ; les deux arcs, de rayons les deux autres longueurs, ne se'
            r' rejoignent que si ces deux longueurs **réunies** dépassent la plus grande.',
            r'Ici : ${{a}}+{{b}}={{eval:a+b}}$, à comparer à ${{c}}$. Le total des trois, ou la'
            r' comparaison des deux petites, ne disent rien des arcs.'],
           'Imagine le plus long côté tracé, et les deux arcs à ses bouts.',
           [('a', '3..6'), ('b', '4..7'), ('c', '8..12')])],
    specs_choix(0, 'plus grande contre somme des deux autres',
                ['deux petites entre elles', 'somme des trois', 'plus de 10 cm'],
                {'a': 4, 'b': 5, 'c': 10}),
    'Choix de la démarche : comparer la plus grande longueur à la somme des deux autres (longueurs'
    ' tirées ; pièges : les deux petites, la somme des trois, 10 cm)', delay=45))


# =============================================================================================
# D. Somme des angles d'un triangle · Cours et Méthodes (6-175, 6-176)
# =============================================================================================

VERSO_C4 = [
    r'Dans **tout** triangle, la somme des mesures des trois angles est $' + P(r'180^\circ') + '$ :'
    r' $' + ang('A') + '+' + ang('B') + '+' + ang('C') + r'=180^\circ$, quelle que soit la taille du'
    r' triangle.',
    r'Exemple : $50^\circ+60^\circ+70^\circ=180^\circ$. Mis bout à bout, les trois angles forment un'
    r' angle plat.',
    r'Conséquence : un triangle a **au plus un** angle droit ou obtus ; ses deux autres angles sont'
    r' aigus.']
ajouter('D-C4-cours-carte-somme-des-angles', modele(
    'Cours : la somme des angles d\'un triangle', '6-175',
    [carte_v('Que vaut la somme des mesures des trois angles d\'un triangle ?'
             + fig_triangle_angles(50, 60, ('50°', '60°', '70°'),
                                   'Un triangle ABC : l\'angle en A mesure 50 degrés, l\'angle en B'
                                   ' 60 degrés, l\'angle en C 70 degrés.'), VERSO_C4,
             'Ajoute les trois mesures de la figure.')],
    [], 'Carte de cours : la somme des angles d\'un triangle vaut 180 degrés, exemple, au plus un'
    ' angle droit ou obtus', cours=True, carte=True))

ajouter('D-C5-vrai-faux-somme-des-angles', modele(
    'Vrai ou faux : la somme des angles d\'un triangle', '6-175',
    [vrai_faux('Plus un triangle est grand, plus la somme des mesures de ses angles est grande.',
               False,
               [r'La somme des angles vaut $180^\circ$ dans **tout** triangle, petit ou grand.',
                r'Agrandir un triangle allonge ses côtés, mais ne change pas ses angles.'],
               'La règle des $180^\\circ$ parle-t-elle de la taille du triangle ?'),
     vrai_faux('Un triangle peut avoir deux angles obtus.', False,
               [r'Deux angles obtus mesurent chacun plus de $90^\circ$ : ensemble, plus de'
                r' $180^\circ$.',
                r'Or les **trois** angles d\'un triangle font $180^\circ$ en tout : c\'est'
                r' impossible.'],
               'Ajoute deux angles de plus de $90^\\circ$.'),
     vrai_faux('Un triangle peut avoir trois angles aigus.', True,
               [r'Par exemple $50^\circ$, $60^\circ$ et $70^\circ$ : chacun est aigu, et leur somme'
                r' est bien $180^\circ$.',
                r'Un triangle équilatéral a trois angles de $60^\circ$ : ils sont aigus.'],
               'Cherche trois angles de moins de $90^\\circ$ dont la somme fait $180^\\circ$.')],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : la somme ne dépend pas de la taille, pas deux angles obtus, trois angles aigus'
    ' possibles', cours=True))

ajouter('D-M5-methode-troisieme-angle', modele(
    'Méthode : trouver le troisième angle d\'un triangle', '6-176',
    [choix('Sur une figure à main levée, dans le triangle $ABC$, $' + ang('ABC') + '={{b}}^\\circ$'
           ' et $' + ang('ACB') + '={{c}}^\\circ$. Comment trouver $' + ang('BAC') + '$ ?',
           'Calculer $180^\\circ-({{b}}^\\circ+{{c}}^\\circ)$',
           ['Calculer ${{b}}^\\circ+{{c}}^\\circ$', 'Calculer $180^\\circ-{{b}}^\\circ$',
            'Le mesurer au rapporteur sur la figure'],
           [r'Les trois angles font $180^\circ$ : on retire de $180^\circ$ les **deux** angles'
            r' connus, $' + ang('BAC') + '=' + P(r'180^\circ-({{b}}^\circ+{{c}}^\circ)') + '$.',
            r'$180^\circ-{{b}}^\circ$ oublie l\'angle en $C$. Une figure à main levée n\'est pas en'
            r' vraie grandeur : le rapporteur n\'y donne rien d\'exact.'],
           'Que vaut la somme des trois angles ?',
           [('b', '30..70'), ('c', '30..70')])],
    specs_choix(0, '180 − (b + c)', ['b + c', '180 − b', 'rapporteur'], {'b': 50, 'c': 60}),
    'Choix de la démarche : le troisième angle, 180 − (b + c) (mesures tirées ; pièges : b + c,'
    ' 180 − b, le rapporteur)', delay=45))

ajouter('D-M6-methode-trois-mesures-un-triangle', modele(
    'Méthode : trois mesures, un triangle ?', '6-175',
    [choix('Un triangle peut-il avoir des angles de ${{a}}^\\circ$, ${{b}}^\\circ$ et'
           ' ${{c}}^\\circ$ ? Que faire pour le savoir ?',
           'Ajouter les trois mesures et comparer la somme à $180^\\circ$',
           ['Vérifier que chaque mesure est plus petite que $90^\\circ$',
            'Vérifier que chaque mesure est plus petite que $180^\\circ$',
            'Tracer le triangle et mesurer ses angles'],
           [r'Les trois angles d\'un triangle font **exactement** $180^\circ$ : on ajoute les trois'
            r' mesures et on compare à $' + P(r'180^\circ') + '$.',
            r'Un triangle peut avoir un angle obtus, et trois angles de moins de $180^\circ$ ne font'
            r' pas toujours $180^\circ$. Un tracé n\'est pas assez précis pour trancher.'],
           'Que sait-on de la somme des angles d\'un triangle ?',
           [('a', '30..80'), ('b', '30..70'), ('d', '0..2'), ('c', 'eval:180-a-b+5*d')])],
    specs_choix(0, 'ajouter et comparer à 180', ['chaque angle < 90', 'chaque angle < 180',
                                                 'tracer et mesurer'],
                {'a': 50, 'b': 60, 'd': 1}),
    'Choix de la démarche : ajouter les trois mesures et comparer à 180 (mesures tirées ; pièges :'
    ' chacune < 90, chacune < 180, tracer et mesurer)', delay=45))


# =============================================================================================
# E. Angles des triangles particuliers · Cours et Méthodes (6-174)
# =============================================================================================

VERSO_C6 = [
    r'Triangle **isocèle** en $A$ : ses deux angles **à la base** sont égaux, $' + ang('ABC') + '='
    + ang('ACB') + r'$. Et un triangle qui a deux angles égaux est isocèle.',
    r'Triangle **équilatéral** : ses trois angles mesurent $' + P(r'60^\circ') + r'$ ($180\div3$).',
    r'Triangle **rectangle** : ses deux angles aigus font $' + P(r'90^\circ') + r'$ à eux deux.'
    r' Rectangle **et** isocèle : $45^\circ$ et $45^\circ$.']
ajouter('E-C6-cours-carte-triangles-particuliers', modele(
    'Cours : les angles des triangles particuliers', '6-174',
    [carte_v('Que sait-on des angles d\'un triangle isocèle ? D\'un triangle équilatéral ? D\'un'
             ' triangle rectangle ?' + fig_c6(), VERSO_C6,
             'Utilise les codes et la somme des angles, $180^\\circ$.')],
    [], 'Carte de cours : isocèle, angles à la base égaux (et réciproque) ; équilatéral, 60 degrés ;'
    ' rectangle, angles aigus de somme 90 ; rectangle isocèle, 45', cours=True, carte=True))

ajouter('E-C7-vrai-faux-triangles-particuliers', modele(
    'Vrai ou faux : les angles des triangles particuliers', '6-174',
    [vrai_faux('Le triangle $ABC$ est isocèle en ${{if:k==0|A|{{if:k==1|B|C}}}}$. Alors les angles'
               ' $\\widehat{ {{if:k==0|ABC|{{if:k==1|BAC|CAB}}}} }$ et'
               ' $\\widehat{ {{if:k==0|ACB|{{if:k==1|BCA|CBA}}}} }$ ont la même mesure.', True,
               [r'Dans un triangle isocèle, les deux angles **à la base** sont égaux : ce sont les'
                r' angles des deux autres sommets que ${{if:k==0|A|{{if:k==1|B|C}}}}$.'],
               'Quels sont les angles à la base d\'un triangle isocèle ?',
               [('k', '0..2')]),
     vrai_faux('Un triangle équilatéral peut avoir un angle droit.', False,
               [r'Les trois angles d\'un triangle équilatéral sont égaux : $180^\circ\div3=60^\circ$'
                r' chacun.',
                r'Aucun ne mesure $90^\circ$.'],
               'Combien mesure chaque angle d\'un triangle équilatéral ?'),
     vrai_faux('Dans un triangle isocèle en $A$, $' + ang('BAC') + '=' + ang('ABC') + '$.', False,
               [r'Ce sont les angles **à la base**, en $B$ et en $C$, qui sont égaux :'
                r' $' + ang('ABC') + '=' + ang('ACB') + '$.',
                r'L\'angle au sommet $' + ang('BAC') + r'$ n\'est en général pas égal aux deux'
                r' autres.'],
               'Où sont les angles égaux d\'un triangle isocèle en $A$ ?')],
    specs_vf(0, True, {'k': 1}) + specs_vf(1, False) + specs_vf(2, False),
    'Vrai ou faux : angles à la base d\'un isocèle (sommet tiré), pas d\'angle droit dans un'
    ' équilatéral, l\'angle au sommet n\'est pas un angle à la base', cours=True))

ajouter('E-M7-methode-angles-triangle-isocele', modele(
    'Méthode : les angles d\'un triangle isocèle', '6-174',
    [choix('Le triangle $ABC$ est isocèle en $A$ et $' + ang('BAC') + '={{a}}^\\circ$. Comment'
           ' trouver $' + ang('ABC') + '$ ?',
           'Calculer $(180^\\circ-{{a}}^\\circ)\\div2$',
           ['Calculer $180^\\circ-{{a}}^\\circ$', 'Calculer ${{a}}^\\circ\\div2$',
            'Calculer $180^\\circ-2\\times{{a}}^\\circ$'],
           [r'Les deux angles à la base, en $B$ et en $C$, sont égaux. Ensemble, ils font'
            r' $180^\circ-{{a}}^\circ$.',
            r'Chacun en est la moitié : $' + ang('ABC') + '=' + P(r'(180^\circ-{{a}}^\circ)\div2')
            + r'$. $180^\circ-{{a}}^\circ$ compte les deux angles à la fois.'],
           'Les deux angles à la base sont égaux : que font-ils ensemble ?',
           [('a', '20..100')], ['a!=60', 'a!=90']),
     choix('Le triangle $ABC$ est isocèle en $A$ et $' + ang('ABC') + '={{b}}^\\circ$. Comment'
           ' trouver $' + ang('BAC') + '$ ?',
           'Calculer $180^\\circ-2\\times{{b}}^\\circ$',
           ['Calculer $180^\\circ-{{b}}^\\circ$', 'Calculer $(180^\\circ-{{b}}^\\circ)\\div2$',
            'Rien : $' + ang('BAC') + '={{b}}^\\circ$'],
           [r'L\'angle en $C$ est égal à l\'angle en $B$ : ${{b}}^\circ$ lui aussi.',
            r'On retire les **deux** angles à la base : $' + ang('BAC') + '='
            + P(r'180^\circ-2\times{{b}}^\circ') + r'$. L\'angle au sommet n\'est pas un angle à la'
            r' base.'],
           'Combien mesure l\'angle en $C$ ?',
           [('b', '30..80')], ['b!=60'])],
    specs_choix(0, '(180 − a) ÷ 2', ['180 − a', 'a ÷ 2', '180 − 2a'], {'a': 40})
    + specs_choix(1, '180 − 2b', ['180 − b', '(180 − b) ÷ 2', 'b recopié'], {'b': 50}),
    'Choix de la démarche dans un triangle isocèle : angle au sommet connu, (180 − a) ÷ 2 ; angle à'
    ' la base connu, 180 − 2b (mesures tirées)', delay=45))

ajouter('E-M8-methode-angles-aigus-triangle-rectangle', modele(
    'Méthode : les angles aigus d\'un triangle rectangle', '6-174',
    [choix('Le triangle $ABC$ est rectangle en $A$ et $' + ang('ABC') + '={{b}}^\\circ$. Comment'
           ' trouver $' + ang('ACB') + '$ ?',
           'Calculer $90^\\circ-{{b}}^\\circ$',
           ['Calculer $180^\\circ-{{b}}^\\circ$', 'Calculer $90^\\circ+{{b}}^\\circ$',
            'Rien : $' + ang('ACB') + '={{b}}^\\circ$'],
           [r'L\'angle droit fait $90^\circ$ : les deux angles aigus font $180^\circ-90^\circ=90^\circ$'
            r' à eux deux.',
            r'Donc $' + ang('ACB') + '=' + P(r'90^\circ-{{b}}^\circ') + r'$. $180^\circ-{{b}}^\circ$'
            r' oublie l\'angle droit.'],
           'Que font, ensemble, les deux angles aigus d\'un triangle rectangle ?',
           [('b', '20..70')], ['b!=45'])],
    specs_choix(0, '90 − b', ['180 − b', '90 + b', 'b recopié'], {'b': 35}),
    'Choix de la démarche dans un triangle rectangle : l\'autre angle aigu, 90 − b (mesure tirée ;'
    ' pièges : 180 − b, 90 + b, b)', delay=45))


# =============================================================================================
# F. Problèmes d'angles · Méthodes et Problèmes (6-176, 6-174)
# =============================================================================================

ajouter('F-M9-methode-calculer-avant-de-construire', modele(
    'Méthode : calculer un angle avant de construire', '6-176',
    [choix('On veut construire le triangle $ABC$ tel que $AB={{l}}\\,\\text{cm}$,'
           ' $' + ang('BAC') + '={{a}}^\\circ$ et $' + ang('ACB') + '={{c}}^\\circ$. Par quoi'
           ' commencer ?',
           'Calculer $' + ang('ABC') + '$ avec la somme des angles',
           ['Tracer en $A$ un angle de ${{c}}^\\circ$', 'Tracer en $B$ un angle de ${{c}}^\\circ$',
            'Rien : on ne peut pas construire ce triangle'],
           [r'Pour construire à partir de $[AB]$, il faut les angles **en $A$ et en $B$**. L\'angle'
            r' en $C$ n\'est pas au bout de $[AB]$.',
            r'On le calcule : $' + ang('ABC') + r'=180^\circ-{{a}}^\circ-{{c}}^\circ='
            + P(r'{{eval:180-a-c}}^\circ') + r'$, puis on construit comme avec un côté et deux'
            r' angles.'],
           'Pour construire à partir de $[AB]$, de quels angles a-t-on besoin ?',
           [('l', '5..7'), ('a', '30..70'), ('c', '40..80')])],
    specs_choix(0, 'calculer l\'angle en B', ['angle de c en A', 'angle de c en B', 'impossible'],
                {'l': 6, 'a': 50, 'c': 70}),
    'Choix de la démarche : avant de construire, calculer l\'angle en B avec la somme des angles'
    ' (mesures tirées ; pièges : tracer c en A, en B, impossible)', delay=45))

# P1 — toit : angle au sommet s = 2k (100 à 130, sauf 120), angle à la base 90 − k.
T_PAS_PARTAGE = ('Tu as retiré l\'angle au sommet de $180^\\circ$ : il reste les **deux** angles à la'
                 ' base ensemble. Partage-les en deux.')
T_MOITIE = ('Tu as pris la moitié de l\'angle au sommet. Ce sont les deux angles à la base qui sont'
            ' égaux : ils se partagent ce qui reste de $180^\\circ$.')
T_RECOPIE = ('Tu as recopié l\'angle au sommet. L\'angle avec le plancher est un angle à la base du'
             ' triangle.')
FIG_TOIT = fig('-1 ; 9 ; -1 ; 4.4',
               'Le pignon d\'une cabane : un triangle ABC isocèle en A, A en haut du toit, [BC] le'
               ' plancher ; AB et AC codés égaux. La figure n\'est pas en vraie grandeur.',
               ['B = point(0, 0, etiquette="bas-gauche")', 'C = point(8, 0, etiquette="bas-droite")',
                'A = point(4, 2.8, etiquette="haut")',
                'polygone(A, B, C, couleur="noir", epaisseur=2)',
                'marque_segment(A, B)', 'marque_segment(A, C)',
                'angle(B, A, C, arcRadiusPx=24)', 'angle(C, B, A, arcRadiusPx=34)'])
ajouter('F-P1-probleme-toit-de-la-cabane', modele(
    'Problème : le toit de la cabane', '6-176',
    [saisies('Le pignon d\'une cabane est un triangle $ABC$ isocèle en $A$ : $A$ est le haut du toit'
             ' et $[BC]$ le plancher. L\'angle au sommet $' + ang('BAC') + '$ mesure'
             ' ${{eval:2*k}}^\\circ$.' + FIG_TOIT
             + '\n\nLe toit fait avec le plancher l\'angle $' + ang('ABC') + '$, qui mesure'
             ' $?^\\circ$.',
             [('{{eval:90-k}}', [E('{{eval:180-2*k}}', T_PAS_PARTAGE, '180 − s'),
                                 E('{{k}}', T_MOITIE, 's ÷ 2'),
                                 E('{{eval:2*k}}', T_RECOPIE, 's recopié')])],
             [r'Le triangle est isocèle en $A$ : ses angles à la base sont égaux,'
              r' $' + ang('ABC') + '=' + ang('ACB') + '$.',
              r'Ensemble, ils font $180^\circ-{{eval:2*k}}^\circ={{eval:180-2*k}}^\circ$.',
              r'Donc $' + ang('ABC') + r'={{eval:180-2*k}}^\circ\div2=' + P(r'{{eval:90-k}}^\circ')
              + '$.'],
             'Quels angles du triangle sont égaux ? Que font-ils ensemble ?',
             [('k', '50..65')], ['k!=60'])],
    specs_cases(0, {'k': 55}, [35], [[(70, T_PAS_PARTAGE), (55, T_MOITIE), (110, T_RECOPIE)]]),
    'Problème : pignon isocèle, angle au sommet tiré (100 à 130, pair, sauf 120), angle à la base'
    ' (180 − s) ÷ 2 (erreurs prévues : 180 − s, s ÷ 2, s recopié)', delay=90))

# P2 — deux triangles côte à côte : A, B, C alignés, D au-dessus. Â = a, ADB = d, Ĉ = c.
D1_A = ('Tu n\'as retiré que l\'angle en $A$ : dans le triangle $ABD$, retire aussi l\'angle en'
        ' $D$.')
D1_D = ('Tu n\'as retiré que l\'angle en $D$ : dans le triangle $ABD$, retire aussi l\'angle en'
        ' $A$.')
D1_SOMME = ('Tu as ajouté les deux angles connus. L\'angle cherché est ce qu\'il reste de'
            ' $180^\\circ$ quand on les retire.')
D2_RECOPIE = ('Tu as recopié l\'angle $\\widehat{ABD}$. Les points $A$, $B$, $C$ sont alignés :'
              ' $\\widehat{ABD}$ et $\\widehat{DBC}$ forment un angle plat.')
D2_PLEIN = ('Tu as retiré $\\widehat{ABD}$ de $360^\\circ$ : les deux angles forment un angle'
            ' **plat**, de $180^\\circ$.')
D2_A = ('Tu as retiré l\'angle en $A$ de $180^\\circ$. C\'est $\\widehat{ABD}$, l\'angle voisin en'
        ' $B$, qui forme un angle plat avec $\\widehat{DBC}$.')
D3_C = ('Tu n\'as retiré que l\'angle en $C$ : dans le triangle $BCD$, retire aussi l\'angle en'
        ' $B$, $\\widehat{DBC}$.')
D3_SANS_C = ('Tu as oublié l\'angle en $C$ : dans le triangle $BCD$, retire les deux angles en $B$'
             ' et en $C$.')
D3_ABD = ('Tu as pris $\\widehat{ABD}$ pour l\'angle en $B$ du triangle $BCD$ : cet angle est'
          ' $\\widehat{DBC}$.')
FIG_DEUX = fig('-1 ; 11 ; -1 ; 5',
               'Trois points A, B, C alignés et un point D au-dessus de B : les triangles ABD et BCD'
               ' côte à côte. Les angles connus sont marqués en A, en D (angle ADB) et en C. La'
               ' figure n\'est pas en vraie grandeur.',
               ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(5, 0, etiquette="bas")',
                'C = point(10, 0, etiquette="bas-droite")', 'D = point(4, 4, etiquette="haut")',
                'segment(A, C, couleur="noir", epaisseur=2)', 'segment(A, D, couleur="noir", epaisseur=2)',
                'segment(D, B, couleur="noir", epaisseur=2)', 'segment(D, C, couleur="noir", epaisseur=2)',
                'angle(B, A, D, arcRadiusPx=30)', 'angle(A, D, B, arcRadiusPx=26)',
                'angle(D, C, A, arcRadiusPx=30)',
                'TA = point(1.4, 0.55, visible=faux)', 'texte(TA, "{{a}}°")',
                'TD = point(3.75, 2.9, visible=faux)', 'texte(TD, "{{d}}°")',
                'TC = point(8.6, 0.4, visible=faux)', 'texte(TC, "{{c}}°")'])
ajouter('F-P2-probleme-deux-triangles-cote-a-cote', modele(
    'Problème : deux triangles côte à côte', '6-176',
    [saisies('Les points $A$, $B$ et $C$ sont alignés. Dans le triangle $ABD$,'
             ' $' + ang('BAD') + '={{a}}^\\circ$ et $' + ang('ADB') + '={{d}}^\\circ$. Dans le'
             ' triangle $BCD$, $' + ang('BCD') + '={{c}}^\\circ$.' + FIG_DEUX
             + '\n\n$' + ang('ABD') + '$ mesure $?^\\circ$.\n\n'
             '$' + ang('DBC') + '$ mesure $?^\\circ$.\n\n'
             '$' + ang('BDC') + '$ mesure $?^\\circ$.',
             [('{{eval:180-a-d}}', [E('{{eval:180-a}}', D1_A, '180 − a'),
                                    E('{{eval:180-d}}', D1_D, '180 − d'),
                                    E('{{eval:a+d}}', D1_SOMME, 'a + d')]),
              ('{{eval:a+d}}', [E('{{eval:180-a-d}}', D2_RECOPIE, 'ABD recopié'),
                                E('{{eval:180+a+d}}', D2_PLEIN, '360 − ABD'),
                                E('{{eval:180-a}}', D2_A, '180 − a')]),
              ('{{eval:180-a-d-c}}', [E('{{eval:180-c}}', D3_C, '180 − c'),
                                      E('{{eval:180-a-d}}', D3_SANS_C, '180 − DBC'),
                                      E('{{eval:a+d-c}}', D3_ABD, '180 − c − ABD')])],
             [r'**Dans le triangle $ABD$** : $' + ang('ABD') + r'=180^\circ-{{a}}^\circ-{{d}}^\circ='
              + P(r'{{eval:180-a-d}}^\circ') + '$.',
              r'**L\'angle plat** : $A$, $B$, $C$ sont alignés, donc $' + ang('ABD') + '+'
              + ang('DBC') + r'=180^\circ$ et $' + ang('DBC') + r'=180^\circ-{{eval:180-a-d}}^\circ='
              + P(r'{{eval:a+d}}^\circ') + '$.',
              r'**Dans le triangle $BCD$** : $' + ang('BDC') + r'=180^\circ-{{eval:a+d}}^\circ'
              r'-{{c}}^\circ=' + P(r'{{eval:180-a-d-c}}^\circ') + '$.'],
             'Commence par le triangle $ABD$, dont tu connais deux angles. Puis regarde l\'angle plat'
             ' en $B$.',
             [('a', '30..60'), ('d', '40..80'), ('c', '30..60')],
             ['a!=d', 'a+d!=90', '2*a+d!=180', 'a+2*d!=180', '2*(a+d)!=180+c', 'a+d+c<170'])],
    specs_cases(0, {'a': 40, 'd': 60, 'c': 45}, [80, 100, 35],
                [[(140, D1_A), (120, D1_D), (100, D1_SOMME)],
                 [(80, D2_RECOPIE), (280, D2_PLEIN), (140, D2_A)],
                 [(135, D3_C), (80, D3_SANS_C), (55, D3_ABD)]]),
    'Problème : deux triangles côte à côte, A, B, C alignés ; ABD par la somme, DBC par l\'angle'
    ' plat, BDC par la somme (mesures tirées ; 3 erreurs prévues par case)', delay=150))

# P3 — la maison : carré ABCD ([AB] au sol), toit DCE au-dessus de [DC].
M1_DROIT = 'Le toit n\'a pas d\'angle droit : c\'est un triangle équilatéral.'
M1_120 = ('Tu as pris $180^\\circ-60^\\circ$. Dans un triangle équilatéral, chaque angle mesure'
          ' $180^\\circ\\div3$.')
M1_180 = '$180^\\circ$ est la somme des trois angles du toit, pas un seul angle.'
M2_CARRE = ('Tu n\'as compté que l\'angle du carré. L\'angle entre le mur et le toit est fait de'
            ' l\'angle du carré **et** de l\'angle du toit.')
M2_TOIT_EQ = ('Tu n\'as compté que l\'angle du toit. Il faut lui ajouter l\'angle droit du carré.')
M2_120 = ('Tu as pris $180^\\circ-60^\\circ$. Les deux angles, celui du carré et celui du toit, se'
          ' mettent bout à bout : on les ajoute.')
R1_DROIT = ('$90^\\circ$ est l\'angle au sommet $E$. Les deux angles à la base du toit se partagent'
            ' ce qui reste de $180^\\circ$.')
R1_EQ = ('Le toit n\'est pas équilatéral : il est rectangle et isocèle en $E$.')
R2_TOIT = ('Tu n\'as compté que l\'angle du toit. Il faut lui ajouter l\'angle droit du carré.')
R2_EQ = ('Tu as pris un toit équilatéral ($90^\\circ+60^\\circ$). Ici, l\'angle à la base du toit'
         ' mesure $45^\\circ$.')
FIG_MAISON = [
    fig('-1 ; 7 ; -1 ; 10.5',
        'La façade d\'une maison : un carré ABCD, [AB] au sol, surmonté d\'un toit DCE, triangle'
        ' équilatéral ; les angles droits du carré sont codés, les côtés du toit codés égaux.',
        ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(6, 0, etiquette="bas-droite")',
         'C = point(6, 6, etiquette="droite")', 'D = point(0, 6, etiquette="gauche")',
         f'E = point(3, {round(6 + 3 * math.sqrt(3), 2)}, etiquette="haut")',
         'polygone(A, B, C, D, couleur="noir", epaisseur=2)',
         'polygone(D, C, E, couleur="noir", epaisseur=2)',
         'angle(B, A, D, marque="carre")', 'angle(C, B, A, marque="carre")',
         'angle(D, C, B, marque="carre")', 'angle(A, D, C, marque="carre")',
         'marque_segment(D, C)', 'marque_segment(C, E)', 'marque_segment(E, D)']),
    fig('-1 ; 7 ; -1 ; 9.6',
        'La façade d\'une maison : un carré ABCD, [AB] au sol, surmonté d\'un toit DCE, triangle'
        ' rectangle et isocèle en E ; angles droits codés, ED et EC codés égaux.',
        ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(6, 0, etiquette="bas-droite")',
         'C = point(6, 6, etiquette="droite")', 'D = point(0, 6, etiquette="gauche")',
         'E = point(3, 9, etiquette="haut")',
         'polygone(A, B, C, D, couleur="noir", epaisseur=2)',
         'polygone(D, C, E, couleur="noir", epaisseur=2)',
         'angle(B, A, D, marque="carre")', 'angle(C, B, A, marque="carre")',
         'angle(D, C, B, marque="carre")', 'angle(A, D, C, marque="carre")',
         'angle(D, E, C, marque="carre")',
         'marque_segment(E, D)', 'marque_segment(E, C)'])]
ajouter('F-P3-probleme-la-maison', modele(
    'Problème : la maison, un carré et un triangle', '6-176',
    [saisies('La façade d\'une maison est un carré $ABCD$, posé sur $[AB]$, surmonté d\'un toit $DCE$'
             ' en forme de **triangle équilatéral**.' + FIG_MAISON[0]
             + '\n\nL\'angle $' + ang('DEC') + '$, en haut du toit, mesure $?^\\circ$.\n\n'
             'L\'angle $' + ang('ADE') + '$, entre le mur $[AD]$ et le toit, mesure $?^\\circ$.',
             [('60', [E('90', M1_DROIT, '90'), E('120', M1_120, '180 − 60'),
                      E('180', M1_180, '180')]),
              ('150', [E('90', M2_CARRE, 'angle du carré seul'),
                       E('60', M2_TOIT_EQ, 'angle du toit seul'),
                       E('120', M2_120, '180 − 60')])],
             [r'Le toit est **équilatéral** : ses trois angles sont égaux, $180^\circ\div3='
              + P(r'60^\circ') + '$.',
              r'En $D$, l\'angle du carré $' + ang('ADC') + r'=90^\circ$ et l\'angle du toit $'
              + ang('CDE') + r'=60^\circ$ sont côte à côte : $' + ang('ADE') + r'=90^\circ+60^\circ='
              + P(r'150^\circ') + '$.'],
             'Que sait-on des angles d\'un triangle équilatéral ? Et des angles d\'un carré ?'),
     saisies('La façade d\'une maison est un carré $ABCD$, posé sur $[AB]$, surmonté d\'un toit $DCE$'
             ' en forme de **triangle rectangle et isocèle en $E$**.' + FIG_MAISON[1]
             + '\n\nL\'angle $' + ang('EDC') + '$, à la base du toit, mesure $?^\\circ$.\n\n'
             'L\'angle $' + ang('ADE') + '$, entre le mur $[AD]$ et le toit, mesure $?^\\circ$.',
             [('45', [E('90', R1_DROIT, '90'), E('60', R1_EQ, 'comme un équilatéral')]),
              ('135', [E('90', M2_CARRE, 'angle du carré seul'),
                       E('45', R2_TOIT, 'angle du toit seul'),
                       E('150', R2_EQ, 'comme un équilatéral')])],
             [r'Le toit est rectangle en $E$ : ses deux autres angles font $90^\circ$ à eux deux. Il'
              r' est isocèle : ils sont égaux, $90^\circ\div2=' + P(r'45^\circ') + '$.',
              r'En $D$, l\'angle du carré et l\'angle du toit sont côte à côte : $' + ang('ADE')
              + r'=90^\circ+45^\circ=' + P(r'135^\circ') + '$.'],
             'Que sait-on des angles aigus d\'un triangle rectangle isocèle ? Et des angles d\'un'
             ' carré ?')],
    specs_cases(0, {}, [60, 150], [[(90, M1_DROIT), (120, M1_120), (180, M1_180)],
                                   [(90, M2_CARRE), (60, M2_TOIT_EQ), (120, M2_120)]])
    + specs_cases(1, {}, [45, 135], [[(90, R1_DROIT), (60, R1_EQ)],
                                     [(90, M2_CARRE), (45, R2_TOIT), (150, R2_EQ)]]),
    'Problème : une maison, carré surmonté d\'un toit équilatéral ou rectangle isocèle ; angle du'
    ' toit, angle entre mur et toit (90 + 60, 90 + 45) ; erreurs prévues par case', delay=120))


# =============================================================================================
# G. Médiatrices et cercle circonscrit · Cours, Méthodes, Problèmes (6-177, 6-178, 6-207)
# =============================================================================================

VERSO_C8 = [
    r'Les **trois médiatrices** d\'un triangle se coupent en un même point $O$.',
    r'$O$ est sur la médiatrice de $[AB]$ : $OA=OB$. Il est sur celle de $[BC]$ : $OB=OC$. Donc'
    r' $' + P('OA=OB=OC') + '$.',
    r'Le cercle de centre $O$ qui passe par $A$ passe aussi par $B$ et $C$ : c\'est le **cercle'
    r' circonscrit** au triangle. $O$ peut être hors du triangle (triangle à angle obtus).']
ajouter('G-C8-cours-carte-cercle-circonscrit', modele(
    'Cours : le cercle circonscrit à un triangle', '6-178',
    [carte_v('Que sait-on des médiatrices d\'un triangle ? Qu\'est-ce que le cercle circonscrit à un'
             ' triangle ?' + fig_c8(), VERSO_C8,
             'Rappelle-toi : un point de la médiatrice d\'un segment est à égale distance de ses deux'
             ' extrémités.')],
    [], 'Carte de cours : les médiatrices sont concourantes en O, OA = OB = OC, le cercle'
    ' circonscrit, O peut être hors du triangle', cours=True, carte=True))

ajouter('G-M10-methode-etapes-cercle-circonscrit', modele(
    'Méthode : construire le cercle circonscrit', '6-207',
    [ranger('On veut construire le cercle circonscrit au triangle $ABC$. Range les étapes dans'
            ' l\'ordre.',
            ['Tracer la médiatrice du côté $[AB]$',
             'Tracer la médiatrice du côté $[BC]$',
             'Nommer $O$ le point d\'intersection des deux médiatrices',
             'Tracer le cercle de centre $O$ qui passe par $A$'],
            [r'Le centre du cercle est à la même distance des trois sommets : il est sur les'
             r' médiatrices. Deux suffisent pour le trouver.',
             r'On trace le cercle de centre $O$ et de rayon $OA$ : il passe aussi par $B$ et $C$.'],
            'On ne peut pas tracer le cercle sans connaître son centre.')],
    specs_ranger(0, ORDRE_M10),
    'Étapes à ranger : médiatrice de [AB], médiatrice de [BC], O à l\'intersection, cercle de centre'
    ' O passant par A', delay=45))

ajouter('G-M11-methode-combien-de-mediatrices', modele(
    'Méthode : combien de médiatrices tracer ?', '6-177',
    [choix('Pour trouver le centre du cercle circonscrit au triangle $ABC$, combien de médiatrices'
           ' faut-il tracer au moins ?',
           'Deux', ['Trois', 'Une seule', 'Aucune : le centre est le milieu d\'un côté'],
           [r'Deux médiatrices se coupent en un point $O$. Les trois médiatrices d\'un triangle se'
            r' coupent en un même point : la troisième passe aussi par $O$.',
            r'Il suffit donc de $' + P(r'\text{deux}') + r'$ médiatrices. Une seule ne donne pas un point ; le'
            r' milieu d\'un côté n\'est pas à la même distance du troisième sommet, sauf cas'
            r' particulier.'],
           'Combien de droites faut-il pour obtenir un point d\'intersection ?')],
    specs_choix(0, 'deux', ['trois', 'une', 'aucune']),
    'Choix : deux médiatrices suffisent, la troisième passe par leur point commun (pièges : trois,'
    ' une, le milieu d\'un côté)', delay=45))

FIG_TROIS = fig('-1 ; 10 ; -1 ; 8',
                'Trois points M, N et R, qui ne sont pas alignés : trois {{if:k==0|maisons|villages}}'
                ' vus de dessus.',
                ['M = point(1, 1.5, etiquette="bas-gauche")', 'N = point(8.5, 1, etiquette="bas-droite")',
                 'R = point(4, 7, etiquette="haut")',
                 'polygone(M, N, R, couleur="gris")'])
ajouter('G-P4-probleme-egale-distance-de-trois-maisons', modele(
    'Problème : à égale distance de trois maisons', '6-178',
    [choix('{{if:k==0|On veut creuser un puits à la même distance des trois maisons $M$, $N$ et $R$.'
           '|On veut placer une antenne à la même distance des trois villages $M$, $N$ et $R$.}}'
           + FIG_TROIS + '\n\nOù faut-il {{if:k==0|creuser le puits|placer l\'antenne}} ?',
           'Au point où se coupent les médiatrices du triangle $MNR$',
           ['Au milieu du plus long côté du triangle $MNR$',
            'Au point où se coupent les bissectrices des angles du triangle $MNR$',
            '{{if:k==0|Devant l\'une des trois maisons|Dans l\'un des trois villages}}'],
           [r'Un point à la même distance de $M$ et de $N$ est sur la **médiatrice** de $[MN]$. Il'
            r' doit aussi être sur celle de $[NR]$.',
            r'C\'est le $' + P(r'\text{point commun des médiatrices}') + r'$, centre du cercle'
            r' circonscrit à $MNR$. Le milieu d\'un côté est loin du troisième point ; les'
            r' bissectrices partagent des angles, pas des distances.'],
           'Où sont les points à la même distance de $M$ et de $N$ ?',
           [('k', '0..1')])],
    specs_choix(0, 'médiatrices', ['milieu du plus long côté', 'bissectrices', 'une maison'],
                {'k': 0})
    + specs_choix(0, 'médiatrices (villages)', ['milieu', 'bissectrices', 'un village'], {'k': 1}),
    'Problème : un puits ou une antenne à égale distance de trois points, au point commun des'
    ' médiatrices (pièges : milieu du plus long côté, bissectrices, l\'un des points)', delay=60))


# ---------------------------------------------------------------------------------------------
# Vérification des plages, sur tous les tirages
# ---------------------------------------------------------------------------------------------


def verifier_plages():
    n = 0
    # P1 : 4 valeurs distinctes
    for k in range(50, 66):
        if k == 60:
            continue
        vals = [90 - k, 180 - 2 * k, k, 2 * k]
        assert len(set(vals)) == 4, ('P1', k)
        n += 1
    # P2 : par case, réponse et erreurs distinctes, toutes positives
    for a in range(30, 61):
        for d in range(40, 81):
            for c in range(30, 61):
                if not (a != d and a + d != 90 and 2 * a + d != 180 and a + 2 * d != 180
                        and 2 * (a + d) != 180 + c and a + d + c < 170):
                    continue
                cases = [[180 - a - d, 180 - a, 180 - d, a + d],
                         [a + d, 180 - a - d, 180 + a + d, 180 - a],
                         [180 - a - d - c, 180 - c, 180 - a - d, a + d - c]]
                for i, cs in enumerate(cases):
                    assert len(set(cs)) == 4, ('P2', a, d, c, i, cs)
                    assert min(cs) > 0, ('P2 négatif', a, d, c, i)
                n += 1
    # C3 v2 : arcs qui ne se coupent pas
    for a in range(2, 5):
        for b in range(3, 6):
            for dd in range(1, 4):
                assert a + b < a + b + dd
                n += 1
    # M6 : d = 0 donne bien 180, les autres non ; c > 0
    for a in range(30, 81):
        for b in range(30, 71):
            for dd in range(3):
                c = 180 - a - b + 5 * dd
                assert c > 0, ('M6', a, b, dd)
                n += 1
    # M9 : l'angle en B est positif
    for a in range(30, 71):
        for c in range(40, 81):
            assert 180 - a - c > 0
            n += 1
    print('plages vérifiées :', n, 'tirages')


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


verifier_plages()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
