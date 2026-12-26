"""Écrit les 26 modèles neufs du chantier series-5e-parallelogrammes (5e, « Le parallélogramme et les
aires ») dans scripts/questions/5e-series-parallelogrammes/.

Phase 0 validée par David le 2026-12-20 : docs/wip/series-5e-parallelogrammes-progress.md, section
« Lot des modèles : phase 0 », groupes A à G (C1 à C9, M1 à M9, A1 à A4, P1 à P4).

Formes (comme les lots series-5e-symetrie et series-5e-triangles) :
- Cours : cartes (C1, C3, C5, C7 : `courseCard`) et vrai/faux (`melanger: non`, Vrai = 0, Faux = 1).
- Méthodes : choix SIMPLE (bonne proposition en premier, index 0) ou étapes à ranger (ordre affiché relevé
  par scripts/questions/ranger-attendus.ts).
- Applications et Problèmes à saisie : erreurs prévues vérifiées par script sur TOUS les tirages ;
  P1 et P2 à choix.
Un coup de pouce par variation, qui ne donne jamais la réponse. Figures : on ne se fie qu'aux codages ;
hauteurs en pointillés avec l'angle droit.

Usage : python3 docs/wip/questions/series-5e-parallelogrammes.py scripts/questions/5e-series-parallelogrammes
"""
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_PARA = 'Géométrie > Figures planes > parallélogrammes'
N_AIRE_PARA = 'Grandeurs et mesures > Aires > parallélogramme'
N_AIRES = 'Grandeurs et mesures > Aires'
N_CONV = 'Grandeurs et mesures > Aires > unités et conversions'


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


def crochets(msg):
    """Écriture que rend `question:specs` : `$[AB]$` → `$\\left[ AB \\right]$`, `$(AB)$` →
    `$\\left( AB \\right)$` (le modèle garde
    l'écriture source ; seule la spec recopie le message obtenu)."""
    msg = re.sub(r'\$\[([A-Z]+)\]\$', r'$\\left[ \1 \\right]$', msg)
    return re.sub(r'\$\(([A-Z]+)\)\$', r'$\\left( \1 \\right)$', msg)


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
                            tape(e['val'](t)), 'incorrect', complet(t), crochets(e['msg'])))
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

def figure(fenetre, description, lignes):
    return ('\n\n```figure\nfenetre: ' + fenetre + '\ngrille: non\ndescription: ' + description
            + '\n---\n' + '\n'.join(lignes) + '\n```')


# Parallélogramme ABCD de référence, et son centre O
PARA = ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(5, 0, etiquette="bas-droite")',
        'C = point(6.5, 3, etiquette="haut-droite")', 'D = point(1.5, 3, etiquette="haut-gauche")',
        'polygone(A, B, C, D)']
DIAG = ['segment(A, C)', 'segment(B, D)', 'O = point(3.25, 1.5, etiquette="bas")']
CODE_COTES = ['marque_segment(A, B)', 'marque_segment(D, C)', 'marque_segment(A, D, traits=2)',
              'marque_segment(B, C, traits=2)']
CODE_DIAG = ['marque_segment(A, O)', 'marque_segment(O, C)', 'marque_segment(B, O, traits=2)',
             'marque_segment(O, D, traits=2)']
F_PARA = '-1 ; 7.5 ; -1 ; 4'

FIG_COTES = figure(F_PARA, 'Un parallélogramme ABCD ; AB = DC (un trait) et AD = BC (deux traits).',
                   PARA + CODE_COTES)
FIG_DIAG = figure(F_PARA, 'Un parallélogramme ABCD et ses diagonales, qui se coupent en O ; OA = OC (un'
                  ' trait) et OB = OD (deux traits).', PARA + DIAG + CODE_DIAG)
FIG_DIAG_NU = figure(F_PARA, 'Un parallélogramme ABCD et ses diagonales [AC] et [BD], qui se coupent en'
                     ' O. La figure n\'est pas en vraie grandeur.', PARA + DIAG)
FIG_QUAD_DIAG = figure(F_PARA, 'Un quadrilatère ABCD et ses diagonales, qui se coupent en O ; OA = OC (un'
                       ' trait) et OB = OD (deux traits).', PARA + DIAG + CODE_DIAG)
FIG_QUAD_COTES = figure(F_PARA, 'Un quadrilatère ABCD non croisé ; AB = DC (un trait) et AD = BC (deux'
                        ' traits).', PARA + CODE_COTES)
FIG_QUAD_NU = figure(F_PARA, 'Un quadrilatère ABCD, sans codage.', PARA)

FIG_RECT_LOS = figure(
    '-1 ; 14 ; -2.6 ; 4.5',
    'À gauche, un rectangle ABCD et ses diagonales, codées de même longueur : O est leur milieu. À droite,'
    ' un losange EFGH et ses diagonales, perpendiculaires en I.',
    ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(6, 0, etiquette="bas-droite")',
     'C = point(6, 3.5, etiquette="haut-droite")', 'D = point(0, 3.5, etiquette="haut-gauche")',
     'polygone(A, B, C, D)', 'angle(B, A, D, marque="carre")', 'segment(A, C)', 'segment(B, D)',
     'O = point(3, 1.75, etiquette="bas")', 'marque_segment(A, O)', 'marque_segment(O, C)',
     'marque_segment(B, O)', 'marque_segment(O, D)',
     'E = point(8, 0.9, etiquette="gauche")', 'F = point(10.5, -0.8, etiquette="bas")',
     'G = point(13, 0.9, etiquette="droite")', 'H = point(10.5, 2.6, etiquette="haut")',
     'polygone(E, F, G, H)', 'marque_segment(E, F)', 'marque_segment(F, G)', 'marque_segment(G, H)',
     'marque_segment(H, E)', 'segment(E, G)', 'segment(F, H)',
     'I = point(10.5, 0.9, etiquette="haut-droite")', 'angle(G, I, H, marque="carre")'])

FIG_RECT = figure(
    '-1 ; 7 ; -1 ; 4.5',
    'Un rectangle ABCD, un angle droit codé, et ses diagonales [AC] et [BD], qui se coupent en O. La'
    ' figure n\'est pas en vraie grandeur.',
    ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(6, 0, etiquette="bas-droite")',
     'C = point(6, 3.5, etiquette="haut-droite")', 'D = point(0, 3.5, etiquette="haut-gauche")',
     'polygone(A, B, C, D)', 'angle(B, A, D, marque="carre")', 'segment(A, C)', 'segment(B, D)',
     'O = point(3, 1.75, etiquette="bas")'])

FIG_LOSANGE = figure(
    '-1 ; 6 ; -2.6 ; 2.6',
    'Un losange ABCD : ses quatre côtés sont codés de même longueur.',
    ['A = point(0, 0, etiquette="gauche")', 'B = point(2.5, -1.6, etiquette="bas")',
     'C = point(5, 0, etiquette="droite")', 'D = point(2.5, 1.6, etiquette="haut")',
     'polygone(A, B, C, D)', 'marque_segment(A, B)', 'marque_segment(B, C)', 'marque_segment(C, D)',
     'marque_segment(D, A)'])


def fig_longueurs_a1(diagonales):
    if diagonales:
        return figure(
            '-1 ; 8.5 ; -1 ; 4',
            'Un parallélogramme ABCD et ses diagonales, qui se coupent en O ; les longueurs OA et OB sont'
            ' marquées. La figure n\'est pas en vraie grandeur.',
            ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(6, 0, etiquette="bas-droite")',
             'C = point(7.5, 3, etiquette="haut-droite")', 'D = point(1.5, 3, etiquette="haut-gauche")',
             'polygone(A, B, C, D)', 'segment(A, C)', 'segment(B, D)',
             'O = point(3.75, 1.5, etiquette="haut")',
             'texte(2.2, 0.45, "{{m}} cm")', 'texte(5.5, 1.1, "{{n}} cm")'])
    return figure(
        '-1.8 ; 8.5 ; -1.2 ; 4',
        'Un parallélogramme ABCD ; les longueurs AB et AD sont marquées. La figure n\'est pas en vraie'
        ' grandeur.',
        ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(6, 0, etiquette="bas-droite")',
         'C = point(7.5, 3, etiquette="haut-droite")', 'D = point(1.5, 3, etiquette="haut-gauche")',
         'polygone(A, B, C, D)', 'texte(3, -0.55, "{{a}} cm")', 'texte(-0.4, 1.9, "{{b}} cm")'])


def fig_aire_para(textes, description, hauteur_dans_le_texte=True):
    """Parallélogramme ABCD, base [AB] en bas, hauteur [DH] en pointillés bleus ; `textes` =
    (AB, AD, DH), chacun pouvant être vide."""
    ab, ad, dh = textes
    lignes = ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(7, 0, etiquette="bas-droite")',
              'C = point(9.5, 4, etiquette="haut-droite")', 'D = point(2.5, 4, etiquette="haut-gauche")',
              'polygone(A, B, C, D)', 'H = point(2.5, 0, etiquette="bas")',
              'segment(D, H, couleur="bleu", trait="pointilles", epaisseur=2)',
              'angle(B, H, D, marque="carre")']
    for x, y, t in [(4.75, -0.6, ab), (0.45, 2.4, ad), (3.2, 2, dh)]:
        if t:
            lignes.append(f'texte({x}, {y}, "{t}")')
    return figure('-1.2 ; 10.5 ; -1.2 ; 4.8', description, lignes)


FIG_AIRE_AUTRE = figure(
    '-1.2 ; 10.5 ; -1.2 ; 4.8',
    'Un parallélogramme ABCD ; les longueurs AB et AD sont marquées, ainsi que la hauteur [BK] issue de B,'
    ' perpendiculaire à (AD), en pointillés. La figure n\'est pas en vraie grandeur.',
    ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(7, 0, etiquette="bas-droite")',
     'C = point(9.5, 4, etiquette="haut-droite")', 'D = point(2.5, 4, etiquette="haut-gauche")',
     'polygone(A, B, C, D)', 'K = point(1.97, 3.15, etiquette="gauche")',
     'segment(B, K, couleur="bleu", trait="pointilles", epaisseur=2)', 'angle(A, K, B, marque="carre")',
     'texte(3.5, -0.6, "{{b}}")', 'texte(0.55, 1.75, "{{s}}")', 'texte(4.9, 2.0, "{{g}}")'])

FIG_COURS_AIRE = figure(
    '-1 ; 9 ; -1 ; 4.4',
    'Un parallélogramme ABCD ; la base [AB] et la hauteur associée [DH], perpendiculaire à (AB), en'
    ' pointillés bleus. Le triangle AHD est colorié.',
    ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(6, 0, etiquette="bas-droite")',
     'C = point(8, 3.5, etiquette="haut-droite")', 'D = point(2, 3.5, etiquette="haut-gauche")',
     'polygone(A, B, C, D)', 'H = point(2, 0, etiquette="bas")',
     'polygone(A, H, D, remplissage="orange")',
     'segment(D, H, couleur="bleu", trait="pointilles", epaisseur=2)', 'angle(B, H, D, marque="carre")',
     'texte(4, -0.6, "base")', 'texte(3.3, 1.75, "hauteur")'])

FIG_M7_DEDANS = figure(
    '-1 ; 9 ; -1 ; 4.4',
    'Un parallélogramme ABCD ; la hauteur [DH], perpendiculaire à (AB), est en pointillés bleus, avec H'
    ' sur [AB].',
    ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(6, 0, etiquette="bas-droite")',
     'C = point(8, 3.5, etiquette="haut-droite")', 'D = point(2, 3.5, etiquette="haut-gauche")',
     'polygone(A, B, C, D)', 'H = point(2, 0, etiquette="bas")',
     'segment(D, H, couleur="bleu", trait="pointilles", epaisseur=2)', 'angle(B, H, D, marque="carre")'])

FIG_M7_DEHORS = figure(
    '-1 ; 8 ; -2.8 ; 4.8',
    'Un parallélogramme ABCD ; la hauteur [AK] issue de A, perpendiculaire à (BC), est en pointillés'
    ' bleus : K est sur le prolongement de [CB], au-delà de B.',
    ['A = point(0, 0, etiquette="gauche")', 'B = point(4, 0, etiquette="bas-droite")',
     'C = point(7, 4, etiquette="haut-droite")', 'D = point(3, 4, etiquette="haut-gauche")',
     'polygone(A, B, C, D)', 'K = point(2.56, -1.92, etiquette="bas")', 'segment(B, K, trait="pointilles")',
     'segment(A, K, couleur="bleu", trait="pointilles", epaisseur=2)', 'angle(A, K, B, marque="carre")'])


# =============================================================================================
# A. Côtés et diagonales d'un parallélogramme (5-067, 5-069)
# =============================================================================================

ajouter('01-C1-cours-carte-parallelogramme', modele(
    'Cours : le parallélogramme', '5-067', N_PARA,
    [carte_v(r'Qu\'est-ce qu\'un parallélogramme ? Que sait-on de ses côtés et de ses diagonales ?',
             [r'Un **parallélogramme** est un quadrilatère dont les côtés opposés sont **parallèles** deux à'
              r' deux : $(AB) \parallel (DC)$ et $(AD) \parallel (BC)$.',
              r'Ses côtés opposés ont la **même longueur** : $AB = DC$ et $AD = BC$.' + FIG_COTES,
              r'Ses diagonales se coupent en leur **milieu** $O$ : $OA = OC$ et $OB = OD$.' + FIG_DIAG,
              r'Ce point $O$ est le **centre de symétrie** du parallélogramme : le symétrique de $A$ par'
              r' rapport à $O$ est $C$, celui de $B$ est $D$.'],
             r'Pense aux côtés opposés, puis au point où se coupent les diagonales.')],
    [], 'Carte de cours : définition, côtés opposés de même longueur, diagonales qui se coupent en leur'
    ' milieu, centre de symétrie ; figures codées', intent='course', carte=True))

ajouter('02-C2-vrai-faux-cotes-diagonales-parallelogramme', modele(
    'Cours : vrai ou faux sur les côtés et les diagonales d\'un parallélogramme', '5-069', N_PARA,
    [vrai_faux(r'Les diagonales d\'un parallélogramme ont toujours la même longueur.', False,
               [r'Les diagonales d\'un parallélogramme se coupent en leur **milieu**, mais elles n\'ont pas'
                r' en général la même longueur.',
                r'Seul le parallélogramme qui est un **rectangle** a des diagonales de même longueur.'],
               r'Dessine un parallélogramme très « penché » et compare ses diagonales.'),
     vrai_faux(r'Dans un parallélogramme, les côtés opposés ont la même longueur.', True,
               [r'Dans le parallélogramme $ABCD$ : $AB = DC$ et $AD = BC$.'],
               r'Pense aux côtés $[AB]$ et $[DC]$ d\'un parallélogramme $ABCD$.'),
     vrai_faux(r'Le point où se coupent les diagonales d\'un parallélogramme est son centre de symétrie.',
               True,
               [r'Les diagonales se coupent en leur milieu $O$ : $C$ est le symétrique de $A$ par rapport à'
                r' $O$, et $D$ celui de $B$.',
                r'Le parallélogramme est donc son propre symétrique : $O$ est son **centre de symétrie**.'],
               r'Où sont $A$ et $C$ par rapport au point $O$ ?'),
     vrai_faux(r'Dans un parallélogramme, deux côtés consécutifs ont toujours la même longueur.', False,
               [r'Ce sont les côtés **opposés** qui ont la même longueur : $AB = DC$, mais $AB$ et $AD$ sont'
                r' en général différents.',
                r'Un parallélogramme dont deux côtés consécutifs ont la même longueur est un **losange**.'],
               r'Pense à un rectangle long et étroit.')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : diagonales de même longueur, côtés opposés égaux, centre de symétrie, côtés consécutifs'
    ' égaux', intent='course', delay=20))

P_COTES = r'Les côtés opposés d\'un parallélogramme ont la même longueur.'
P_MILIEU = r'Les diagonales d\'un parallélogramme se coupent en leur milieu.'
P_DIAG_EG = r'Les diagonales d\'un parallélogramme ont la même longueur.'
P_CONSEC = r'Deux côtés consécutifs d\'un parallélogramme ont la même longueur.'
P_MESURE = r'On mesure la longueur cherchée sur la figure.'
PIEGES_M1 = (r'Les diagonales d\'un parallélogramme n\'ont pas, en général, la même longueur ; deux côtés'
             r' consécutifs non plus. Et une mesure sur une figure n\'est jamais une preuve.')
_m1_enonce = r'$ABCD$ est un parallélogramme de centre $O$.' + FIG_DIAG_NU
ajouter('03-M1-methode-propriete-pour-une-longueur', modele(
    'Méthode : quelle propriété du parallélogramme pour une longueur', '5-069', N_PARA,
    [choix(_m1_enonce + '\n\nOn connaît $AB$ et on cherche $CD$. Quelle propriété utilise-t-on ?',
           P_COTES, [P_DIAG_EG, P_CONSEC, P_MESURE],
           [r'$[AB]$ et $[CD]$ sont deux côtés **opposés** : $CD = AB$.', PIEGES_M1],
           r'Les côtés $[AB]$ et $[CD]$ sont-ils opposés ou consécutifs ?'),
     choix(_m1_enonce + '\n\nOn connaît $OA$ et on cherche $OC$. Quelle propriété utilise-t-on ?',
           P_MILIEU, [P_DIAG_EG, P_CONSEC, P_MESURE],
           [r'$O$ est le milieu de la diagonale $[AC]$ : $OC = OA$.', PIEGES_M1],
           r'Où est le point $O$ sur la diagonale $[AC]$ ?'),
     choix(_m1_enonce + '\n\nOn connaît $OB$ et on cherche $BD$. Quelle propriété utilise-t-on ?',
           P_MILIEU, [P_DIAG_EG, P_CONSEC, P_MESURE],
           [r'$O$ est le milieu de la diagonale $[BD]$ : $BD = 2 \times OB$.', PIEGES_M1],
           r'Où est le point $O$ sur la diagonale $[BD]$ ?')],
    specs_choix(0, 'côtés opposés', ['diagonales égales', 'côtés consécutifs', 'mesurer'])
    + specs_choix(1, 'milieu des diagonales', ['diagonales égales', 'côtés consécutifs', 'mesurer'])
    + specs_choix(2, 'milieu des diagonales', ['diagonales égales', 'côtés consécutifs', 'mesurer']),
    'Choix : la propriété pour CD (côtés opposés), OC et BD (milieu des diagonales) ; pièges : diagonales'
    ' de même longueur, côtés consécutifs égaux, mesurer', intent='method', delay=30))

M_A1_DEUX = 'Tu as additionné deux côtés seulement : le parallélogramme a quatre côtés, deux de longueur'\
    ' $AB$ et deux de longueur $AD$.'
M_A1_4A = 'Tu as compté quatre côtés de même longueur que $AB$ : seuls les côtés opposés ont la même'\
    ' longueur, et $AD$ n\'est pas égal à $AB$.'
M_A1_PROD = 'Tu as multiplié les deux longueurs : le périmètre est la somme des longueurs des quatre côtés.'
M_A1_OA = 'Tu as donné $OA$ : $O$ est le milieu de $[AC]$, donc $AC$ est le double de $OA$.'
M_A1_2OB = 'Tu as doublé $OB$ : c\'est la moitié de l\'autre diagonale, $[BD]$. Pour $AC$, il faut doubler'\
    ' $OA$.'
M_A1_SOMME = 'Tu as additionné $OA$ et $OB$ : la diagonale $[AC]$ est formée de $[OA]$ et de $[OC]$, et'\
    ' $OC = OA$.'
_a1_0, _a1_0s = saisie(
    r'$ABCD$ est un parallélogramme.' + fig_longueurs_a1(False)
    + '\n\nPérimètre de $ABCD$ $= ?$ cm',
    '{{eval:2*a+2*b}}', lambda t: 2 * t['a'] + 2 * t['b'],
    [Err('{{eval:a+b}}', M_A1_DEUX, 'a + b', lambda t: t['a'] + t['b']),
     Err('{{eval:4*a}}', M_A1_4A, '4a', lambda t: 4 * t['a']),
     Err('{{eval:a*b}}', M_A1_PROD, 'a × b', lambda t: t['a'] * t['b'])],
    [r'Les côtés opposés d\'un parallélogramme ont la même longueur : $CD = AB = {{a}}$ cm et $BC = AD ='
     r' {{b}}$ cm.',
     r'Périmètre : ${{a}} + {{b}} + {{a}} + {{b}} = \textcolor{{{color:primary.0}}}{{{eval:2*a+2*b}}}$ cm.'],
    r'Combien mesurent les côtés $[CD]$ et $[BC]$ ?',
    [('a', '6..12'), ('b', '5..9')], [('a', R(6, 12)), ('b', R(5, 9))], lambda t: t['b'] < t['a'],
    ['b<a'])
_a1_1, _a1_1s = saisie(
    r'$ABCD$ est un parallélogramme de centre $O$, avec $OA = {{m}}$ cm et $OB = {{n}}$ cm.'
    + fig_longueurs_a1(True) + '\n\n$AC = ?$ cm',
    '{{eval:2*m}}', lambda t: 2 * t['m'],
    [Err('{{m}}', M_A1_OA, 'OA recopié', lambda t: t['m']),
     Err('{{eval:2*n}}', M_A1_2OB, '2 × OB', lambda t: 2 * t['n']),
     Err('{{eval:m+n}}', M_A1_SOMME, 'OA + OB', lambda t: t['m'] + t['n'])],
    [r'Les diagonales d\'un parallélogramme se coupent en leur milieu : $O$ est le milieu de $[AC]$, donc'
     r' $OC = OA = {{m}}$ cm.',
     r'$AC = 2 \times {{m}} = \textcolor{{{color:primary.0}}}{{{eval:2*m}}}$ cm. La longueur $OB$ ne sert'
     r' pas.'],
    r'Où est le point $O$ sur la diagonale $[AC]$ ?',
    [('m', '3..9'), ('n', '2..8')], [('m', R(3, 9)), ('n', R(2, 8))],
    lambda t: t['m'] != t['n'] and t['m'] != 2 * t['n'], ['m!=n', 'm!=2*n'])
ajouter('04-A1-longueurs-dans-un-parallelogramme', modele(
    'Longueurs dans un parallélogramme', '5-069', N_PARA, [_a1_0, _a1_1],
    _a1_0s(0, lambda t: {'a': t['a'], 'b': t['b']}) + _a1_1s(1, lambda t: {'m': t['m'], 'n': t['n']}),
    'Saisie sur figure : périmètre connaissant AB et AD (erreurs : a + b, 4a, a × b) ; AC connaissant OA,'
    ' OB en trop (erreurs : OA, 2 × OB, OA + OB)', delay=45))


# =============================================================================================
# B. Construire un parallélogramme (5-068, 5-133)
# =============================================================================================

ajouter('05-M2-methode-placer-quatrieme-sommet', modele(
    'Méthode : placer le quatrième sommet d\'un parallélogramme', '5-068', N_PARA,
    [choix(r'On a placé trois points $A$, $B$ et $C$ non alignés. On veut placer $D$ pour que $ABCD$ soit'
           r' un parallélogramme, au compas.' + '\n\n' + r'Comment place-t-on $D$ ?',
           r'On reporte $AB$ depuis $C$ et $BC$ depuis $A$ : $DC = AB$ et $AD = BC$, du côté opposé à $B$.',
           [r'On prend $D$ symétrique de $B$ par rapport à la droite $(AC)$.',
            r'On reporte $BC$ depuis $C$ et $AB$ depuis $A$ : $DC = BC$ et $AD = AB$.',
            r'On place le milieu $O$ de $[AB]$, puis $D$ symétrique de $C$ par rapport à $O$.'],
           [r'Dans $ABCD$, les côtés opposés ont la même longueur : $DC = AB$ et $AD = BC$. Les deux arcs'
            r' de cercle se coupent en $D$.',
            r'La symétrie par rapport à $(AC)$ donne un quadrilatère qui n\'est pas, en général, un'
            r' parallélogramme. Avec $DC = BC$ et $AD = AB$, ce sont des côtés **consécutifs** qui sont'
            r' égaux. Le milieu de $[AB]$ donne le parallélogramme $ACBD$, pas $ABCD$.'],
           r'Dans $ABCD$, quels côtés sont opposés à $[AB]$ et à $[BC]$ ?'),
     choix(r'On a placé trois points $A$, $B$ et $C$ non alignés. On veut placer $D$ pour que $ABCD$ soit'
           r' un parallélogramme, avec le milieu des diagonales.' + '\n\n' + r'Comment place-t-on $D$ ?',
           r'On place le milieu $O$ de $[AC]$, puis $D$ symétrique de $B$ par rapport à $O$.',
           [r'On prend $D$ symétrique de $B$ par rapport à la droite $(AC)$.',
            r'On reporte $BC$ depuis $C$ et $AB$ depuis $A$ : $DC = BC$ et $AD = AB$.',
            r'On place le milieu $O$ de $[AB]$, puis $D$ symétrique de $C$ par rapport à $O$.'],
           [r'Les diagonales de $ABCD$ sont $[AC]$ et $[BD]$ : elles doivent avoir le même milieu $O$.'
            r' $D$ est donc le symétrique de $B$ par rapport au milieu de $[AC]$.',
            r'La symétrie par rapport à la **droite** $(AC)$ n\'est pas la symétrie par rapport au point'
            r' $O$. Avec $DC = BC$, ce sont des côtés consécutifs qui sont égaux. Le milieu de $[AB]$ donne'
            r' le parallélogramme $ACBD$, pas $ABCD$.'],
           r'Quelles sont les diagonales de $ABCD$ ?')],
    specs_choix(0, 'DC = AB et AD = BC', ['symétrie axiale', 'DC = BC', 'milieu de [AB]'])
    + specs_choix(1, 'symétrique de B par rapport au milieu de [AC]',
                  ['symétrie axiale', 'DC = BC', 'milieu de [AB]']),
    'Choix : placer D au compas (DC = AB, AD = BC) ou par le milieu de [AC] ; pièges : symétrie par'
    ' rapport à (AC), DC = BC, milieu de [AB]', intent='method', delay=40))

_m3 = modele(
    'Méthode : construire un parallélogramme par ses diagonales', '5-133', N_PARA,
    [ranger(r'On connaît deux sommets consécutifs $A$ et $B$ d\'un parallélogramme $ABCD$ et son centre'
            r' $O$. Range les étapes de la construction dans l\'ordre.',
            [r'Placer les points $A$, $B$ et $O$.',
             r'Tracer les demi-droites $[AO)$ et $[BO)$.',
             r'Au compas, placer $C$ sur $[AO)$ avec $OC = OA$, et $D$ sur $[BO)$ avec $OD = OB$.',
             r'Tracer les côtés $[AB]$, $[BC]$, $[CD]$ et $[DA]$.'],
            [r'$O$ est le centre : c\'est le milieu des deux diagonales $[AC]$ et $[BD]$.',
             r'$C$ est donc sur la demi-droite $[AO)$, au-delà de $O$, avec $OC = OA$ ; de même $D$ sur'
             r' $[BO)$ avec $OD = OB$.',
             r'Les diagonales ont alors le même milieu $O$ : $ABCD$ est un parallélogramme, il ne reste qu\'à'
             r' tracer ses côtés.'],
            r'Où sont $C$ et $D$ par rapport au point $O$ ?')],
    [], 'Étapes à ranger : placer A, B, O ; demi-droites [AO) et [BO) ; C et D au compas ; tracer les'
    ' côtés', intent='method', delay=40)
ajouter('06-M3-methode-construire-par-les-diagonales', _m3)


# =============================================================================================
# C. Reconnaître un parallélogramme (5-070)
# =============================================================================================

ajouter('07-C3-cours-carte-prouver-parallelogramme', modele(
    'Cours : prouver qu\'un quadrilatère est un parallélogramme', '5-070', N_PARA,
    [carte_v(r'Comment prouver qu\'un quadrilatère est un parallélogramme ?',
             [r'On ne mesure pas : on s\'appuie seulement sur les **codages** de la figure et sur l\'énoncé.',
              r'Un quadrilatère est un parallélogramme si ses côtés opposés sont **parallèles** deux à deux'
              r' (c\'est la définition) ; ou si, **non croisé**, ses côtés opposés ont la **même longueur**'
              r' deux à deux ; ou si ses diagonales ont le **même milieu**.' + FIG_QUAD_DIAG,
              r'On rédige en trois temps. **On sait que** $O$ est le milieu de $[AC]$ et de $[BD]$. **Or**,'
              r' si les diagonales d\'un quadrilatère ont le même milieu, c\'est un parallélogramme.'
              r' **Donc** $ABCD$ est un parallélogramme.'],
             r'Pense aux côtés opposés, puis aux diagonales.')],
    [], 'Carte de cours : trois façons de prouver un parallélogramme (définition, côtés opposés égaux non'
    ' croisé, diagonales de même milieu), codages seulement, rédaction On sait que, Or, Donc',
    intent='course', carte=True))

ajouter('08-C4-vrai-faux-reconnaitre-parallelogramme', modele(
    'Cours : vrai ou faux pour reconnaître un parallélogramme', '5-070', N_PARA,
    [vrai_faux(r'Un quadrilatère qui a deux côtés opposés parallèles est un parallélogramme.', False,
               [r'Il en faut **deux paires** : un quadrilatère qui n\'a qu\'une paire de côtés opposés'
                r' parallèles est un **trapèze**, pas forcément un parallélogramme.'],
               r'Pense à la forme d\'un trapèze.'),
     vrai_faux(r'Un quadrilatère dont les diagonales ont le même milieu est un parallélogramme.', True,
               [r'C\'est une des propriétés qui prouvent qu\'un quadrilatère est un parallélogramme : ses'
                r' diagonales se coupent en leur milieu.'],
               r'Que sait-on des diagonales d\'un parallélogramme ?'),
     vrai_faux(r'Un quadrilatère dont les diagonales ont la même longueur est un parallélogramme.', False,
               [r'Des diagonales de même longueur ne suffisent pas : il faut qu\'elles aient le **même'
                r' milieu**.',
                r'Un trapèze isocèle a des diagonales de même longueur, et ce n\'est pas un parallélogramme.'],
               r'Pense à un trapèze dont les deux côtés non parallèles ont la même longueur.')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : une paire de côtés parallèles (trapèze), diagonales de même milieu, diagonales de même'
    ' longueur', intent='course', delay=20))

R_DEF = r'ses côtés opposés sont parallèles deux à deux (définition)'
R_COTES = r'ses côtés opposés ont la même longueur deux à deux, et il n\'est pas croisé'
R_MILIEU = r'ses diagonales ont le même milieu'
R_RIEN = r'on ne peut pas conclure'
ajouter('09-M4-methode-propriete-prouve-parallelogramme', modele(
    'Méthode : quelle propriété prouve que c\'est un parallélogramme', '5-070', N_PARA,
    [choix(r'On ne se fie qu\'aux codages de la figure.' + FIG_QUAD_DIAG
           + '\n\n$ABCD$ est un parallélogramme parce que :',
           R_MILIEU, [R_DEF, R_COTES, R_RIEN],
           [r'Les codages disent $OA = OC$ et $OB = OD$ : $O$ est le milieu de $[AC]$ et de $[BD]$. Les'
            r' diagonales ont le même milieu, donc $ABCD$ est un parallélogramme.',
            r'Aucun codage ne dit que des côtés sont parallèles ou de même longueur.'],
           r'Que disent les traits sur les diagonales ?'),
     choix(r'On ne se fie qu\'aux codages de la figure.' + FIG_QUAD_COTES
           + '\n\n$ABCD$ est un parallélogramme parce que :',
           R_COTES, [R_DEF, R_MILIEU, R_RIEN],
           [r'Les codages disent $AB = DC$ et $AD = BC$, et $ABCD$ n\'est pas croisé : ses côtés opposés ont'
            r' la même longueur deux à deux, c\'est un parallélogramme.',
            r'Aucun codage ne porte sur des parallèles ni sur les diagonales.'],
           r'Que disent les traits sur les côtés ?'),
     choix(r'On sait que $(AB) \parallel (DC)$ et $(AD) \parallel (BC)$.' + FIG_QUAD_NU
           + '\n\n$ABCD$ est un parallélogramme parce que :',
           R_DEF, [R_COTES, R_MILIEU, R_RIEN],
           [r'Ses côtés opposés sont parallèles deux à deux : c\'est la **définition** du parallélogramme.',
            r'Rien n\'est dit sur les longueurs des côtés ni sur les diagonales.'],
           r'Que dit l\'énoncé sur les côtés opposés ?')],
    specs_choix(0, 'diagonales de même milieu', ['définition', 'côtés opposés', 'rien'])
    + specs_choix(1, 'côtés opposés', ['définition', 'diagonales', 'rien'])
    + specs_choix(2, 'définition', ['côtés opposés', 'diagonales', 'rien']),
    'Choix : la propriété qui prouve le parallélogramme selon les codages (diagonales, côtés opposés,'
    ' parallèles) ; piège : on ne peut pas conclure', intent='method', delay=30))


def Q(t1, t2, t3):
    """Texte selon les lettres tirées : k = 1 (ABCD), 2 (EFGH), 3 (MNPQ)."""
    return '{{if:k==1|' + t1 + '|{{if:k==2|' + t2 + '|' + t3 + '}}}}'


_quad = Q('ABCD', 'EFGH', 'MNPQ')
_diag1 = Q('[AC]', '[EG]', '[MP]')
_diag2 = Q('[BD]', '[FH]', '[NQ]')
_m5 = modele(
    'Méthode : rédiger la preuve d\'un parallélogramme', '5-070', N_PARA,
    [ranger(r'Les diagonales $' + _diag1 + r'$ et $' + _diag2 + r'$ du quadrilatère $' + _quad
            + r'$ se coupent en $O$, codé comme le milieu de chacune. Range les étapes de la preuve que $'
            + _quad + r'$ est un parallélogramme.',
            [r'On sait que $O$ est le milieu de $' + _diag1 + r'$ et de $' + _diag2 + r'$.',
             r'Or, si les diagonales d\'un quadrilatère ont le même milieu, c\'est un parallélogramme.',
             r'Donc $' + _quad + r'$ est un parallélogramme.'],
            [r'On commence par ce que l\'on sait, lu sur les codages.',
             r'Puis la propriété du cours qui s\'applique, et enfin la conclusion.'],
            r'Par quoi commence une preuve : ce que l\'on sait, ou ce que l\'on veut prouver ?',
            variables=[('k', '1..3')])],
    [], 'Étapes à ranger : On sait que, Or, Donc, pour des diagonales de même milieu ; lettres tirées',
    intent='method', delay=30)
ajouter('10-M5-methode-rediger-preuve-parallelogramme', _m5)

FIG_P1 = figure(
    '-1 ; 7.5 ; -1.2 ; 4.4',
    'Les points A, B et le point O ; A\' est le symétrique de A et B\' celui de B par rapport à O. Les'
    ' segments [AA\'] et [BB\'] sont tracés et codés : OA = OA\' (un trait), OB = OB\' (deux traits). Le'
    ' quadrilatère ABA\'B\' est en pointillés.',
    ['A = point(0, 0, etiquette="bas-gauche")', 'O = point(3, 1.5, etiquette="bas")',
     'Ap = point(6, 3, etiquette="aucune")', 'texte(6.3, 3.4, "A\'")',
     'B = point(4.5, -0.5, etiquette="bas-droite")', 'Bp = point(1.5, 3.5, etiquette="aucune")',
     'texte(1.2, 3.9, "B\'")', 'segment(A, Ap)', 'segment(B, Bp)', 'marque_segment(A, O)',
     'marque_segment(O, Ap)', 'marque_segment(B, O, traits=2)', 'marque_segment(O, Bp, traits=2)',
     'segment(A, B, trait="pointilles")', 'segment(B, Ap, trait="pointilles")',
     'segment(Ap, Bp, trait="pointilles")', 'segment(Bp, A, trait="pointilles")'])
ajouter('11-P1-probleme-parallelogramme-cache', modele(
    'Problème : un parallélogramme caché', '5-070', N_PARA,
    [choix(r'$A\'$ est le symétrique de $A$ et $B\'$ celui de $B$ par rapport au point $O$ ; $A$, $B$ et $O$'
           r' ne sont pas alignés.' + FIG_P1 + '\n\nLe quadrilatère $ABA\'B\'$ :',
           r'est un parallélogramme, car ses diagonales $[AA\']$ et $[BB\']$ ont le même milieu $O$',
           [r'est un losange, car $OA = OA\'$',
            r'est un parallélogramme seulement si $OA = OB$',
            r'n\'est pas forcément un parallélogramme : il faudrait mesurer'],
           [r'$O$ est le milieu de $[AA\']$ et de $[BB\']$, qui sont les **diagonales** de $ABA\'B\'$ : elles'
            r' ont le même milieu, c\'est donc un parallélogramme.',
            r'$OA = OA\'$ dit seulement que $O$ est un milieu, pas que des côtés consécutifs sont égaux :'
            r' rien n\'en fait un losange. Il n\'est pas besoin que $OA = OB$, et une mesure ne prouve rien.'],
           r'Quelles sont les diagonales du quadrilatère $ABA\'B\'$ ?'),
     choix(r'Une étagère pliante a deux tablettes $[AB]$ et $[DC]$ reliées par deux montants $[AD]$ et'
           r' $[BC]$, articulés aux quatre coins. Les tablettes ont la même longueur, les montants aussi, et'
           r' $ABCD$ n\'est jamais croisé.' + '\n\n' + r'Quand on la plie à moitié, les tablettes $[AB]$ et $[DC]$ :',
           r'restent parallèles, car $ABCD$ reste un parallélogramme',
           [r'ne sont plus parallèles, car les angles ne sont plus droits',
            r'ne restent parallèles que si les quatre barres ont la même longueur',
            r'restent parallèles seulement si on la plie très peu'],
           [r'Pliée ou non, $ABCD$ est un quadrilatère non croisé dont les côtés opposés ont la même'
            r' longueur deux à deux : c\'est un **parallélogramme**, donc $(AB) \parallel (DC)$.',
            r'Les angles droits ne sont pas nécessaires : un parallélogramme peut être penché. Il n\'est pas'
            r' besoin que les quatre barres soient égales, et l\'angle de pliage ne change rien.'],
           r'Pliée, l\'étagère forme un quadrilatère : que sait-on de ses côtés opposés ?')],
    specs_choix(0, 'diagonales de même milieu', ['losange', 'OA = OB', 'mesurer'])
    + specs_choix(1, 'restent parallèles', ['angles droits', 'barres égales', 'peu plié']),
    'Choix : ABA\'B\' formé de symétriques (diagonales de même milieu) ; étagère pliante (côtés opposés'
    ' égaux) ; pièges dans la correction'))


# =============================================================================================
# D. Rectangle, losange et carré (5-071, 5-072)
# =============================================================================================

ajouter('12-C5-cours-carte-rectangle-losange-carre', modele(
    'Cours : rectangle, losange et carré', '5-071', N_PARA,
    [carte_v(r'Que sont le rectangle, le losange et le carré ? Que sait-on de leurs diagonales ?',
             [r'Un **rectangle** est un parallélogramme qui a un **angle droit**. Ses diagonales ont la'
              r' **même longueur**.',
              r'Un **losange** est un parallélogramme qui a deux **côtés consécutifs** de même longueur. Ses'
              r' diagonales sont **perpendiculaires**.' + FIG_RECT_LOS,
              r'Un **carré** est à la fois un rectangle et un losange : ses diagonales ont la même longueur'
              r' **et** sont perpendiculaires.'],
             r'Chacune de ces figures est un parallélogramme : qu\'a-t-elle de plus ?')],
    [], 'Carte de cours : rectangle, losange, carré comme parallélogrammes particuliers ; leurs diagonales ;'
    ' le carré est rectangle et losange', intent='course', carte=True))

ajouter('13-C6-vrai-faux-rectangle-losange-carre', modele(
    'Cours : vrai ou faux sur le rectangle, le losange et le carré', '5-072', N_PARA,
    [vrai_faux(r'Un carré est un losange.', True,
               [r'Un carré est un parallélogramme dont deux côtés consécutifs ont la même longueur : c\'est'
                r' un losange (qui a, en plus, un angle droit).'],
               r'Que faut-il à un parallélogramme pour être un losange ?'),
     vrai_faux(r'Un losange est un carré.', False,
               [r'Un losange n\'a pas forcément d\'angle droit : seul le losange qui en a un est un carré.'],
               r'Un losange a-t-il toujours des angles droits ?'),
     vrai_faux(r'Les diagonales d\'un rectangle sont toujours perpendiculaires.', False,
               [r'Les diagonales d\'un rectangle ont la **même longueur**, mais elles ne sont perpendiculaires'
                r' que si le rectangle est un carré.'],
               r'Dessine un rectangle long et étroit, et ses diagonales.'),
     vrai_faux(r'Un parallélogramme dont les diagonales ont la même longueur est un rectangle.', True,
               [r'C\'est une propriété du cours : un parallélogramme dont les diagonales ont la même'
                r' longueur est un **rectangle**.'],
               r'Quel parallélogramme particulier a des diagonales de même longueur ?')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : carré losange, losange carré, diagonales du rectangle, parallélogramme à diagonales de'
    ' même longueur', intent='course', delay=20))

D_EG = r'ses diagonales ont la même longueur'
D_PERP = r'ses diagonales sont perpendiculaires'
D_DEUX = r'ses diagonales ont la même longueur et sont perpendiculaires'
D_PARA = r'ses côtés opposés sont parallèles'
D_CONS = r'deux de ses côtés consécutifs ont la même longueur'
D_DROIT = r'il a un angle droit'
_m6_tete = r'$ABCD$ est un parallélogramme. Pour prouver que c\'est '
ajouter('14-M6-methode-prouver-rectangle-losange-carre', modele(
    'Méthode : prouver un rectangle, un losange ou un carré', '5-072', N_PARA,
    [choix(_m6_tete + r'un **rectangle**, il suffit de prouver que :', D_EG, [D_PERP, D_PARA, D_CONS],
           [r'Un parallélogramme dont les diagonales ont la même longueur est un rectangle.',
            r'Des diagonales perpendiculaires en font un losange, pas un rectangle. Des côtés opposés'
            r' parallèles, tout parallélogramme en a. Deux côtés consécutifs de même longueur prouvent un'
            r' losange.'],
           r'Quelle propriété des diagonales est celle du rectangle ?'),
     choix(_m6_tete + r'un **losange**, il suffit de prouver que :', D_PERP, [D_EG, D_PARA, D_DROIT],
           [r'Un parallélogramme dont les diagonales sont perpendiculaires est un losange.',
            r'Des diagonales de même longueur en font un rectangle. Des côtés opposés parallèles, tout'
            r' parallélogramme en a. Un angle droit prouve un rectangle.'],
           r'Quelle propriété des diagonales est celle du losange ?'),
     choix(_m6_tete + r'un **carré**, il suffit de prouver que :', D_DEUX, [D_EG, D_PERP, D_PARA],
           [r'Un carré est à la fois un rectangle et un losange : il faut les deux propriétés, diagonales de'
            r' même longueur **et** perpendiculaires.',
            r'Une seule des deux ne prouve qu\'un rectangle ou qu\'un losange. Des côtés opposés parallèles,'
            r' tout parallélogramme en a.'],
           r'Un carré est-il un rectangle, un losange, ou les deux ?')],
    specs_choix(0, 'diagonales de même longueur', ['perpendiculaires', 'parallèles', 'côtés consécutifs'])
    + specs_choix(1, 'diagonales perpendiculaires', ['même longueur', 'parallèles', 'angle droit'])
    + specs_choix(2, 'les deux', ['même longueur', 'perpendiculaires', 'parallèles']),
    'Choix : la propriété des diagonales qui prouve un rectangle, un losange, un carré ; pièges : la'
    ' propriété d\'une autre figure, côtés opposés parallèles', intent='method', delay=30))

M_A2_C = 'Tu as donné la longueur d\'une diagonale entière : $O$ est le milieu de $[BD]$, $OB$ est la'\
    ' moitié de $BD$.'
M_A2_2C = 'Tu as doublé $AC$ : $OB$ est la moitié d\'une diagonale, pas son double.'
M_A2_C4 = 'Tu as divisé par 4 : les diagonales d\'un rectangle ont la même longueur, donc $BD = AC$, et $OB$'\
    ' en est la moitié.'
M_A2_P2 = 'Tu as divisé le périmètre par 2 : un losange a quatre côtés de même longueur, il faut diviser par'\
    ' 4.'
M_A2_4P = 'Tu as multiplié par 4 : le périmètre est déjà la somme des quatre côtés, il faut le diviser par 4.'
_a2_0, _a2_0s = saisie(
    r'$ABCD$ est un rectangle de centre $O$, et $AC = {{c}}$ cm.' + FIG_RECT + '\n\n$OB = ?$ cm',
    '{{eval:c/2}}', lambda t: Fr(t['c'], 2),
    [Err('{{c}}', M_A2_C, 'diagonale entière', lambda t: t['c']),
     Err('{{eval:2*c}}', M_A2_2C, '2c', lambda t: 2 * t['c']),
     Err('{{eval:c/4}}', M_A2_C4, 'c ÷ 4', lambda t: Fr(t['c'], 4))],
    [r'Les diagonales d\'un rectangle ont la même longueur : $BD = AC = {{c}}$ cm.',
     r'Elles se coupent en leur milieu $O$ : $OB = {{c}} \div 2 = \textcolor{{{color:primary.0}}}'
     r'{{{eval:c/2;d}}}$ cm.'],
    r'Que sait-on des deux diagonales d\'un rectangle ?',
    [('c', '6..15')], [('c', R(6, 15))], lambda t: True, decimal=True)
_a2_1, _a2_1s = saisie(
    r'$ABCD$ est un losange de périmètre ${{p}}$ cm.' + FIG_LOSANGE + '\n\n$AB = ?$ cm',
    '{{eval:p/4}}', lambda t: Fr(t['p'], 4),
    [Err('{{eval:p/2}}', M_A2_P2, 'p ÷ 2', lambda t: Fr(t['p'], 2)),
     Err('{{eval:4*p}}', M_A2_4P, '4p', lambda t: 4 * t['p'])],
    [r'Les quatre côtés d\'un losange ont la même longueur : le périmètre vaut $4 \times AB$.',
     r'$AB = {{p}} \div 4 = \textcolor{{{color:primary.0}}}{{{eval:p/4;d}}}$ cm.'],
    r'Combien de côtés de même longueur a un losange ?',
    [('p', '12..40')], [('p', range(12, 41, 2))], lambda t: True, ['mod(p,2)==0'], decimal=True)
ajouter('15-A2-longueurs-rectangle-losange', modele(
    'Longueurs dans un rectangle ou un losange', '5-072', N_PARA, [_a2_0, _a2_1],
    _a2_0s(0, lambda t: {'c': t['c']}) + _a2_1s(1, lambda t: {'p': t['p']}),
    'Saisie sur figure : OB dans un rectangle connaissant AC (erreurs : c, 2c, c ÷ 4) ; côté d\'un losange'
    ' connaissant son périmètre (erreurs : p ÷ 2, 4p)', delay=45))

FIG_CERF = figure(
    '-1 ; 7 ; -5.2 ; 3',
    'Un cerf-volant ABCD : les baguettes [AC] et [BD] se coupent en O, perpendiculaires ; OA = OC est codé,'
    ' mais O n\'est pas le milieu de [BD].',
    ['A = point(0, 0, etiquette="gauche")', 'B = point(3, 2, etiquette="haut")',
     'C = point(6, 0, etiquette="droite")', 'D = point(3, -4.5, etiquette="bas")',
     'polygone(A, B, C, D)', 'segment(A, C)', 'segment(B, D)', 'O = point(3, 0, etiquette="bas-droite")',
     'angle(C, O, B, marque="carre")', 'marque_segment(A, O)', 'marque_segment(O, C)'])
FIG_BANDES = figure(
    '-0.8 ; 10 ; -1.8 ; 3.8',
    'Deux bandes de papier de même largeur posées en croix, l\'une horizontale, l\'autre penchée. Leur'
    ' partie commune est le quadrilatère ABCD, colorié.',
    ['P1 = point(-0.5, 0, visible=faux)', 'P2 = point(9.5, 0, visible=faux)',
     'P3 = point(9.5, 2, visible=faux)', 'P4 = point(-0.5, 2, visible=faux)',
     'polygone(P1, P2, P3, P4, remplissage="bleu", opacite_fond=0.2)',
     'Q1 = point(1.13, -1.5, visible=faux)', 'Q2 = point(3.44, -1.5, visible=faux)',
     'Q3 = point(6.33, 3.5, visible=faux)', 'Q4 = point(4.02, 3.5, visible=faux)',
     'polygone(Q1, Q2, Q3, Q4, remplissage="vert", opacite_fond=0.2)',
     'A = point(2, 0, etiquette="bas-gauche")', 'B = point(4.31, 0, etiquette="bas-droite")',
     'C = point(5.46, 2, etiquette="haut-droite")', 'D = point(3.15, 2, etiquette="haut-gauche")',
     'polygone(A, B, C, D, remplissage="orange")'])
ajouter('16-P2-probleme-quelle-est-cette-figure', modele(
    'Problème : quelle est cette figure ?', '5-072', N_PARA,
    [choix(r'Un cerf-volant est fait de deux baguettes $[AC]$ et $[BD]$, perpendiculaires. Elles se coupent'
           r' en $O$, milieu de $[AC]$, mais $O$ n\'est pas le milieu de $[BD]$.' + FIG_CERF
           + '\n\nLe quadrilatère $ABCD$ :',
           r'n\'est pas un losange, car ses diagonales n\'ont pas le même milieu',
           [r'est un losange, car ses diagonales sont perpendiculaires',
            r'est un losange, car $BA = BC$',
            r'n\'est pas un losange, car ses diagonales n\'ont pas la même longueur'],
           [r'Un losange est d\'abord un parallélogramme : ses diagonales doivent avoir le même milieu. Ici,'
            r' $O$ n\'est pas le milieu de $[BD]$ : $ABCD$ n\'est pas un parallélogramme, donc pas un'
            r' losange.',
            r'Des diagonales perpendiculaires ne suffisent que pour un **parallélogramme**. $BA = BC$ ne'
            r' donne que deux côtés égaux. Et un losange n\'a pas besoin de diagonales de même longueur.'],
           r'Un losange est-il toujours un parallélogramme ?'),
     choix(r'On pose en croix deux bandes de papier de même largeur, aux bords bien droits. Leur partie'
           r' commune est le quadrilatère $ABCD$.' + FIG_BANDES + '\n\n$ABCD$ est :',
           r'un losange',
           [r'un rectangle', r'un carré', r'un parallélogramme qui n\'est pas forcément un losange'],
           [r'Les bords de chaque bande sont parallèles : $ABCD$ a ses côtés opposés parallèles, c\'est un'
            r' parallélogramme.',
            r'Ses deux hauteurs sont les largeurs des bandes, égales. Son aire vaut $AB \times \text{largeur}'
            r' = AD \times \text{largeur}$, donc $AB = AD$ : deux côtés consécutifs égaux, c\'est un'
            r' **losange**.',
            r'Ce n\'est un rectangle, et même un carré, que si les bandes sont perpendiculaires, ce que rien'
            r' n\'impose.'],
           r'Écris l\'aire de $ABCD$ de deux façons, avec chacune de ses hauteurs.')],
    specs_choix(0, 'pas un losange (milieu)', ['perpendiculaires', 'BA = BC', 'longueurs'])
    + specs_choix(1, 'losange', ['rectangle', 'carré', 'parallélogramme quelconque']),
    'Choix : cerf-volant aux baguettes perpendiculaires sans même milieu (pas un losange) ; bandes de même'
    ' largeur en croix (losange) ; pièges dans la correction', delay=40))


# =============================================================================================
# E. Aire d'un parallélogramme (5-073)
# =============================================================================================

ajouter('17-C7-cours-carte-aire-parallelogramme', modele(
    'Cours : l\'aire d\'un parallélogramme', '5-073', N_AIRE_PARA,
    [carte_v(r'Comment calcule-t-on l\'aire d\'un parallélogramme ?',
             [r'$\mathcal{A} = \text{base} \times \text{hauteur associée}$. La hauteur est **perpendiculaire**'
              r' à la base : ce n\'est pas le côté oblique.' + FIG_COURS_AIRE,
              r'Pourquoi : on découpe le triangle $AHD$ et on le recolle contre $[BC]$. On obtient un'
              r' **rectangle** de même base et de même hauteur.',
              r'Une diagonale partage le parallélogramme en **deux triangles de même aire** : chacun a pour'
              r' aire $\text{base} \times \text{hauteur} \div 2$.'],
             r'Pense à un rectangle : que devient un parallélogramme si on déplace un morceau ?')],
    [], 'Carte de cours : aire = base × hauteur associée (pas le côté oblique), découpage en rectangle,'
    ' diagonale et deux triangles de même aire ; figure', intent='course', carte=True))

ajouter('18-C8-vrai-faux-aire-parallelogramme', modele(
    'Cours : vrai ou faux sur l\'aire d\'un parallélogramme', '5-073', N_AIRE_PARA,
    [vrai_faux(r'L\'aire d\'un parallélogramme est le produit des longueurs de deux côtés consécutifs.',
               False,
               [r'L\'aire d\'un parallélogramme est **base × hauteur associée**. La hauteur est'
                r' perpendiculaire à la base ; le côté oblique est plus long qu\'elle.',
                r'Le produit de deux côtés consécutifs ne donne l\'aire que pour un rectangle.'],
               r'La hauteur d\'un parallélogramme est-elle un de ses côtés ?'),
     vrai_faux(r'Deux parallélogrammes qui ont la même base et la même hauteur associée ont la même aire.',
               True,
               [r'L\'aire ne dépend que de la base et de la hauteur associée : $\mathcal{A} = \text{base}'
                r' \times \text{hauteur}$. Même base, même hauteur : même aire, même si l\'un est plus'
                r' penché.'],
               r'De quelles longueurs dépend l\'aire d\'un parallélogramme ?'),
     vrai_faux(r'L\'aire du parallélogramme $ABCD$ est le double de l\'aire du triangle $ABC$.', True,
               [r'La diagonale $[AC]$ partage $ABCD$ en deux triangles $ABC$ et $ACD$ de même aire.',
                r'L\'aire de $ABCD$ est donc le double de celle de $ABC$.'],
               r'Que fait la diagonale $[AC]$ au parallélogramme ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True),
    'Vrai ou faux : produit de deux côtés, même base et même hauteur, double de l\'aire du triangle ABC',
    intent='course', delay=20))

ajouter('19-M7-methode-base-et-hauteur-pour-aire', modele(
    'Méthode : la base et sa hauteur pour l\'aire', '5-073', N_AIRE_PARA,
    [choix(r'$ABCD$ est un parallélogramme.' + FIG_M7_DEDANS
           + '\n\nAvec la base $[AB]$, l\'aire de $ABCD$ se calcule par :',
           r'$AB \times DH$', [r'$AB \times AD$', r'$(AB + AD) \times 2$', r'$AB \times DH \div 2$'],
           [r'La hauteur associée à la base $[AB]$ est $[DH]$, perpendiculaire à $(AB)$ : $\mathcal{A} = AB'
            r' \times DH$.',
            r'$[AD]$ est le côté oblique, plus long que la hauteur. $(AB + AD) \times 2$ est le périmètre. Le'
            r' $\div 2$ est celui de l\'aire du triangle.'],
           r'Quel segment est perpendiculaire à la base $[AB]$ ?'),
     choix(r'$ABCD$ est un parallélogramme.' + FIG_M7_DEHORS
           + '\n\nAvec la base $[BC]$, l\'aire de $ABCD$ se calcule par :',
           r'$BC \times AK$', [r'$BC \times AB$', r'$(BC + AB) \times 2$', r'$BC \times AK \div 2$'],
           [r'La hauteur associée à la base $[BC]$ est $[AK]$, perpendiculaire à $(BC)$, même si son pied $K$'
            r' est en dehors de $[BC]$ : $\mathcal{A} = BC \times AK$.',
            r'$[AB]$ est un côté oblique, pas une hauteur. $(BC + AB) \times 2$ est le périmètre. Le'
            r' $\div 2$ est celui de l\'aire du triangle.'],
           r'Quel segment est perpendiculaire à la droite $(BC)$ ?')],
    specs_choix(0, 'AB × DH', ['côté oblique', 'périmètre', '÷ 2'])
    + specs_choix(1, 'BC × AK', ['côté oblique', 'périmètre', '÷ 2']),
    'Choix sur figure : base et hauteur associée, intérieure puis extérieure ; pièges : base × côté'
    ' oblique, périmètre, ÷ 2', intent='method', delay=30))

M_A3_COTE = 'Tu as multiplié la base par le côté oblique $[AD]$ : la hauteur associée à la base $[AB]$ est'\
    ' $[DH]$, perpendiculaire à $(AB)$.'
M_A3_TRI = 'Tu as divisé par 2 : c\'est la formule du triangle. L\'aire d\'un parallélogramme est base ×'\
    ' hauteur, sans ÷ 2.'
M_A3_SOMME = 'On multiplie la base par la hauteur, on ne les additionne pas.'
M_A3_AUTRE = 'Tu as multiplié $AB$ par la hauteur tracée : elle est perpendiculaire à $(AD)$, c\'est la'\
    ' hauteur associée à la base $[AD]$, pas à $[AB]$.'
M_A3_DEUX = 'Tu as multiplié deux côtés : l\'aire d\'un parallélogramme est une base fois la hauteur'\
    ' associée, pas le produit de deux côtés.'
_a3_0, _a3_0s = saisie(
    r'$ABCD$ est un parallélogramme ; les longueurs sont en centimètres.'
    + fig_aire_para(('{{b}}', '{{s}}', '{{h}}'),
                    'Un parallélogramme ABCD ; la base [AB], le côté [AD] et la hauteur [DH], perpendiculaire'
                    ' à (AB), sont marqués avec leurs longueurs. La figure n\'est pas en vraie grandeur.')
    + '\n\nAire de $ABCD$ $= ?~\\unit{cm^2}$',
    '{{eval:b*h}}', lambda t: t['b'] * t['h'],
    [Err('{{eval:b*s}}', M_A3_COTE, 'b × s', lambda t: t['b'] * t['s']),
     Err('{{eval:b*h/2}}', M_A3_TRI, 'b × h ÷ 2', lambda t: Fr(t['b'] * t['h'], 2)),
     Err('{{eval:b+h}}', M_A3_SOMME, 'b + h', lambda t: t['b'] + t['h'])],
    [r'La hauteur associée à la base $[AB]$ est $[DH]$, perpendiculaire à $(AB)$ : $DH = {{h}}$ cm. Le'
     r' côté $AD$ ne sert pas.',
     r'$\mathcal{A} = {{b}} \times {{h}} = \textcolor{{{color:primary.0}}}{{{eval:b*h}}}~\unit{cm^2}$.'],
    r'Quelle longueur est perpendiculaire à la base $[AB]$ ?',
    [('b', '5..12'), ('h', '4..9'), ('s', '5..13')],
    [('b', R(5, 12)), ('h', R(4, 9)), ('s', R(5, 13))],
    lambda t: t['h'] < t['s'] <= t['h'] + 4, ['s>h', 's<=h+4'], decimal=True)
_a3_1, _a3_1s = saisie(
    r'$ABCD$ est un parallélogramme ; les longueurs sont en centimètres.' + FIG_AIRE_AUTRE
    + '\n\nAire de $ABCD$ $= ?~\\unit{cm^2}$',
    '{{eval:s*g}}', lambda t: t['s'] * t['g'],
    [Err('{{eval:b*g}}', M_A3_AUTRE, 'b × h′', lambda t: t['b'] * t['g']),
     Err('{{eval:b*s}}', M_A3_DEUX, 'b × s', lambda t: t['b'] * t['s']),
     Err('{{eval:s*g/2}}', M_A3_TRI, 's × h′ ÷ 2', lambda t: Fr(t['s'] * t['g'], 2))],
    [r'La hauteur tracée $[BK]$ est perpendiculaire à $(AD)$ : elle est associée à la base $[AD]$, de'
     r' longueur ${{s}}$ cm.',
     r'$\mathcal{A} = AD \times BK = {{s}} \times {{g}} = \textcolor{{{color:primary.0}}}{{{eval:s*g}}}'
     r'~\unit{cm^2}$. La longueur $AB$ ne sert pas.'],
    r'À quel côté la hauteur tracée est-elle perpendiculaire ?',
    [('b', '5..12'), ('s', '4..9'), ('g', '3..11')],
    [('b', R(5, 12)), ('s', R(4, 9)), ('g', R(3, 11))],
    lambda t: t['g'] < t['b'] and t['g'] != t['s'] and t['s'] != t['b'],
    ['g<b', 'g!=s', 's!=b'], decimal=True)
_vbhs = lambda t: {'b': t['b'], 'h': t['h'], 's': t['s']}
ajouter('20-A3-aire-parallelogramme-sur-figure', modele(
    'Aire d\'un parallélogramme sur une figure', '5-073', N_AIRE_PARA, [_a3_0, _a3_1],
    _a3_0s(0, _vbhs) + _a3_1s(1, lambda t: {'b': t['b'], 's': t['s'], 'g': t['g']}),
    'Saisie sur figure, côté oblique donné : base et hauteur (erreurs : b × s, ÷ 2, b + h) ; hauteur'
    ' relative à l\'autre côté (erreurs : b × h′, b × s, ÷ 2)', delay=50))

M_P3_COTE = 'Tu as calculé l\'aire avec le côté oblique : la hauteur associée à la base est perpendiculaire'\
    ' à cette base.'
M_P3_AIRE = 'Tu as calculé l\'aire du terrain, en m² : il reste à la multiplier par le prix d\'un m².'
M_P3_MOITIE = 'Tu as divisé l\'aire par 2, comme pour un triangle : l\'aire d\'un parallélogramme est base'\
    ' × hauteur.'
M_P3_DESSOUS = 'Tu as arrondi au-dessous : avec ce nombre de sacs, une partie du terrain resterait sans'\
    ' engrais. Il faut un sac de plus.'
M_P3_SANSDIV = 'Tu as donné l\'aire du terrain : il reste à chercher combien de sacs il faut, en divisant'\
    ' cette aire par la surface que couvre un sac.'
_fig_p3 = fig_aire_para(('{{b}} m', '{{s}} m', '{{h}} m'),
                        'Le terrain ABCD, un parallélogramme ; la base [AB], le côté [AD] et la hauteur [DH],'
                        ' perpendiculaire à (AB), sont marqués avec leurs longueurs. La figure n\'est pas en'
                        ' vraie grandeur.')
_p3_0, _p3_0s = saisie(
    r'Un terrain a la forme d\'un parallélogramme. On le couvre de gazon en rouleaux, à ${{p}}$ € le'
    r' $\unit{m^2}$.' + _fig_p3 + '\n\nPrix du gazon $= ?$ €',
    '{{eval:b*h*p}}', lambda t: t['b'] * t['h'] * t['p'],
    [Err('{{eval:b*s*p}}', M_P3_COTE, 'côté oblique', lambda t: t['b'] * t['s'] * t['p']),
     Err('{{eval:b*h}}', M_P3_AIRE, 'aire sans le prix', lambda t: t['b'] * t['h']),
     Err('{{eval:b*h*p/2}}', M_P3_MOITIE, 'moitié', lambda t: Fr(t['b'] * t['h'] * t['p'], 2))],
    [r'Aire du terrain : base × hauteur associée, ${{b}} \times {{h}} = {{eval:b*h}}~\unit{m^2}$. Le côté'
     r' oblique ne sert pas.',
     r'Prix : ${{eval:b*h}} \times {{p}} = \textcolor{{{color:primary.0}}}{{{eval:b*h*p}}}$ €.'],
    r'Calcule d\'abord l\'aire du terrain.',
    [('b', '12..25'), ('h', '6..15'), ('s', '7..20'), ('p', '3..9')],
    [('b', R(12, 25)), ('h', R(6, 15)), ('s', R(7, 20)), ('p', R(3, 9))],
    lambda t: t['h'] < t['s'] <= t['h'] + 5, ['s>h', 's<=h+5'], decimal=True)
_p3_1, _p3_1s = saisie(
    r'Un terrain a la forme d\'un parallélogramme. Un sac d\'engrais couvre ${{eval:5*w}}~\unit{m^2}$.'
    + _fig_p3 + '\n\nNombre de sacs à acheter $= ?$',
    '{{eval:ceil(b*h/(5*w))}}', lambda t: math.ceil(Fr(t['b'] * t['h'], 5 * t['w'])),
    [Err('{{eval:floor(b*h/(5*w))}}', M_P3_DESSOUS, 'arrondi au-dessous',
         lambda t: math.floor(Fr(t['b'] * t['h'], 5 * t['w']))),
     Err('{{eval:ceil(b*s/(5*w))}}', M_P3_COTE, 'côté oblique',
         lambda t: math.ceil(Fr(t['b'] * t['s'], 5 * t['w']))),
     Err('{{eval:b*h}}', M_P3_SANSDIV, 'aire sans division', lambda t: t['b'] * t['h'])],
    [r'Aire du terrain : ${{b}} \times {{h}} = {{eval:b*h}}~\unit{m^2}$. Le côté oblique ne sert pas.',
     r'${{eval:b*h}} \div {{eval:5*w}}$ n\'est pas un nombre entier : il est compris entre'
     r' ${{eval:floor(b*h/(5*w))}}$ et ${{eval:ceil(b*h/(5*w))}}$.',
     r'Avec ${{eval:floor(b*h/(5*w))}}$ sacs, il manquerait de l\'engrais : il faut'
     r' $\textcolor{{{color:primary.0}}}{{{eval:ceil(b*h/(5*w))}}}$ sacs.'],
    r'Calcule l\'aire, puis le nombre de sacs : peut-on acheter un morceau de sac ?',
    [('b', '12..25'), ('h', '6..15'), ('s', '7..20'), ('w', '2..5')],
    [('b', R(12, 25)), ('h', R(6, 15)), ('s', R(7, 20)), ('w', R(2, 5))],
    lambda t: (t['h'] < t['s'] <= t['h'] + 5 and t['b'] * (t['s'] - t['h']) >= 5 * t['w']
               and (t['b'] * t['h']) % (5 * t['w']) != 0),
    ['s>h', 's<=h+5', 'b*(s-h)>=5*w', 'mod(b*h,5*w)!=0'])
_vp3 = lambda t: {k: t[k] for k in t}
ajouter('21-P3-probleme-terrain-parallelogramme', modele(
    'Problème : un terrain en parallélogramme', '5-073', N_AIRE_PARA, [_p3_0, _p3_1],
    _p3_0s(0, _vp3) + _p3_1s(1, _vp3),
    'Saisie : prix du gazon d\'un terrain en parallélogramme (erreurs : côté oblique, aire sans le prix,'
    ' moitié) ; sacs d\'engrais arrondis au-dessus (erreurs : au-dessous, côté oblique, aire sans'
    ' division)', delay=60))


# =============================================================================================
# F. Aire d'une figure complexe (5-115)
# =============================================================================================

FIG_L = figure(
    '-1 ; 7 ; -1 ; 6',
    'Une figure en forme de L, coloriée : un grand rectangle couché en bas, et un rectangle plus étroit posé'
    ' dessus, à gauche.',
    ['a = point(0, 0, visible=faux)', 'b = point(6, 0, visible=faux)', 'c = point(6, 2, visible=faux)',
     'd = point(2.5, 2, visible=faux)', 'f = point(2.5, 5, visible=faux)', 'g = point(0, 5, visible=faux)',
     'polygone(a, b, c, d, f, g, remplissage="bleu", opacite_fond=0.3)'])
FIG_CADRE = figure(
    '-1 ; 8 ; -1 ; 6',
    'Un cadre colorié : un grand rectangle dont on a retiré un rectangle plus petit, au milieu.',
    ['a = point(0, 0, visible=faux)', 'b = point(7, 0, visible=faux)', 'c = point(7, 5, visible=faux)',
     'g = point(0, 5, visible=faux)', 'polygone(a, b, c, g, remplissage="bleu", opacite_fond=0.3)',
     'p = point(1.5, 1.2, visible=faux)', 'q = point(5.5, 1.2, visible=faux)',
     'r = point(5.5, 3.8, visible=faux)', 's = point(1.5, 3.8, visible=faux)',
     'polygone(p, q, r, s, remplissage="blanc", opacite_fond=1)'])
ajouter('22-M8-methode-ajouter-retrancher-aires', modele(
    'Méthode : ajouter ou retrancher des aires', '5-115', N_AIRES,
    [choix(r'On veut l\'aire de cette figure.' + FIG_L + '\n\nPour la calculer, on peut :',
           r'la découper en deux rectangles et ajouter leurs aires',
           [r'la découper en deux rectangles et multiplier leurs aires',
            r'ajouter les longueurs de tous ses côtés',
            r'la découper en deux rectangles et retrancher une aire de l\'autre'],
           [r'La figure est faite de deux rectangles **accolés** : son aire est la **somme** de leurs aires.',
            r'Multiplier deux aires ne donne pas une aire. La somme des longueurs des côtés est le'
            r' **périmètre**. On retranche une aire seulement quand on a **enlevé** un morceau.'],
           r'La figure est-elle faite de morceaux accolés, ou d\'un morceau dont on a enlevé une partie ?'),
     choix(r'On veut l\'aire de ce cadre.' + FIG_CADRE + '\n\nPour la calculer, on peut :',
           r'calculer l\'aire du grand rectangle, puis retrancher celle du petit',
           [r'multiplier l\'aire du grand rectangle par celle du petit',
            r'ajouter les longueurs de tous ses côtés',
            r'ajouter l\'aire du grand rectangle et celle du petit'],
           [r'Le cadre est le grand rectangle dont on a **enlevé** le petit : son aire est la **différence**'
            r' des deux aires.',
            r'Multiplier deux aires ne donne pas une aire. La somme des longueurs des côtés est le'
            r' **périmètre**. Ajouter compterait le trou, qui n\'est pas dans le cadre.'],
           r'Le cadre est-il fait de morceaux accolés, ou d\'un morceau dont on a enlevé une partie ?')],
    specs_choix(0, 'ajouter', ['multiplier', 'périmètre', 'retrancher'])
    + specs_choix(1, 'retrancher', ['multiplier', 'périmètre', 'ajouter']),
    'Choix sur figure : figure en L (ajouter deux rectangles), cadre (grande aire moins petite) ; pièges :'
    ' multiplier les aires, périmètre, l\'autre opération', intent='method', delay=30))

FIG_JARDIN = figure(
    '-2.4 ; 11 ; -1.2 ; 6.2',
    'Un jardin rectangulaire, en vert, traversé de bas en haut par une allée en forme de parallélogramme, en'
    ' gris. La longueur et la largeur du jardin, la base de l\'allée et son côté oblique sont marquées. La'
    ' figure n\'est pas en vraie grandeur.',
    ['a = point(0, 0, visible=faux)', 'b = point(10, 0, visible=faux)', 'c = point(10, 5, visible=faux)',
     'g = point(0, 5, visible=faux)', 'polygone(a, b, c, g, remplissage="vert", opacite_fond=0.3)',
     'p = point(4, 0, visible=faux)', 'q = point(5.5, 0, visible=faux)', 'r = point(7, 5, visible=faux)',
     's = point(5.5, 5, visible=faux)', 'polygone(p, q, r, s, remplissage="gris", opacite_fond=0.6)',
     'texte(2.5, 5.6, "{{L}} m")', 'texte(-1.3, 2.5, "{{l}} m")', 'texte(4.75, -0.6, "{{a}} m")',
     'texte(7.2, 2.3, "{{s}} m")'])
FIG_TERRAIN = figure(
    '-2.2 ; 12 ; -1.2 ; 5',
    'Un terrain, en vert : un rectangle et, accolé à son côté droit, un triangle dont la hauteur, en'
    ' pointillés, est perpendiculaire à ce côté. La figure n\'est pas en vraie grandeur.',
    ['a = point(0, 0, visible=faux)', 'b = point(8, 0, visible=faux)', 'c = point(11, 2, visible=faux)',
     'd = point(8, 4, visible=faux)', 'g = point(0, 4, visible=faux)',
     'polygone(a, b, c, d, g, remplissage="vert", opacite_fond=0.3)', 'segment(b, d, trait="tirets")',
     'k = point(8, 2, visible=faux)', 'segment(k, c, trait="pointilles")', 'angle(c, k, d, marque="carre")',
     'texte(4, -0.6, "{{L}} m")', 'texte(-1.2, 2, "{{l}} m")', 'texte(9.5, 2.5, "{{t}} m")'])
M_P4_TOUT = 'Tu n\'as pas retiré l\'allée : on ne sème que le jardin moins l\'allée.'
M_P4_COTE = 'Tu as calculé l\'aire de l\'allée avec son côté oblique : sa hauteur est la largeur du jardin,'\
    ' perpendiculaire à sa base.'
M_P4_ALLEE = 'Tu as calculé l\'aire de l\'allée seule : on sème le reste du jardin, il faut la retirer de'\
    ' l\'aire du jardin.'
M_P4_DESSOUS = 'Tu as arrondi au-dessous : avec ce nombre de sacs, une partie du terrain resterait sans'\
    ' gazon. Il faut un sac de plus.'
M_P4_SANSTRI = 'Tu n\'as compté que le rectangle : il faut ajouter l\'aire du triangle.'
M_P4_SANS2 = 'Tu as oublié de diviser par 2 l\'aire du triangle : base × hauteur ÷ 2.'
_p4_0, _p4_0s = saisie(
    r'Un jardin rectangulaire est traversé par une allée en forme de parallélogramme. On sème du gazon'
    r' partout sauf sur l\'allée.' + FIG_JARDIN + '\n\nAire à semer $= ?~\\unit{m^2}$',
    '{{eval:L*l-a*l}}', lambda t: t['L'] * t['l'] - t['a'] * t['l'],
    [Err('{{eval:L*l}}', M_P4_TOUT, 'allée non retirée', lambda t: t['L'] * t['l']),
     Err('{{eval:L*l-a*s}}', M_P4_COTE, 'allée avec le côté oblique',
         lambda t: t['L'] * t['l'] - t['a'] * t['s']),
     Err('{{eval:a*l}}', M_P4_ALLEE, 'allée seule', lambda t: t['a'] * t['l'])],
    [r'Jardin : ${{L}} \times {{l}} = {{eval:L*l}}~\unit{m^2}$.',
     r'Allée : sa base mesure ${{a}}$ m et sa hauteur est la largeur du jardin, ${{l}}$ m : ${{a}} \times'
     r' {{l}} = {{eval:a*l}}~\unit{m^2}$.',
     r'Aire à semer : ${{eval:L*l}} - {{eval:a*l}} = \textcolor{{{color:primary.0}}}{{{eval:L*l-a*l}}}'
     r'~\unit{m^2}$.'],
    r'Quelle est la hauteur de l\'allée, perpendiculaire à sa base ?',
    [('L', '15..30'), ('l', '8..12'), ('a', '2..4'), ('s', '9..15')],
    [('L', R(15, 30)), ('l', R(8, 12)), ('a', R(2, 4)), ('s', R(9, 15))],
    lambda t: t['l'] < t['s'] <= t['l'] + 3, ['s>l', 's<=l+3'])
_p4_1, _p4_1s = saisie(
    r'Un terrain est formé d\'un rectangle et d\'un triangle. Un sac de graines permet de semer'
    r' ${{eval:5*w}}~\unit{m^2}$.' + FIG_TERRAIN + '\n\nNombre de sacs à acheter $= ?$',
    '{{eval:ceil((L*l+l*t/2)/(5*w))}}', lambda t: math.ceil(Fr(2 * t['L'] * t['l'] + t['l'] * t['t'],
                                                               10 * t['w'])),
    [Err('{{eval:floor((L*l+l*t/2)/(5*w))}}', M_P4_DESSOUS, 'arrondi au-dessous',
         lambda t: math.floor(Fr(2 * t['L'] * t['l'] + t['l'] * t['t'], 10 * t['w']))),
     Err('{{eval:ceil(L*l/(5*w))}}', M_P4_SANSTRI, 'sans le triangle',
         lambda t: math.ceil(Fr(t['L'] * t['l'], 5 * t['w']))),
     Err('{{eval:ceil((L*l+l*t)/(5*w))}}', M_P4_SANS2, 'triangle sans ÷ 2',
         lambda t: math.ceil(Fr(t['L'] * t['l'] + t['l'] * t['t'], 5 * t['w'])))],
    [r'Rectangle : ${{L}} \times {{l}} = {{eval:L*l}}~\unit{m^2}$ ; triangle : ${{l}} \times {{t}} \div 2'
     r' = {{eval:l*t/2}}~\unit{m^2}$.',
     r'Terrain : ${{eval:L*l}} + {{eval:l*t/2}} = {{eval:L*l+l*t/2}}~\unit{m^2}$, et ${{eval:L*l+l*t/2}}'
     r' \div {{eval:5*w}}$ n\'est pas un nombre entier : il est compris entre'
     r' ${{eval:floor((L*l+l*t/2)/(5*w))}}$ et ${{eval:ceil((L*l+l*t/2)/(5*w))}}$.',
     r'On ne peut pas acheter un morceau de sac : il faut $\textcolor{{{color:primary.0}}}'
     r'{{{eval:ceil((L*l+l*t/2)/(5*w))}}}$ sacs.'],
    r'Calcule l\'aire du terrain en deux morceaux, puis le nombre de sacs.',
    [('L', '10..20'), ('l', '6..12'), ('t', '4..10'), ('w', '2..4')],
    [('L', R(10, 20)), ('l', R(6, 12)), ('t', R(4, 10)), ('w', R(2, 4))],
    lambda t: (t['l'] * t['t'] >= 20 * t['w'] and (t['l'] * t['t']) % 2 == 0
               and (2 * t['L'] * t['l'] + t['l'] * t['t']) % (10 * t['w']) != 0),
    ['l*t>=20*w', 'mod(l*t,2)==0', 'mod(2*L*l+l*t,10*w)!=0'])
ajouter('23-P4-probleme-semer-du-gazon', modele(
    'Problème : semer du gazon', '5-115', N_AIRES, [_p4_0, _p4_1],
    _p4_0s(0, _vp3) + _p4_1s(1, _vp3),
    'Saisie sur figure : jardin moins une allée en parallélogramme (erreurs : allée non retirée, côté'
    ' oblique, allée seule) ; rectangle + triangle, nombre de sacs (erreurs : au-dessous, sans le triangle,'
    ' sans ÷ 2)', delay=60))


# =============================================================================================
# G. Convertir des longueurs et des aires (5-074)
# =============================================================================================

ajouter('24-C9-vrai-faux-hectare-unites-aire', modele(
    'Cours : vrai ou faux sur l\'hectare et les unités d\'aire', '5-074', N_CONV,
    [vrai_faux(r'$1~\text{ha} = 10\,000~\unit{m^2}$.', True,
               [r'Un hectare est l\'aire d\'un carré de $100$ m de côté : $100 \times 100 = 10\,000~'
                r'\unit{m^2}$.'],
               r'Un hectare est l\'aire d\'un carré de $100$ m de côté.'),
     vrai_faux(r'$1~\unit{km^2} = 1\,000~\unit{m^2}$.', False,
               [r'Un $\unit{km^2}$ est l\'aire d\'un carré de $1\,000$ m de côté :'
                r' $1\,000 \times 1\,000 = 1\,000\,000~\unit{m^2}$.'],
               r'Un $\unit{km^2}$ est l\'aire d\'un carré de $1$ km de côté : combien de mètres ?'),
     vrai_faux(r'Si l\'on double le côté d\'un carré, son aire double.', False,
               [r'Un carré de côté $c$ a pour aire $c \times c$. Avec le côté $2c$ : $2c \times 2c = 4 \times'
                r' c \times c$.',
                r'L\'aire est multipliée par $4$, pas par $2$.'],
               r'Essaie avec un carré de $1$ cm de côté, puis de $2$ cm.')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False),
    'Vrai ou faux : 1 ha = 10 000 m², 1 km² = 1 000 m², côté doublé et aire doublée', intent='course',
    delay=20))

ajouter('25-M9-methode-meme-unite-avant-aire', modele(
    'Méthode : la même unité avant de calculer une aire', '5-074', N_CONV,
    [choix(r'Un rectangle mesure $3$ m sur $80$ cm. On veut son aire en $\unit{m^2}$.' + '\n\n' + r'On peut :',
           r'convertir $80$ cm en $0{,}8$ m, puis calculer $3 \times 0{,}8$',
           [r'calculer $3 \times 80$ : l\'aire vaut $240~\unit{m^2}$',
            r'convertir $3$ m en $300$ cm, calculer $300 \times 80$, puis diviser par $100$',
            r'calculer $3 \times 80$, puis diviser par $10$'],
           [r'Les deux longueurs doivent être dans la **même unité**, ici le mètre : $3 \times 0{,}8 ='
            r' 2{,}4~\unit{m^2}$.',
            r'$3 \times 80$ mélange des mètres et des centimètres. $300 \times 80 = 24\,000~\unit{cm^2}$,'
            r' et $1~\unit{m^2} = 10\,000~\unit{cm^2}$ : il faudrait diviser par $10\,000$, pas par $100$.'
            r' Diviser par $10$ ne convertit rien.'],
           r'Dans quelle unité doivent être les deux longueurs ?'),
     choix(r'Un rectangle mesure $1{,}5$ m sur $40$ cm. On veut son aire en $\unit{cm^2}$.' + '\n\n' + r'On peut :',
           r'convertir $1{,}5$ m en $150$ cm, puis calculer $150 \times 40$',
           [r'calculer $1{,}5 \times 40$ : l\'aire vaut $60~\unit{cm^2}$',
            r'convertir $40$ cm en $0{,}4$ m, calculer $1{,}5 \times 0{,}4$, puis multiplier par $100$',
            r'calculer $1{,}5 \times 40$, puis multiplier par $10$'],
           [r'Les deux longueurs doivent être dans la **même unité**, ici le centimètre : $150 \times 40 ='
            r' 6\,000~\unit{cm^2}$.',
            r'$1{,}5 \times 40$ mélange des mètres et des centimètres. $1{,}5 \times 0{,}4 = 0{,}6~'
            r'\unit{m^2}$, et $1~\unit{m^2} = 10\,000~\unit{cm^2}$ : il faudrait multiplier par $10\,000$,'
            r' pas par $100$. Multiplier par $10$ ne convertit rien.'],
           r'Dans quelle unité doivent être les deux longueurs ?')],
    specs_choix(0, 'convertir en m', ['sans convertir', '÷ 100', '÷ 10'])
    + specs_choix(1, 'convertir en cm', ['sans convertir', '× 100', '× 10']),
    'Choix : convertir les longueurs dans la même unité avant de multiplier (aire en m², en cm²) ; pièges :'
    ' sans convertir, conversion d\'aire par 100, par 10', intent='method', delay=40))

M_A4_SANS = 'Tu as multiplié des mètres par des centimètres : convertis d\'abord la hauteur en mètres.'
M_A4_10 = 'Tu as converti les centimètres en mètres en divisant par 10 : $1$ m $= 100$ cm, on divise par'\
    ' 100.'
M_A4_1000 = 'Tu as divisé par 1 000 : $1$ m $= 100$ cm, la hauteur en mètres s\'obtient en divisant par'\
    ' 100.'
M_A4_SANSC = 'Tu as multiplié des décimètres par des centimètres : convertis d\'abord la base en'\
    ' centimètres.'
M_A4_SANS2 = 'Tu as oublié de diviser par 2 : l\'aire d\'un triangle est base × hauteur ÷ 2.'
M_A4_X100 = 'Tu as calculé sans convertir, puis multiplié l\'aire par 100 : seule la base est en'\
    ' décimètres, il faut la convertir en centimètres avant de calculer.'
_a4_0, _a4_0s = saisie(
    r'Un parallélogramme a une base de ${{eval:u/10;d}}$ m et une hauteur associée de ${{eval:10*k}}$ cm.'
    + '\n\nAire $= ?~\\unit{m^2}$',
    '{{eval:u*k/100}}', lambda t: Fr(t['u'] * t['k'], 100),
    [Err('{{eval:u*k}}', M_A4_SANS, 'sans convertir', lambda t: t['u'] * t['k']),
     Err('{{eval:u*k/10}}', M_A4_10, 'conversion par 10', lambda t: Fr(t['u'] * t['k'], 10)),
     Err('{{eval:u*k/1000}}', M_A4_1000, 'conversion par 1 000', lambda t: Fr(t['u'] * t['k'], 1000))],
    [r'La hauteur en mètres : ${{eval:10*k}}$ cm $= {{eval:k/10;d}}$ m.',
     r'$\mathcal{A} = {{eval:u/10;d}} \times {{eval:k/10;d}} = \textcolor{{{color:primary.0}}}'
     r'{{{eval:u*k/100;d}}}~\unit{m^2}$.'],
    r'Les deux longueurs sont-elles dans la même unité ?',
    [('u', '12..48'), ('k', '3..9')], [('u', R(12, 48)), ('k', R(3, 9))], lambda t: t['u'] % 10 != 0,
    ['mod(u,10)!=0'], decimal=True)
_a4_1, _a4_1s = saisie(
    r'Un triangle a une base de ${{b}}$ dm et une hauteur associée de ${{h}}$ cm.'
    + '\n\nAire $= ?~\\unit{cm^2}$',
    '{{eval:5*b*h}}', lambda t: 5 * t['b'] * t['h'],
    [Err('{{eval:b*h/2}}', M_A4_SANSC, 'sans convertir', lambda t: Fr(t['b'] * t['h'], 2)),
     Err('{{eval:10*b*h}}', M_A4_SANS2, 'oubli du ÷ 2', lambda t: 10 * t['b'] * t['h']),
     Err('{{eval:50*b*h}}', M_A4_X100, 'aire × 100', lambda t: 50 * t['b'] * t['h'])],
    [r'La base en centimètres : ${{b}}$ dm $= {{eval:10*b}}$ cm.',
     r'$\mathcal{A} = {{eval:10*b}} \times {{h}} \div 2 = \textcolor{{{color:primary.0}}}{{{eval:5*b*h}}}'
     r'~\unit{cm^2}$.'],
    r'Les deux longueurs sont-elles dans la même unité ?',
    [('b', '2..6'), ('h', '4..15')], [('b', R(2, 6)), ('h', R(4, 15))], lambda t: True, decimal=True)
ajouter('26-A4-aire-avec-deux-unites', modele(
    'Aire avec deux unités de longueur', '5-074', N_CONV, [_a4_0, _a4_1],
    _a4_0s(0, lambda t: {'u': t['u'], 'k': t['k']}) + _a4_1s(1, lambda t: {'b': t['b'], 'h': t['h']}),
    'Saisie : parallélogramme, base en m et hauteur en cm, aire en m² (erreurs : sans convertir, par 10,'
    ' par 1 000) ; triangle, base en dm et hauteur en cm, aire en cm² (erreurs : sans convertir, oubli du'
    ' ÷ 2, aire × 100)', delay=50))


# =============================================================================================
# Étapes à ranger : ordre affiché relevé par ranger-attendus.ts sous les variables des specs
# =============================================================================================

ORDRES = {
    '06-M3': (['3', '0', '1', '2'], None),
    '10-M5': (['2', '0', '1'], {'k': 1}),
}


def poser_specs_ranger():
    for nom, m in MODELES:
        for prefixe, (ordre, variables) in ORDRES.items():
            if nom.startswith(prefixe) and ordre:
                m['testSpecs'] = specs_ranger(0, ordre, variables)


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
