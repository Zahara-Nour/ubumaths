"""Écrit les 19 modèles neufs du chantier series-5e-symetrie (5e, « Faire un demi-tour : la symétrie
centrale ») dans scripts/questions/5e-series-symetrie/.

Phase 0 validée par David le 2026-12-19 : docs/wip/series-5e-symetrie-progress.md, section
« Lot des modèles : phase 0 », groupes A à E (C1 à C7, M1 à M6, A1 à A4, P1, P2).

Formes (comme le lot series-5e-relatifs) :
- Cours : cartes à retourner (C1, C3, C5, C6 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4, C7 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche (bonne proposition écrite en premier, index 0), ou étapes à
  ranger (M1 : ordre affiché relevé par scripts/questions/ranger-attendus.ts). Intention `method`.
- A1 à A4 : cases à saisie, erreurs prévues vérifiées par script sur TOUS les tirages (aucune n'égale la
  bonne réponse ; deux erreurs de même valeur ont le même message, garde `{{if}}` sinon).
- P1, P2 : choix. Pas d'intention.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.

Rangement : 5-054, 5-055 → « Géométrie > Symétrie centrale » ; 5-056 → « Grandeurs et mesures >
Angles » ; 5-057 → « Géométrie > Figures planes > perpendiculaires et parallèles ».

Usage : python3 docs/wip/questions/series-5e-symetrie.py scripts/questions/5e-series-symetrie
"""
import itertools
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_SC = 'Géométrie > Symétrie centrale'
N_ANG = 'Grandeurs et mesures > Angles'
N_PAR = 'Géométrie > Figures planes > perpendiculaires et parallèles'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-5e-relatifs)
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
           delay=30):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['5'], 'level': 1, 'delay': delay,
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
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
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


def tape(x):
    """Réponse tapée pour la valeur x : entier ou décimal avec un point."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    n = 0
    while (x * 10 ** n).denominator != 1:
        n += 1
        assert n < 4, x
    return f'{float(x):.{n}f}'


# ---------------------------------------------------------------------------------------------
# Cases à saisie : erreurs prévues vérifiées sur tous les tirages
# ---------------------------------------------------------------------------------------------
# Une erreur : dict(rep=gabarit de la réponse, msg=message (sans variable), label, val=valeur en Python,
# et au besoin garde=(condition Python, condition {{if}}), repli=indice d'une erreur de la case).

CONTROLES = []


def Err(rep, msg, label, val, garde=None, repli=None):
    e = {'rep': rep, 'msg': msg, 'label': label, 'val': val}
    if garde:
        e['garde'], e['repli'] = garde, repli
    return e


def effectif(erreurs, i, t):
    e = erreurs[i]
    if 'garde' in e and not e['garde'][0](t):
        return effectif(erreurs, e['repli'], t)
    return Fr(e['val'](t)), e['msg']


def gabarit(erreurs, i, champ):
    e = erreurs[i]
    if 'garde' in e:
        return ('{{if:' + e['garde'][1] + '|' + e[champ] + '|' + gabarit(erreurs, e['repli'], champ)
                + '}}')
    return e[champ]


def tirages_de(domaine, filtre):
    noms = [n for n, _ in domaine]
    out = []
    for valeurs in itertools.product(*[v for _, v in domaine]):
        t = dict(zip(noms, valeurs))
        if filtre(t):
            out.append(t)
    return out


def saisie(enonce, reponse, juste, erreurs, steps, hint, variables, domaine, filtre, conditions=None,
           decimal=False):
    """Une case : `domaine` = [(nom, valeurs)] des variables tirées (hors `eval`), `filtre` = les
    conditions en Python. Rend (variation, fonction de specs)."""
    tirs = tirages_de(domaine, filtre)
    CONTROLES.append((enonce[:50], tirs, juste, erreurs))
    blank = {'expectedAnswer': reponse,
             'expectedErrors': [{'answer': gabarit(erreurs, i, 'rep'), 'message': gabarit(erreurs, i, 'msg'),
                                 'label': erreurs[i]['label']} for i in range(len(erreurs))]}
    if decimal:
        blank['acceptDecimal'] = True
    v = tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': [blank],
                'correction': {'steps': steps}, 'hint': hint}, variables, conditions)

    def specs(vi, complet):
        """`complet(t)` : toutes les variables de la variation (eval compris) sous le tirage t."""
        t0 = tirs[len(tirs) // 2]
        out = [spec('Réponse juste : ' + tape(juste(t0)), vi, tape(juste(t0)), 'correct', complet(t0))]
        for i, e in enumerate(erreurs):
            t = next(x for x in tirs if 'garde' not in e or e['garde'][0](x))
            out.append(spec('Erreur prévue (%s) : %s' % (e['label'], tape(e['val'](t))), vi,
                            tape(e['val'](t)), 'incorrect', complet(t), e['msg']))
        return out
    return v, specs


def controler():
    n = 0
    for nom, tirs, juste, erreurs in CONTROLES:
        assert tirs, nom
        for t in tirs:
            j = Fr(juste(t))
            vus = {}
            for i in range(len(erreurs)):
                v, m = effectif(erreurs, i, t)
                assert v != j, (nom, t, i, v)
                assert vus.get(v, m) == m, (nom, t, i, v)
                vus[v] = m
            n += 1
    print('tirages vérifiés (cases à saisie) :', n)


def R(a, b):
    return range(a, b + 1)


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# ---------------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------------

FIG_MILIEU = '''

```figure
fenetre: 0 ; 10 ; 0 ; 6
description: Les points A, O et A' sont alignés, et O est le milieu du segment [AA'].
---
A = point(1, 1.5, etiquette="bas")
O = point(5, 3, etiquette="bas")
Ap = point(9, 4.5, etiquette="aucune")
texte(9.25, 4.9, "A'")
segment(A, Ap)
marque_segment(A, O)
marque_segment(O, Ap)
```'''

FIG_TRIANGLES = '''

```figure
fenetre: 0 ; 10 ; 0 ; 7
description: Le triangle ABC et son symétrique A'B'C' par rapport au point O.
---
A = point(1, 1, etiquette="bas-gauche")
B = point(4, 1.5, etiquette="bas-droite")
C = point(2, 4, etiquette="haut-gauche")
polygone(A, B, C)
Ap = point(9, 6, etiquette="aucune")
Bp = point(6, 5.5, etiquette="aucune")
Cp = point(8, 3, etiquette="aucune")
polygone(Ap, Bp, Cp, couleur="bleu")
texte(9.376, 6.329, "A'")
texte(5.536, 5.686, "B'")
texte(8.089, 2.508, "C'")
O = point(5, 3.5, etiquette="haut")
segment(A, Ap, trait="pointilles", couleur="gris")
segment(B, Bp, trait="pointilles", couleur="gris")
segment(C, Cp, trait="pointilles", couleur="gris")
```'''

FIG_EQUERRES = '''

```figure
fenetre: -0.5 ; 10.5 ; -0.8 ; 3.6
description: Deux équerres : l'une a un angle droit et des angles de 30 et 60 degrés, l'autre un angle droit et deux angles de 45 degrés.
---
P = point(0, 0, visible=faux)
Q = point(5, 0, visible=faux)
R = point(0, 2.887, visible=faux)
polygone(P, Q, R, remplissage="bleu")
angle(Q, P, R)
texte(3.7, 0.35, "30°")
texte(0.3, 2.0, "60°")
S = point(6.5, 0, visible=faux)
T = point(9.5, 0, visible=faux)
U = point(6.5, 3, visible=faux)
polygone(S, T, U, remplissage="orange")
angle(T, S, U)
texte(8.6, 0.35, "45°")
texte(6.8, 2.1, "45°")
```'''


def fig_secante(a, bleu, rouge, textes, description):
    """Deux parallèles (d) : y = 1,5 et (d') : y = −1,5, sécante par E(0 ; 1,5) d'angle a avec (d).
    bleu, rouge : angles (« D1, E, F » …) ; textes : lignes `texte(...)` déjà écrites."""
    return ('\n\n```figure\nfenetre: -6 ; 6 ; -3.8 ; 4.4\ndescription: ' + description + '\n---\n'
            'E = point(0, 1.5, visible=faux)\n'
            'F = point(-3*cos(' + a + ')/sin(' + a + '), -1.5, visible=faux)\n'
            'D1 = point(-6, 1.5, visible=faux)\n'
            'D2 = point(6, 1.5, visible=faux)\n'
            'T1 = point(4*cos(' + a + '), 1.5 + 4*sin(' + a + '), visible=faux)\n'
            'G1 = point(-3*cos(' + a + ')/sin(' + a + ') - 6, -1.5, visible=faux)\n'
            'G2 = point(-3*cos(' + a + ')/sin(' + a + ') + 6, -1.5, visible=faux)\n'
            'droite(D1, D2)\ndroite(G1, G2)\ndroite(E, F)\n'
            'texte(-5.4, 1.85, "(d)")\ntexte(-5.4, -1.15, "(d\')")\n'
            + ''.join(f'angle({x}, couleur="{c}")\n' for x, c in bleu + rouge)
            + ''.join(t + '\n' for t in textes) + '```')


# =============================================================================================
# A. Le symétrique d'un point (5-054)
# =============================================================================================

VERSO_C1 = [
    r'$A\'$ est le **symétrique** de $A$ par rapport au point $O$ quand $O$ est le **milieu** du segment'
    r' $[AA\']$.',
    r'On passe de $A$ à $A\'$ par un **demi-tour** autour de $O$ : c\'est la **symétrie centrale** de'
    r' centre $O$.',
    r'Les points $A$, $O$ et $A\'$ sont **alignés**, et $OA = OA\'$ : il faut les **deux**.',
    r'Le symétrique de $O$ est $O$ lui-même.' + FIG_MILIEU]
ajouter('01-C1-cours-carte-symetrique-point', modele(
    'Cours : le symétrique d\'un point par rapport à un point', '5-054', N_SC,
    [carte_v(r'Que veut dire « $A\'$ est le symétrique de $A$ par rapport au point $O$ » ?', VERSO_C1,
             r'Pense à un demi-tour autour de $O$.')],
    [], 'Carte de cours : O milieu de [AA\'], demi-tour, alignés et même distance, symétrique de O',
    intent='course', carte=True))

ajouter('02-C2-vrai-faux-symetrie-centrale', modele(
    'Cours : vrai ou faux sur la symétrie centrale', '5-054', N_SC,
    [vrai_faux(r'Si $O$ est le milieu du segment $[AA\']$, alors $A\'$ est le symétrique de $A$ par'
               r' rapport à $O$.', True,
               [r'C\'est la définition : $A\'$ est le symétrique de $A$ par rapport à $O$ quand $O$ est le'
                r' milieu de $[AA\']$.'],
               r'Relis la définition du symétrique d\'un point par rapport à un point.'),
     vrai_faux(r'Le symétrique du point $O$ par rapport au point $O$ est le point $O$.', True,
               [r'Un demi-tour autour de $O$ ne déplace pas $O$.',
                r'$O$ est le milieu du « segment » $[OO]$ : son symétrique est lui-même.'],
               r'Que devient le centre quand on fait un demi-tour autour de lui ?'),
     vrai_faux(r'Si $OA = OA\'$, alors $A\'$ est le symétrique de $A$ par rapport à $O$.', False,
               [r'$OA = OA\'$ ne suffit pas : tous les points du cercle de centre $O$ qui passe par $A$'
                r' sont à la même distance de $O$.',
                r'Il faut aussi que $A$, $O$ et $A\'$ soient alignés, c\'est-à-dire que $O$ soit le milieu'
                r' de $[AA\']$.'],
               r'Combien de points sont à la même distance de $O$ que $A$ ?'),
     vrai_faux(r'Un point $A$, le centre $O$ et le symétrique $A\'$ de $A$ par rapport à $O$ ne sont pas'
               r' toujours alignés.', False,
               [r'$O$ est le milieu de $[AA\']$ : il est sur le segment $[AA\']$.',
                r'$A$, $O$ et $A\'$ sont donc toujours alignés.'],
               r'Où est le milieu d\'un segment ?')],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False),
    'Vrai ou faux : O milieu donc symétrique, symétrique de O, OA = OA\' ne suffit pas, toujours alignés',
    intent='course', delay=20))

_m1 = modele(
    'Méthode : les étapes pour construire le symétrique d\'un point par rapport à un point', '5-054', N_SC,
    [ranger(r'Pour construire le symétrique $A\'$ du point $A$ par rapport au point $O$, avec la règle et'
            r' le compas, range les étapes dans l\'ordre.',
            [r'Tracer la droite $(AO)$.',
             r'Tracer le cercle de centre $O$ qui passe par $A$.',
             r'Placer $A\'$ à l\'autre point d\'intersection du cercle et de la droite, de l\'autre côté de'
             r' $O$.'],
            [r'$A\'$ est sur la droite $(AO)$ : on la trace d\'abord.',
             r'$OA\' = OA$ : le cercle de centre $O$ qui passe par $A$ reporte cette longueur.',
             r'Le cercle coupe la droite en $A$ et en un autre point : c\'est $A\'$.'],
            r'Sur quelle droite se trouve $A\'$ ? À quelle distance de $O$ ?')],
    [], 'Étapes à ranger : droite (AO), cercle de centre O passant par A, second point d\'intersection',
    intent='method', delay=40)
ajouter('03-M1-methode-etapes-symetrique-point-compas', _m1)

_M2_STEPS = [r'$O$ est le milieu de $[AA\']$ : pour aller de $O$ à $A\'$, on fait **le même déplacement**'
             r' que pour aller de $A$ à $O$.',
             r'On repart donc de $O$ et on refait ce déplacement, dans le même sens.']
ajouter('04-M2-methode-symetrique-quadrillage', modele(
    'Méthode : placer un symétrique par rapport à un point sur quadrillage', '5-054', N_SC,
    [choix(r'Sur un quadrillage, pour aller du point $A$ au point $O$, on avance de ${{a}}$ carreaux vers'
           r' la droite et de ${{b}}$ carreaux vers le haut. Pour placer le symétrique $A\'$ de $A$ par'
           r' rapport à $O$ :',
           r'à partir de $O$, j\'avance encore de ${{a}}$ carreaux vers la droite et de ${{b}}$ vers le haut',
           [r'à partir de $A$, j\'avance de ${{a}}$ carreaux vers la gauche et de ${{b}}$ vers le bas',
            r'à partir de $O$, j\'avance de ${{a}}$ carreaux vers la gauche et de ${{b}}$ vers le bas',
            r'à partir de $O$, j\'avance de ${{a}}$ carreaux vers la droite et de ${{b}}$ vers le bas'],
           _M2_STEPS, r'Où est $O$ sur le segment $[AA\']$ ?', [('a', '2..5'), ('b', '1..4')], ['a!=b']),
     choix(r'Sur un quadrillage, pour aller du point $A$ au point $O$, on avance de ${{a}}$ carreaux vers'
           r' la gauche et de ${{b}}$ carreaux vers le bas. Pour placer le symétrique $A\'$ de $A$ par'
           r' rapport à $O$ :',
           r'à partir de $O$, j\'avance encore de ${{a}}$ carreaux vers la gauche et de ${{b}}$ vers le bas',
           [r'à partir de $A$, j\'avance de ${{a}}$ carreaux vers la droite et de ${{b}}$ vers le haut',
            r'à partir de $O$, j\'avance de ${{a}}$ carreaux vers la droite et de ${{b}}$ vers le haut',
            r'à partir de $O$, j\'avance de ${{a}}$ carreaux vers la gauche et de ${{b}}$ vers le haut'],
           _M2_STEPS, r'Où est $O$ sur le segment $[AA\']$ ?', [('a', '2..5'), ('b', '1..4')], ['a!=b'])],
    specs_choix(0, 'même déplacement depuis O', ['depuis A', 'retour vers A', 'symétrie axiale'],
                {'a': 3, 'b': 2})
    + specs_choix(1, 'même déplacement depuis O', ['depuis A', 'retour vers A', 'symétrie axiale'],
                  {'a': 4, 'b': 1}),
    'Choix : refaire le déplacement de A à O à partir de O ; pièges : à partir de A, retour vers A,'
    ' symétrie par rapport à une droite', intent='method', delay=30))

M_A1_RECOPIE = 'O est le milieu de [AA\'] : OA\' = OA, mais AA\' = OA + OA\'. Tu as donné la moitié de AA\'.'
M_A1_MOITIE = 'Tu as partagé OA en deux au lieu de doubler : O est le milieu de [AA\'], donc AA\' = 2 × OA.'
M_A1_ENTIER = 'Tu as recopié AA\' : O est le milieu de [AA\'], donc OA\' est la moitié de AA\'.'
M_A1_DOUBLE = 'Tu as doublé au lieu de partager : OA\' est la moitié de AA\', puisque O en est le milieu.'
_a1_0, _a1_0s = saisie(
    r'$A\'$ est le symétrique de $A$ par rapport au point $O$, et $OA = {{a}}$ cm.' + FIG_MILIEU
    + "\n\n$AA' = ?$ cm",
    '{{eval:2*a}}', lambda t: 2 * t['a'],
    [Err('{{a}}', M_A1_RECOPIE, 'OA recopié', lambda t: t['a']),
     Err('{{eval:a/2}}', M_A1_MOITIE, 'moitié au lieu du double', lambda t: Fr(t['a'], 2))],
    [r'$O$ est le milieu de $[AA\']$ : $OA\' = OA = {{a}}$ cm.',
     r'$AA\' = OA + OA\' = {{a}} + {{a}} = \textcolor{{{color:primary.0}}}{{{eval:2*a}}}$ cm.'],
    r'Où est $O$ sur le segment $[AA\']$ ?', [('a', '2..9')], [('a', R(2, 9))], lambda t: True,
    decimal=True)
_a1_1, _a1_1s = saisie(
    r'$A\'$ est le symétrique de $A$ par rapport au point $O$, et $AA\' = {{eval:2*k}}$ cm.' + FIG_MILIEU
    + "\n\n$OA' = ?$ cm",
    '{{k}}', lambda t: t['k'],
    [Err('{{eval:2*k}}', M_A1_ENTIER, 'AA\' recopié', lambda t: 2 * t['k']),
     Err('{{eval:4*k}}', M_A1_DOUBLE, 'double au lieu de la moitié', lambda t: 4 * t['k'])],
    [r'$O$ est le milieu de $[AA\']$ : $OA\'$ est la moitié de $AA\'$.',
     r'$OA\' = {{eval:2*k}} \div 2 = \textcolor{{{color:primary.0}}}{{{k}}}$ cm.'],
    r'Où est $O$ sur le segment $[AA\']$ ?', [('k', '2..9')], [('k', R(2, 9))], lambda t: True)
ajouter('05-A1-longueurs-milieu-symetrie-centrale', modele(
    'Longueurs et milieu dans une symétrie centrale', '5-054', N_SC, [_a1_0, _a1_1],
    _a1_0s(0, lambda t: {'a': t['a']}) + _a1_1s(1, lambda t: {'k': t['k']}),
    'Saisie : AA\' à partir de OA, OA\' à partir de AA\' (O milieu) ; erreurs : longueur recopiée,'
    ' moitié au lieu du double et inversement', delay=40))

# =============================================================================================
# B. Ce que conserve la symétrie centrale (5-055)
# =============================================================================================

VERSO_C3 = [
    r'La symétrie centrale **conserve** les longueurs, les angles, l\'alignement et les aires.',
    r'Le symétrique d\'un segment est un segment **parallèle** de même longueur.',
    r'Le symétrique d\'une droite est une droite **parallèle**.',
    r'Le symétrique d\'un cercle est un cercle de **même rayon**, dont le centre est le symétrique du'
    r' centre.' + FIG_TRIANGLES]
ajouter('06-C3-cours-carte-ce-que-conserve-symetrie-centrale', modele(
    'Cours : ce que conserve la symétrie centrale', '5-055', N_SC,
    [carte_v(r'Le triangle $A\'B\'C\'$ est le symétrique du triangle $ABC$ par rapport au point $O$.'
             r' Qu\'est-ce qui ne change pas ?', VERSO_C3,
             r'Un demi-tour déforme-t-il la figure ?')],
    [], 'Carte de cours : longueurs, angles, alignement, aires conservés ; segment et droite images'
    ' parallèles ; cercle image de même rayon', intent='course', carte=True))

ajouter('07-C4-vrai-faux-ce-que-conserve-symetrie-centrale', modele(
    'Cours : vrai ou faux sur ce que conserve la symétrie centrale', '5-055', N_SC,
    [vrai_faux(r'Un segment et son symétrique par rapport à un point ont la même longueur.', True,
               [r'La symétrie centrale conserve les longueurs.'],
               r'Un demi-tour change-t-il la longueur d\'un segment ?'),
     vrai_faux(r'Le symétrique d\'une droite par rapport à un point $O$ qui n\'est pas sur elle lui est'
               r' perpendiculaire.', False,
               [r'Le symétrique d\'une droite par rapport à un point est une droite **parallèle**.'],
               r'Après un demi-tour, la droite a-t-elle tourné d\'un quart de tour ?'),
     vrai_faux(r'Le symétrique d\'un cercle de rayon ${{r}}$ cm par rapport à un point est un cercle de'
               r' rayon ${{eval:2*r}}$ cm.', False,
               [r'La symétrie centrale conserve les longueurs : le cercle image a le même rayon,'
                r' ${{r}}$ cm.'],
               r'Le demi-tour agrandit-il la figure ?', [('r', '2..9')]),
     vrai_faux(r'La symétrie centrale conserve les angles.', True,
               [r'Un angle et son symétrique par rapport à un point ont la même mesure.'],
               r'Un demi-tour ouvre-t-il ou ferme-t-il un angle ?')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False, {'r': 4}) + specs_vf(3, True),
    'Vrai ou faux : longueur conservée, droite image perpendiculaire, rayon doublé, angles conservés',
    intent='course', delay=20))

ajouter('08-M3-methode-longueur-angle-symetrie-centrale', modele(
    'Méthode : une longueur ou un angle par symétrie centrale', '5-055', N_SC,
    [choix(r'Le segment $[A\'B\']$ est le symétrique du segment $[AB]$ par rapport au point $O$, et'
           r' $AB = {{a}}$ cm. Pour trouver $A\'B\'$ :',
           r'$A\'B\' = AB$, car la symétrie centrale conserve les longueurs',
           [r'je la mesure sur la figure', r'je calcule $2 \times AB$',
            r'on ne peut pas la trouver sans la figure'],
           [r'La symétrie centrale **conserve les longueurs** : pas besoin de mesurer ni de calculer.',
            r'$A\'B\' = AB = {{a}}$ cm.'],
           r'Que conserve la symétrie centrale ?', [('a', '3..12')]),
     choix(r'Le triangle $A\'B\'C\'$ est le symétrique du triangle $ABC$ par rapport au point $O$, et'
           r' $\widehat{ABC} = {{g}}^\circ$. Pour trouver $\widehat{A\'B\'C\'}$ :',
           r'$\widehat{A\'B\'C\'} = \widehat{ABC}$, car la symétrie centrale conserve les angles',
           [r'je le mesure au rapporteur', r'je calcule $180^\circ - \widehat{ABC}$',
            r'on ne peut pas le trouver sans la figure'],
           [r'La symétrie centrale **conserve les angles** : le demi-tour ne change pas leur mesure.',
            r'$\widehat{A\'B\'C\'} = \widehat{ABC} = {{g}}^\circ$.'],
           r'Que conserve la symétrie centrale ?', [('g', '25..140')], ['g!=90'])],
    specs_choix(0, 'conserve les longueurs', ['mesurer', '2 × AB', 'impossible'], {'a': 5})
    + specs_choix(1, 'conserve les angles', ['rapporteur', '180 − angle', 'impossible'], {'g': 70}),
    'Choix : utiliser la conservation des longueurs ou des angles ; pièges : mesurer, doubler, 180 −'
    ' l\'angle, impossible', intent='method', delay=30))

ajouter('09-M4-methode-construire-symetrique-figure', modele(
    'Méthode : construire le symétrique d\'une figure par rapport à un point', '5-055', N_SC,
    [choix(r'Pour construire le symétrique du triangle $ABC$ par rapport au point $O$, il suffit de'
           r' construire :',
           r'les symétriques de $A$, $B$ et $C$, puis de les relier',
           [r'le symétrique de $A$, puis de recopier le triangle à partir de ce point',
            r'les symétriques des milieux des trois côtés',
            r'les symétriques de tous les points des côtés, un par un'],
           [r'La symétrie centrale conserve l\'alignement : le symétrique d\'un segment est le segment qui'
            r' joint les symétriques de ses extrémités.',
            r'On construit donc les symétriques des trois sommets, puis on les relie.'],
           r'Quels points suffisent pour tracer un triangle ?'),
     choix(r'Pour construire le symétrique du segment $[AB]$ par rapport au point $O$, il suffit de'
           r' construire :',
           r'les symétriques de $A$ et de $B$, puis de les relier',
           [r'le symétrique de $A$, puis un segment de même longueur dans le même sens',
            r'le symétrique du milieu de $[AB]$',
            r'les symétriques de tous les points du segment, un par un'],
           [r'Le symétrique d\'un segment est le segment qui joint les symétriques de ses extrémités.',
            r'Le segment image est de l\'autre côté de $O$, retourné : on ne le trace pas « dans le même'
            r' sens ».'],
           r'Quels points suffisent pour tracer un segment ?')],
    specs_choix(0, 'les trois sommets', ['un seul sommet', 'milieux', 'tous les points'])
    + specs_choix(1, 'les deux extrémités', ['même sens', 'milieu', 'tous les points']),
    'Choix : construire les symétriques des sommets (extrémités) puis relier ; pièges : un seul sommet,'
    ' milieux, tous les points', intent='method', delay=30))

M_A2_DIAM = 'Tu as donné le diamètre : la symétrie centrale conserve les longueurs, le rayon ne change pas.'
M_A2_MOITIE = 'Le demi-tour ne réduit pas le cercle : la symétrie centrale conserve les longueurs.'
M_A2_DIST = ('Tu as donné la distance du centre C au point O : le rayon du cercle image est celui du cercle'
             ' de départ.')
M_A2_OUBLI = ('Il manque un côté : le périmètre du triangle image est la somme de ses trois côtés, qui ont les'
              ' mêmes longueurs que ceux de ABC.')
M_A2_DOUBLE_P = ('Tu as doublé le périmètre : le triangle image a les mêmes côtés que ABC, donc le même'
                 ' périmètre.')
M_A2_PRODUIT = 'Le périmètre est une somme de longueurs, pas un produit.'
M_A2_PERIM = 'Tu as calculé le périmètre : l\'aire d\'un rectangle est le produit de sa longueur et de sa largeur.'
M_A2_DOUBLE_A = 'Tu as doublé l\'aire : la symétrie centrale conserve les aires.'
M_A2_SOMME = 'Tu as additionné la longueur et la largeur : l\'aire d\'un rectangle est leur produit.'

_a2_0, _a2_0s = saisie(
    r'Un cercle a pour centre le point $C$ et pour rayon ${{r}}$ cm. Le point $C$ est à ${{d}}$ cm du point'
    r' $O$. On construit le symétrique de ce cercle par rapport à $O$.' + '\n\n'
    + r'Le rayon du cercle obtenu mesure $?$ cm.',
    '{{r}}', lambda t: t['r'],
    [Err('{{eval:2*r}}', M_A2_DIAM, 'diamètre', lambda t: 2 * t['r']),
     Err('{{eval:r/2}}', M_A2_MOITIE, 'moitié du rayon', lambda t: Fr(t['r'], 2)),
     Err('{{d}}', M_A2_DIST, 'distance OC', lambda t: t['d'])],
    [r'La symétrie centrale conserve les longueurs : le cercle obtenu a le même rayon que le cercle de'
     r' départ.',
     r'Son centre est le symétrique de $C$, à ${{d}}$ cm de $O$ de l\'autre côté ; son rayon mesure'
     r' $\textcolor{{{color:primary.0}}}{{{r}}}$ cm.'],
    r'Le demi-tour change-t-il la taille du cercle ?', [('r', '2..9'), ('d', '2..12')],
    [('r', R(2, 9)), ('d', R(2, 12))], lambda t: t['d'] not in (t['r'], 2 * t['r']) and 2 * t['d'] != t['r'],
    ['d!=r', 'd!=2*r', '2*d!=r'], decimal=True)

_a2_1, _a2_1s = saisie(
    r'Le triangle $A\'B\'C\'$ est le symétrique du triangle $ABC$ par rapport au point $O$. On sait que'
    r' $AB = {{p}}$ cm, $BC = {{q}}$ cm et $AC = {{s}}$ cm.' + '\n\n'
    + r'Le périmètre du triangle $A\'B\'C\'$ mesure $?$ cm.',
    '{{eval:p+q+s}}', lambda t: t['p'] + t['q'] + t['s'],
    [Err('{{eval:p+q}}', M_A2_OUBLI, 'un côté oublié', lambda t: t['p'] + t['q']),
     Err('{{eval:2*(p+q+s)}}', M_A2_DOUBLE_P, 'périmètre doublé', lambda t: 2 * (t['p'] + t['q'] + t['s'])),
     Err('{{eval:p*q}}', M_A2_PRODUIT, 'produit', lambda t: t['p'] * t['q'])],
    [r'La symétrie centrale conserve les longueurs : $A\'B\' = {{p}}$ cm, $B\'C\' = {{q}}$ cm et'
     r' $A\'C\' = {{s}}$ cm.',
     r'Le périmètre de $A\'B\'C\'$ est ${{p}} + {{q}} + {{s}} = \textcolor{{{color:primary.0}}}'
     r'{{{eval:p+q+s}}}$ cm, le même que celui de $ABC$.'],
    r'Quelles sont les longueurs des côtés du triangle image ?',
    [('p', '3..9'), ('q', '3..9'), ('s', '3..9')], [('p', R(3, 9)), ('q', R(3, 9)), ('s', R(3, 9))],
    lambda t: (len({t['p'], t['q'], t['s']}) == 3 and t['s'] < t['p'] + t['q'] and t['p'] < t['q'] + t['s']
               and t['q'] < t['p'] + t['s'] and t['p'] * t['q'] not in (t['p'] + t['q'] + t['s'],
                                                                         2 * (t['p'] + t['q'] + t['s']))),
    ['p!=q', 'q!=s', 'p!=s', 's<p+q', 'p<q+s', 'q<p+s', 'p*q!=p+q+s', 'p*q!=2*(p+q+s)'])

_a2_2, _a2_2s = saisie(
    r'Le rectangle $A\'B\'C\'D\'$ est le symétrique du rectangle $ABCD$ par rapport au point $O$. On sait'
    r' que $AB = {{L}}$ cm et $BC = {{l}}$ cm.' + '\n\n'
    + r'L\'aire du rectangle $A\'B\'C\'D\'$ mesure $?$ cm².',
    '{{eval:l*L}}', lambda t: t['l'] * t['L'],
    [Err('{{eval:2*(l+L)}}', M_A2_PERIM, 'périmètre', lambda t: 2 * (t['l'] + t['L'])),
     Err('{{eval:2*l*L}}', M_A2_DOUBLE_A, 'aire doublée', lambda t: 2 * t['l'] * t['L']),
     Err('{{eval:l+L}}', M_A2_SOMME, 'somme des côtés', lambda t: t['l'] + t['L'])],
    [r'La symétrie centrale conserve les longueurs : $A\'B\' = {{L}}$ cm et $B\'C\' = {{l}}$ cm.',
     r'L\'aire de $A\'B\'C\'D\'$ est ${{L}} \times {{l}} = \textcolor{{{color:primary.0}}}{{{eval:l*L}}}$'
     r' cm², la même que celle de $ABCD$.'],
    r'Quelles sont la longueur et la largeur du rectangle image ?',
    [('l', '2..9'), ('L', '3..12')], [('l', R(2, 9)), ('L', R(3, 12))],
    lambda t: t['l'] < t['L'] and t['l'] * t['L'] != 2 * (t['l'] + t['L']),
    ['l<L', 'l*L!=2*(l+L)'])

ajouter('10-A2-rayon-perimetre-aire-image', modele(
    'Rayon, périmètre et aire de l\'image par une symétrie centrale', '5-055', N_SC, [_a2_0, _a2_1, _a2_2],
    _a2_0s(0, lambda t: t) + _a2_1s(1, lambda t: t) + _a2_2s(2, lambda t: t),
    'Saisie : rayon du cercle image, périmètre du triangle image, aire du rectangle image ; erreurs :'
    ' diamètre, distance OC, côté oublié, doublé, produit, périmètre au lieu de l\'aire', delay=45))

# =============================================================================================
# C. Centre de symétrie d'une figure (5-054)
# =============================================================================================

LETTRE = '{{if:k==1|N|{{if:k==2|S|{{if:k==3|Z|H}}}}}}'
NOMBRE = '{{if:k==1|69|{{if:k==2|808|{{if:k==3|11|96}}}}}}'
FIGURE_C = '{{if:k==1|un rectangle|{{if:k==2|un losange|{{if:k==3|un cercle|un carré}}}}}}'
ajouter('11-P1-probleme-centre-de-symetrie', modele(
    'Problème : une figure qui a un centre de symétrie', '5-054', N_SC,
    [choix(r'Lina écrit des lettres capitales sur des cartes, puis fait faire un demi-tour à chaque carte'
           r' autour de son centre. Quelle lettre se lit encore de la même façon ?',
           r'la lettre **' + LETTRE + r'**',
           [r'la lettre **A**', r'la lettre **E**', r'la lettre **T**'],
           [r'Après un demi-tour, le haut passe en bas et la gauche passe à droite.',
            r'**' + LETTRE + r'** retombe sur elle-même : son centre est un **centre de symétrie**.',
            r'**A** et **T** se retrouvent la tête en bas, **E** s\'ouvre vers la gauche.'],
           r'Imagine la carte retournée tête en bas : la lettre est-elle pareille ?', [('k', '1..4')]),
     choix(r'Un nombre est écrit sur une carte, qu\'on fait tourner d\'un demi-tour. Quel nombre se lit'
           r' encore de la même façon ?',
           r'$' + NOMBRE + r'$',
           [r'$68$', r'$27$', r'$74$'],
           [r'Après un demi-tour, $6$ devient $9$, $9$ devient $6$, et $0$, $1$, $8$ ne changent pas ;'
            r' l\'ordre des chiffres est aussi renversé.',
            r'$' + NOMBRE + r'$ retombe sur lui-même. $68$ devient « $89$ » ; $2$, $7$ et $4$ ne se'
            r' lisent plus comme des chiffres.'],
           r'Que devient le chiffre $6$ après un demi-tour ?', [('k', '1..4')]),
     choix(r'Pour un logo, Tom veut une figure qui ne change pas quand on la fait tourner d\'un demi-tour'
           r' autour d\'un point. Laquelle peut-il choisir ?',
           FIGURE_C,
           [r'un triangle équilatéral', r'un triangle isocèle', r'un trapèze'],
           [r'Les diagonales d\'un rectangle, d\'un losange ou d\'un carré se coupent en leur milieu : un'
            r' demi-tour autour de ce point les ramène sur elles-mêmes ; pour un cercle, c\'est le centre.',
            r'Un triangle, lui, se retrouve la pointe en bas : il n\'a pas de centre de symétrie.'],
           r'Imagine la figure tête en bas : est-elle pareille ?', [('k', '1..4')])],
    specs_choix(0, 'lettre symétrique', ['A', 'E', 'T'], {'k': 2})
    + specs_choix(1, 'nombre symétrique', ['68', '27', '74'], {'k': 1})
    + specs_choix(2, 'figure à centre', ['équilatéral', 'isocèle', 'trapèze'], {'k': 3}),
    'Choix : lettre, nombre, figure qui ne change pas par un demi-tour ; pièges : A, E, T ; 68, 27, 74 ;'
    ' triangles, trapèze', delay=30))

# =============================================================================================
# D. Les angles de l'équerre (5-056)
# =============================================================================================

VERSO_C5 = [
    r'Une équerre a toujours un **angle droit** ($90^\circ$).',
    r'Ses deux autres angles mesurent $30^\circ$ et $60^\circ$, ou $45^\circ$ et $45^\circ$ : les trois'
    r' angles font $180^\circ$.',
    r'En accolant deux angles d\'équerre, on trace d\'autres angles : $45^\circ + 30^\circ = 75^\circ$,'
    r' $90^\circ + 30^\circ = 120^\circ$… ; en plaçant l\'un dans l\'autre :'
    r' $45^\circ - 30^\circ = 15^\circ$.' + FIG_EQUERRES]
ajouter('12-C5-cours-carte-angles-equerre', modele(
    'Cours : les angles de l\'équerre', '5-056', N_ANG,
    [carte_v(r'Quels angles mesurent les deux équerres ? Quels angles peut-on tracer avec elles ?', VERSO_C5,
             r'Une équerre a toujours un angle droit.')],
    [], 'Carte de cours : angle droit, 30° et 60° ou 45° et 45°, angles obtenus en accolant deux angles'
    ' d\'équerre', intent='course', carte=True))

M_A3_DIFF = 'Les angles sont accolés, sans se chevaucher : on additionne leurs mesures.'
M_A3_SOMME = 'Un angle est placé dans l\'autre : on retire le petit angle du grand.'
M_A3_PLAT = 'Tu as calculé ce qui manque pour faire un angle plat : on cherche l\'angle formé par les deux angles.'
M_A3_UN = 'Tu n\'as gardé qu\'un des deux angles.'
ANG = (30, 45, 60)


def _a3(enonce, rep, juste, erreurs, steps, domaine, filtre, conditions):
    return saisie(enonce + '\n\n' + r'L\'angle obtenu mesure $?^\circ$.', rep, juste, erreurs, steps,
                  r'Les deux angles se chevauchent-ils, ou sont-ils côte à côte ?',
                  [(n, '|'.join(str(x) for x in v)) for n, v in domaine], domaine, filtre, conditions)


_a3_0, _a3_0s = _a3(
    r'On accole un angle de ${{x}}^\circ$ d\'une équerre et un angle de ${{y}}^\circ$ d\'une autre équerre,'
    r' côte à côte, sans qu\'ils se chevauchent.',
    '{{eval:x+y}}', lambda t: t['x'] + t['y'],
    [Err('{{eval:abs(x-y)}}', M_A3_DIFF, 'différence', lambda t: abs(t['x'] - t['y'])),
     Err('{{eval:180-x-y}}', M_A3_PLAT, 'angle plat', lambda t: 180 - t['x'] - t['y']),
     Err('{{x}}', M_A3_UN, 'un seul angle', lambda t: t['x'])],
    [r'Les angles sont côte à côte : on additionne leurs mesures.',
     r'${{x}}^\circ + {{y}}^\circ = \textcolor{{{color:primary.0}}}{{{eval:x+y}}^\circ}$.'],
    [('x', ANG), ('y', ANG)],
    lambda t: t['x'] != t['y'] and t['x'] + t['y'] != 90 and t['y'] != 2 * t['x'] and 2 * t['x'] != t['y'],
    ['x!=y', 'x+y!=90', 'y!=2*x'])
_a3_1, _a3_1s = _a3(
    r'On accole l\'angle droit d\'une équerre et un angle de ${{y}}^\circ$ d\'une autre équerre, côte à'
    r' côte, sans qu\'ils se chevauchent.',
    '{{eval:90+y}}', lambda t: 90 + t['y'],
    [Err('{{eval:90-y}}', M_A3_DIFF, 'différence', lambda t: 90 - t['y']),
     Err('90', M_A3_UN, 'angle droit seul', lambda t: 90),
     Err('{{y}}', M_A3_UN, 'autre angle seul', lambda t: t['y'], garde=(lambda t: t['y'] != 45, 'y!=45'),
         repli=1)],
    [r'Les angles sont côte à côte : on additionne leurs mesures.',
     r'$90^\circ + {{y}}^\circ = \textcolor{{{color:primary.0}}}{{{eval:90+y}}^\circ}$.'],
    [('y', ANG)], lambda t: True, None)
_a3_2, _a3_2s = _a3(
    r'On place un angle de ${{y}}^\circ$ d\'une équerre à l\'intérieur d\'un angle de ${{x}}^\circ$ d\'une'
    r' autre équerre, avec un côté commun.',
    '{{eval:x-y}}', lambda t: t['x'] - t['y'],
    [Err('{{eval:x+y}}', M_A3_SOMME, 'somme', lambda t: t['x'] + t['y']),
     Err('{{x}}', M_A3_UN, 'grand angle seul', lambda t: t['x']),
     Err('{{y}}', M_A3_UN, 'petit angle seul', lambda t: t['y'])],
    [r'Le petit angle est dans le grand : l\'angle qui reste est leur différence.',
     r'${{x}}^\circ - {{y}}^\circ = \textcolor{{{color:primary.0}}}{{{eval:x-y}}^\circ}$.'],
    [('x', (45, 60, 90)), ('y', ANG)],
    lambda t: t['y'] < t['x'] and t['x'] != 2 * t['y'],
    ['y<x', 'x!=2*y'])
ajouter('13-A3-accoler-angles-equerre', modele(
    'Accoler deux angles d\'équerre', '5-056', N_ANG, [_a3_0, _a3_1, _a3_2],
    _a3_0s(0, lambda t: t) + _a3_1s(1, lambda t: t) + _a3_2s(2, lambda t: t),
    'Saisie : angle obtenu en accolant deux angles d\'équerre, avec l\'angle droit, ou en plaçant l\'un dans'
    ' l\'autre ; erreurs : différence ou somme, angle plat, un seul angle', delay=40))

# =============================================================================================
# E. Angles alternes-internes et correspondants (5-057)
# =============================================================================================

FIG_C6 = fig_secante(
    '55', [('D1, E, F', 'bleu'), ('D2, E, T1', 'vert')], [('G2, F, E', 'rouge')],
    ['texte(-1.1, 0.95, "1", couleur="bleu")', 'texte(1.1, 2.05, "2", couleur="vert")',
     'texte(-1.0, -0.95, "3", couleur="rouge")'],
    'Deux droites (d) et (d\') coupées par une sécante ; l\'angle 1 (bleu) et l\'angle 3 (rouge) sont'
    ' alternes-internes, l\'angle 2 (vert) et l\'angle 3 sont correspondants.')
VERSO_C6 = [
    r'Deux droites $(d)$ et $(d\')$ sont coupées par une **sécante**.',
    r'Angles **alternes-internes** (1 et 3) : de part et d\'autre de la sécante, tous deux **entre** les'
    r' deux droites.',
    r'Angles **correspondants** (2 et 3) : du **même côté** de la sécante, l\'un au-dessus de $(d)$, l\'autre'
    r' au-dessus de $(d\')$.',
    r'**Propriété.** Si $(d)$ et $(d\')$ sont parallèles, alors ces angles ont la même mesure.',
    r'**Réciproque.** Si deux angles alternes-internes (ou correspondants) ont la même mesure, alors'
    r' $(d)$ et $(d\')$ sont parallèles.' + FIG_C6]
ajouter('14-C6-cours-carte-alternes-internes-correspondants', modele(
    'Cours : angles alternes-internes et correspondants', '5-057', N_PAR,
    [carte_v(r'Que sont des angles alternes-internes ? des angles correspondants ? Que disent-ils des'
             r' droites parallèles ?', VERSO_C6,
             r'Regarde où sont les angles par rapport à la sécante et aux deux droites.')],
    [], 'Carte de cours : position des angles alternes-internes et correspondants, propriété et réciproque',
    intent='course', carte=True))

ajouter('15-C7-vrai-faux-alternes-internes-correspondants', modele(
    'Cours : vrai ou faux sur les angles alternes-internes et correspondants', '5-057', N_PAR,
    [vrai_faux(r'Deux angles alternes-internes sont du même côté de la sécante.', False,
               [r'Des angles alternes-internes sont de part et d\'autre de la sécante (« alternes »), entre'
                r' les deux droites (« internes »).'],
               r'Que veut dire le mot « alternes » ?'),
     vrai_faux(r'Si $(d)$ et $(d\')$ sont parallèles, deux angles correspondants formés avec une sécante ont'
               r' la même mesure.', True,
               [r'C\'est la propriété des angles correspondants et des droites parallèles.'],
               r'Pense à la propriété des droites parallèles coupées par une sécante.'),
     vrai_faux(r'Si deux angles alternes-internes ont la même mesure, alors les droites sont parallèles.',
               True,
               [r'C\'est la réciproque de la propriété : deux angles alternes-internes égaux prouvent que les'
                r' droites sont parallèles.'],
               r'Lis la phrase dans les deux sens : laquelle est la réciproque ?'),
     vrai_faux(r'Deux angles alternes-internes ont toujours la même mesure.', False,
               [r'Ils n\'ont la même mesure que si les deux droites sont **parallèles**.',
                r'Si les droites se coupent, les angles alternes-internes sont différents.'],
               r'Et si les deux droites ne sont pas parallèles ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : position des alternes-internes, propriété, réciproque, « toujours égaux »',
    intent='course', delay=20))

_M5_AUTRES = [r'je regarde si elles ont l\'air parallèles sur la figure',
              r'j\'additionne deux de ces angles : si la somme fait $180^\circ$, elles sont parallèles',
              r'je mesure un seul angle entre $(d)$ et la sécante']
ajouter('16-M5-methode-savoir-si-droites-paralleles', modele(
    'Méthode : savoir si deux droites sont parallèles', '5-057', N_PAR,
    [choix(r'Les droites $(d)$ et $(d\')$ sont coupées par une sécante. Pour savoir si elles sont'
           r' parallèles :',
           r'je compare deux angles alternes-internes : s\'ils ont la même mesure, elles sont parallèles',
           _M5_AUTRES,
           [r'Une figure peut tromper : on ne conclut pas « à l\'œil ».',
            r'Par la réciproque de la propriété, deux angles alternes-internes de même mesure prouvent que'
            r' les droites sont parallèles. Un seul angle ne suffit pas : il faut en comparer deux.'],
           r'Quelle propriété parle de deux angles et de droites parallèles ?'),
     choix(r'Les droites $(d)$ et $(d\')$ sont coupées par une sécante. Pour savoir si elles sont'
           r' parallèles :',
           r'je compare deux angles correspondants : s\'ils ont la même mesure, elles sont parallèles',
           _M5_AUTRES,
           [r'Une figure peut tromper : on ne conclut pas « à l\'œil ».',
            r'Par la réciproque de la propriété, deux angles correspondants de même mesure prouvent que les'
            r' droites sont parallèles. Un seul angle ne suffit pas : il faut en comparer deux.'],
           r'Quelle propriété parle de deux angles et de droites parallèles ?')],
    specs_choix(0, 'comparer deux alternes-internes', ['à l\'œil', 'somme 180', 'un seul angle'])
    + specs_choix(1, 'comparer deux correspondants', ['à l\'œil', 'somme 180', 'un seul angle']),
    'Choix : comparer deux angles alternes-internes ou correspondants ; pièges : à l\'œil, somme de'
    ' 180°, un seul angle', intent='method', delay=30))

P_DIRECTE = (r'si deux droites parallèles sont coupées par une sécante, alors les angles alternes-internes'
             r' ont la même mesure')
P_RECIPROQUE = (r'si deux angles alternes-internes ont la même mesure, alors les droites sont parallèles')
P_SYM = r'la symétrie centrale conserve les angles'
ajouter('17-M6-methode-quelle-propriete-paralleles', modele(
    'Méthode : quelle propriété des angles et des parallèles utiliser', '5-057', N_PAR,
    [choix(r'On sait que $(d)$ et $(d\')$ sont parallèles, et on cherche la mesure d\'un angle'
           r' alterne-interne. La propriété à utiliser :',
           P_DIRECTE,
           [P_RECIPROQUE, P_SYM, r'deux angles alternes-internes sont toujours supplémentaires'],
           [r'On **sait** que les droites sont parallèles, on **cherche** un angle : la propriété part des'
            r' parallèles et conclut sur les angles.',
            r'La réciproque fait l\'inverse : elle part des angles pour prouver le parallélisme.'],
           r'Qu\'est-ce qu\'on sait ? Qu\'est-ce qu\'on cherche ?'),
     choix(r'On sait que deux angles alternes-internes ont la même mesure, et on veut prouver que $(d)$ et'
           r' $(d\')$ sont parallèles. La propriété à utiliser :',
           P_RECIPROQUE,
           [P_DIRECTE, P_SYM, r'deux droites qui ne se coupent pas sur la figure sont parallèles'],
           [r'On **sait** que deux angles sont égaux, on **veut prouver** le parallélisme : c\'est la'
            r' réciproque, qui part des angles et conclut sur les droites.',
            r'Des droites qui ne se coupent pas sur la figure peuvent se couper plus loin.'],
           r'Qu\'est-ce qu\'on sait ? Qu\'est-ce qu\'on veut prouver ?')],
    specs_choix(0, 'propriété directe', ['réciproque', 'symétrie', 'supplémentaires'])
    + specs_choix(1, 'réciproque', ['directe', 'symétrie', 'pas de point commun sur la figure']),
    'Choix : la propriété directe pour trouver un angle, la réciproque pour prouver le parallélisme ;'
    ' pièges : l\'autre propriété, la symétrie centrale', intent='method', delay=30))

M_A4_EGAL = ('L\'angle rouge n\'est pas l\'angle égal à l\'angle bleu : il forme un angle plat avec lui. Il'
             ' mesure 180 degrés moins cet angle.')
M_A4_COMPL = ('Ces deux angles forment un angle plat, pas un angle droit : on retire de 180 degrés, pas de 90'
              ' degrés.')
M_A4_TOUR = 'Ces deux angles forment un angle plat (180 degrés), pas un tour complet.'
LABEL_ROUGE = ('texte(-3*cos({{a}})/sin({{a}}) - 1.4*sin({{a}}/2), -1.5 + 1.4*cos({{a}}/2), "?",'
               ' couleur="rouge")')


def _a4(q):
    if q == 1:
        bleu = [('D1, E, F', 'bleu')]
        texte_b = 'texte(-1.4*cos({{a}}/2), 1.5 - 1.4*sin({{a}}/2), "{{a}}°", couleur="bleu")'
        nom, egal = 'alternes-internes', 'alterne-interne avec l\'angle bleu'
    else:
        bleu = [('D2, E, T1', 'bleu')]
        texte_b = 'texte(1.4*cos({{a}}/2), 1.5 + 1.4*sin({{a}}/2), "{{a}}°", couleur="bleu")'
        nom, egal = 'correspondants', 'correspondant à l\'angle bleu'
    fig = fig_secante('{{a}}', bleu, [('E, F, G1', 'rouge')], [texte_b, LABEL_ROUGE],
                      'Deux droites parallèles (d) et (d\') coupées par une sécante ; un angle bleu de {{a}}'
                      ' degrés et un angle rouge, voisin de l\'angle ' + egal + '.')
    return saisie(
        r'Les droites $(d)$ et $(d\')$ sont **parallèles**.' + fig + '\n\n'
        + r'L\'angle rouge mesure $?^\circ$.',
        '{{eval:180-a}}', lambda t: 180 - t['a'],
        [Err('{{a}}', M_A4_EGAL, 'angle égal', lambda t: t['a']),
         Err('{{eval:360-a}}', M_A4_TOUR, 'tour complet', lambda t: 360 - t['a']),
         Err('{{eval:90-a}}', M_A4_COMPL, 'complémentaire', lambda t: 90 - t['a'],
             garde=(lambda t: t['a'] < 90 and t['a'] != 45, '(a-45)*(a-45)*(90-a)>0'), repli=0)],
        [r'Les droites sont parallèles : l\'angle de $(d\')$ ' + egal + r' mesure aussi ${{a}}^\circ$'
         r' (angles ' + nom + r').',
         r'L\'angle rouge et cet angle forment un angle plat : l\'angle rouge mesure'
         r' $180^\circ - {{a}}^\circ = \textcolor{{{color:primary.0}}}{{{eval:180-a}}^\circ}$.'],
        r'Quel angle de la figure, en bas, mesure aussi ${{a}}^\circ$ ? Que forme-t-il avec l\'angle'
        r' rouge ?',
        [('u', '40..80'), ('g', '1..2'), ('a', 'eval:u+60*(g-1)')],
        [('a', list(R(40, 80)) + list(R(100, 140)))], lambda t: True)


def _a4_complet(t):
    g = 1 if t['a'] <= 80 else 2
    return {'u': t['a'] - 60 * (g - 1), 'g': g, 'a': t['a']}


_a4_0, _a4_0s = _a4(1)
_a4_1, _a4_1s = _a4(2)
ajouter('18-A4-angle-supplementaire-alterne-correspondant', modele(
    'Un angle supplémentaire d\'un angle alterne-interne ou correspondant', '5-057', N_PAR, [_a4_0, _a4_1],
    _a4_0s(0, _a4_complet) + _a4_1s(1, _a4_complet),
    'Saisie : (d) // (d\'), angle rouge voisin de l\'angle alterne-interne ou correspondant égal à l\'angle'
    ' bleu → 180 − a ; erreurs : a, 360 − a, 90 − a', delay=45))

ajouter('19-P2-probleme-paralleles-en-situation', modele(
    'Problème : des droites parallèles en situation', '5-057', N_PAR,
    [choix(r'Deux rails sont coupés par une traverse posée en biais. Sami mesure deux angles'
           r' alternes-internes : ${{a}}^\circ$ et ${{eval:a+w}}^\circ$. Les rails sont-ils parallèles ?',
           r'non : les angles alternes-internes n\'ont pas la même mesure',
           [r'oui : les deux angles sont presque égaux', r'oui : des rails sont toujours parallèles',
            r'on ne peut pas savoir'],
           [r'Si les rails étaient parallèles, les angles alternes-internes auraient exactement la même'
            r' mesure.',
            r'${{a}}^\circ \neq {{eval:a+w}}^\circ$ : les rails ne sont pas parallèles, ils finiront par se'
            r' rapprocher.'],
           r'Que dit la propriété des droites parallèles sur ces angles ?', [('a', '50..80'), ('w', '2..5')]),
     choix(r'Deux étagères parallèles sont fixées sur un montant incliné. La première fait avec le montant'
           r' un angle de ${{a}}^\circ$, au-dessus de l\'étagère et à droite du montant. Quel angle fait la'
           r' seconde, au même endroit ?',
           r'${{a}}^\circ$',
           [r'${{eval:180-a}}^\circ$', r'${{eval:90-a}}^\circ$', r'on ne peut pas savoir'],
           [r'Les deux étagères sont parallèles, le montant est une sécante.',
            r'Les deux angles sont **correspondants** : ils ont la même mesure, ${{a}}^\circ$.'],
           r'Les deux angles sont-ils alternes-internes ou correspondants ?', [('a', '50..80')], ['a!=60']),
     choix(r'Deux rues sont coupées par une avenue. Avec l\'avenue, elles font deux angles correspondants'
           r' de ${{a}}^\circ$ chacun. Que peut-on dire des deux rues ?',
           r'elles sont parallèles',
           [r'elles sont perpendiculaires à l\'avenue', r'elles se coupent', r'on ne peut rien dire'],
           [r'Les deux angles correspondants ont la même mesure.',
            r'Par la réciproque de la propriété, les deux rues sont parallèles.'],
           r'Que prouvent deux angles correspondants de même mesure ?', [('a', '40..80')])],
    specs_choix(0, 'non parallèles', ['presque égaux', 'toujours', 'on ne sait pas'], {'a': 62, 'w': 3})
    + specs_choix(1, 'même angle', ['180 − a', '90 − a', 'on ne sait pas'], {'a': 65})
    + specs_choix(2, 'parallèles', ['perpendiculaires', 'se coupent', 'rien'], {'a': 55}),
    'Choix : rails (angles alternes-internes différents), étagères (angle correspondant), rues (réciproque)',
    delay=40))


# =============================================================================================
# Étapes à ranger : ordre affiché relevé par ranger-attendus.ts sous les variables des specs
# =============================================================================================

ORDRES = {
    'M1': {0: (['2', '0', '1'], {})},
}


def poser_specs_ranger():
    for nom, m in MODELES:
        if nom.startswith('03-M1'):
            m['testSpecs'] = sum((specs_ranger(vi, o, v) for vi, (o, v) in ORDRES['M1'].items() if o), [])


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
    ancien = {}
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
    if 'id' in ancien:
        m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


controler()
poser_specs_ranger()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
