"""Écrit les 33 modèles neufs du chantier series-5e-triangles (5e, « Prouver avec les angles : les
triangles ») dans scripts/questions/5e-series-triangles/.

Phase 0 validée par David le 2026-12-19 : docs/wip/series-5e-triangles-progress.md, section
« Lot des modèles : phase 0 », groupes A à I (C1 à C10, M1 à M7, D1 à D5, G1 à G3, A1, A2, P1 à P6).

Formes (comme le lot series-5e-symetrie) :
- Cours : cartes (C3, C5, C7, C9 : `courseCard`) et vrai/faux (`melanger: non`, Vrai = 0, Faux = 1).
- Méthodes : choix SIMPLE (bonne proposition en premier, index 0) ou étapes à ranger (ordre affiché relevé
  par scripts/questions/ranger-attendus.ts).
- Démonstrations : étapes à ranger, choix, vrai/faux ; intention `proof`.
- Algorithmes : tortue ; intention `algorithm`.
- Applications et Problèmes à saisie : erreurs prévues vérifiées par script sur TOUS les tirages.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Usage : python3 docs/wip/questions/series-5e-triangles.py scripts/questions/5e-series-triangles
"""
import itertools
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_TRI = 'Géométrie > Figures planes > triangles'
N_AIRE = 'Grandeurs et mesures > Aires > triangle quelconque'
N_VAR = 'Algorithmique > Variables et instructions'
N_BOU = 'Algorithmique > Boucles > boucle bornée'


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


# ---------------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------------

def fig_para(angles, description, parallele=True):
    """Triangle ABC (B, C en bas), et la droite (d) parallèle à (BC) passant par A, avec E à gauche et F à
    droite de A. `angles` : [(nom, texte)] parmi 'EAB', 'BAC', 'FAC', 'ABC', 'ACB' (texte = '' : arc seul)."""
    arcs = {'EAB': ('E, A, B', '1.55, 3.75'), 'BAC': ('B, A, C', '3.2, 2.85'),
            'FAC': ('C, A, F', '4.55, 3.95'), 'ABC': ('C, B, A', '1.75, 0.85'),
            'ACB': ('A, C, B', '6.2, 0.65')}
    couleurs = {'EAB': 'bleu', 'ABC': 'bleu', 'FAC': 'rouge', 'ACB': 'rouge', 'BAC': 'vert'}
    lignes = ['B = point(0, 0, etiquette="bas-gauche")', 'C = point(8, 0, etiquette="bas-droite")',
              'A = point(3, 4.5, etiquette="haut")', 'triangle(A, B, C)']
    if parallele:
        lignes += ['E = point(-1, 4.5, etiquette="haut")', 'F = point(9.5, 4.5, etiquette="haut")',
                   'droite(E, F)', 'texte(9.9, 4.0, "(d)")']
    for nom, texte in angles:
        pts, pos = arcs[nom]
        lignes.append(f'angle({pts}, couleur="{couleurs[nom]}")')
        if texte:
            lignes.append(f'texte({pos}, "{texte}")')
    return ('\n\n```figure\nfenetre: -1.6 ; 10.6 ; -1 ; 5.6\ngrille: non\ndescription: ' + description
            + '\n---\n' + '\n'.join(lignes) + '\n```')


FIG_HAUTEURS = '''

```figure
fenetre: -0.5 ; 15 ; -1 ; 5.4
grille: non
description: À gauche, un triangle ABC aux trois angles aigus et sa hauteur [AH], perpendiculaire à [BC], en bleu. À droite, un triangle DEF qui a un angle obtus en E : le pied K de la hauteur issue de D est sur le prolongement de [EF], en pointillés.
---
B = point(0, 0, etiquette="bas-gauche")
C = point(6, 0, etiquette="bas-droite")
A = point(2, 4.5, etiquette="haut")
triangle(A, B, C)
H = point(2, 0, etiquette="bas")
segment(A, H, couleur="bleu", epaisseur=2)
angle(C, H, A, marque="carre")
E = point(10, 0, etiquette="bas")
F = point(14.5, 0, etiquette="bas-droite")
D = point(8, 4, etiquette="haut")
triangle(D, E, F)
K = point(8, 0, etiquette="bas")
segment(K, E, trait="pointilles")
segment(D, K, couleur="bleu", epaisseur=2)
angle(E, K, D, marque="carre")
```'''

FIG_TROIS_DROITES = '''

```figure
fenetre: -0.8 ; 8.8 ; -1.6 ; 5.6
grille: non
description: Un triangle ABC ; M est le milieu de [BC], codé. En bleu la médiane [AM] ; en gris pointillé la hauteur [AH] ; en rouge la médiatrice de [BC], perpendiculaire à [BC] en M.
---
B = point(0, 0, etiquette="bas-gauche")
C = point(8, 0, etiquette="bas-droite")
A = point(1, 4.5, etiquette="haut")
triangle(A, B, C)
M = point(4, 0, etiquette="bas")
marque_segment(B, M)
marque_segment(M, C)
segment(A, M, couleur="bleu", epaisseur=2)
H = point(1, 0, etiquette="bas")
segment(A, H, trait="pointilles", couleur="gris")
angle(C, H, A, marque="carre")
M2 = point(4, 5.2, visible=faux)
M3 = point(4, -1.4, visible=faux)
segment(M3, M2, couleur="rouge")
angle(C, M, M2, marque="carre")
```'''

FIG_MEDIANE = '''

```figure
fenetre: -0.8 ; 8.8 ; -1 ; 5.4
grille: non
description: Un triangle ABC et sa médiane [AM], en bleu : M est le milieu de [BC], codé par deux traits égaux. La figure n'est pas en vraie grandeur.
---
B = point(0, 0, etiquette="bas-gauche")
C = point(8, 0, etiquette="bas-droite")
A = point(5.5, 4.5, etiquette="haut")
triangle(A, B, C)
M = point(4, 0, etiquette="bas")
marque_segment(B, M)
marque_segment(M, C)
segment(A, M, couleur="bleu", epaisseur=2)
```'''

FIG_PARTICULIERS = '''

```figure
fenetre: -0.5 ; 15.5 ; -2.6 ; 5.6
grille: non
description: À gauche, un triangle ABC isocèle en A ; la hauteur issue de A, en bleu, tombe au milieu H de [BC] : c'est aussi la médiane et la médiatrice de [BC]. À droite, un triangle DEF rectangle en D et son cercle circonscrit, dont le centre O est le milieu de l'hypoténuse [EF].
---
B = point(0, 0, etiquette="bas-gauche")
C = point(6, 0, etiquette="bas-droite")
A = point(3, 4.8, etiquette="haut")
triangle(A, B, C)
marque_segment(A, B)
marque_segment(A, C)
H = point(3, 0, etiquette="bas")
segment(A, H, couleur="bleu", epaisseur=2)
angle(C, H, A, marque="carre")
marque_segment(B, H, traits=2)
marque_segment(H, C, traits=2)
D = point(9.5, 0, etiquette="bas-gauche")
E = point(14.5, 0, etiquette="bas-droite")
F = point(9.5, 3.6, etiquette="haut")
triangle(D, E, F)
angle(E, D, F, marque="carre")
O = milieu(E, F, etiquette="haut-droite")
cercle_circonscrit(D, E, F, couleur="bleu")
```'''

FIG_POINCON = '''

```figure
fenetre: -1 ; 11 ; -1 ; 4.8
grille: non
description: Le pignon d'un toit : un triangle ABC isocèle en A, de base [BC] au sol. Le poinçon [AH], en bleu, descend du sommet A perpendiculairement à [BC]. La figure n'est pas en vraie grandeur.
---
B = point(0, 0, etiquette="bas-gauche")
C = point(10, 0, etiquette="bas-droite")
A = point(5, 3.8, etiquette="haut")
triangle(A, B, C)
marque_segment(A, B)
marque_segment(A, C)
H = point(5, 0, etiquette="bas")
segment(A, H, couleur="bleu", epaisseur=2)
angle(C, H, A, marque="carre")
```'''

FIG_AIRE = '''

```figure
fenetre: -0.5 ; 15.5 ; -1 ; 5.4
grille: non
description: À gauche, un triangle ABC aux angles aigus : la base [BC] et la hauteur associée [AH], perpendiculaire à [BC], en bleu. À droite, un triangle DEF qui a un angle obtus en E : la hauteur [DK] associée à la base [EF] tombe sur le prolongement de [EF], en pointillés.
---
B = point(0, 0, etiquette="bas-gauche")
C = point(6, 0, etiquette="bas-droite")
A = point(2, 4.5, etiquette="haut")
polygone(A, B, C, remplissage="bleu")
H = point(2, 0, etiquette="bas")
segment(A, H, couleur="bleu", epaisseur=2)
angle(C, H, A, marque="carre")
E = point(10, 0, etiquette="bas")
F = point(15, 0, etiquette="bas-droite")
D = point(8, 4, etiquette="haut")
polygone(D, E, F, remplissage="bleu")
K = point(8, 0, etiquette="bas")
segment(K, E, trait="pointilles")
segment(D, K, couleur="bleu", epaisseur=2)
angle(E, K, D, marque="carre")
```'''


def fig_trois_longueurs(obtus, textes, description):
    """Triangle ABC, base [BC] en bas, hauteur [AH] en pointillés bleus ; `textes` = (BC, AB, AH)."""
    bc, ab, ah = textes
    if obtus:
        corps = ['B = point(3, 0, etiquette="bas")', 'C = point(9, 0, etiquette="bas-droite")',
                 'A = point(0.5, 4, etiquette="haut")', 'triangle(A, B, C)',
                 'H = point(0.5, 0, etiquette="bas-gauche")', 'segment(H, B, trait="pointilles")',
                 'segment(A, H, couleur="bleu", trait="pointilles", epaisseur=2)',
                 'angle(B, H, A, marque="carre")',
                 f'texte(6, -0.55, "{bc}")', f'texte(2.35, 2.25, "{ab}")', f'texte(-0.4, 2, "{ah}")']
    else:
        corps = ['B = point(0, 0, etiquette="bas-gauche")', 'C = point(8, 0, etiquette="bas-droite")',
                 'A = point(2.5, 4.5, etiquette="haut")', 'triangle(A, B, C)',
                 'H = point(2.5, 0, etiquette="bas")',
                 'segment(A, H, couleur="bleu", trait="pointilles", epaisseur=2)',
                 'angle(C, H, A, marque="carre")',
                 f'texte(5.2, -0.55, "{bc}")', f'texte(0.65, 2.6, "{ab}")', f'texte(3.1, 2, "{ah}")']
    return ('\n\n```figure\nfenetre: -1.2 ; 9.8 ; -1.2 ; 5.4\ngrille: non\ndescription: ' + description
            + '\n---\n' + '\n'.join(corps) + '\n```')


def fig_facade(textes, description, cote_totale=False):
    """Façade : rectangle ABCD (AB au sol) surmonté du pignon DCE ; `textes` = [(x, y, texte)]."""
    corps = ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(8, 0, etiquette="bas-droite")',
             'C = point(8, 4, etiquette="droite")', 'D = point(0, 4, etiquette="gauche")',
             'E = point(4, 6.5, etiquette="haut")', 'polygone(A, B, C, D, remplissage="bleu")',
             'polygone(D, C, E, remplissage="orange")', 'I = point(4, 4, visible=faux)',
             'segment(E, I, trait="pointilles")', 'angle(C, I, E, marque="carre")']
    if cote_totale:
        corps += ['K1 = point(9.2, 0, visible=faux)', 'K2 = point(9.2, 6.5, visible=faux)',
                  'segment(K1, K2, couleur="gris")', 'segment(E, K2, trait="pointilles", couleur="gris")',
                  'segment(B, K1, trait="pointilles", couleur="gris")']
    corps += [f'texte({x}, {y}, "{t}")' for x, y, t in textes]
    return ('\n\n```figure\nfenetre: -1.6 ; 10.6 ; -1.2 ; 7.4\ngrille: non\ndescription: ' + description
            + '\n---\n' + '\n'.join(corps) + '\n```')


SOMME = r'Dans un triangle, la somme des trois angles vaut $180^\circ$.'

# =============================================================================================
# A. Somme des angles d'un triangle (5-058)
# =============================================================================================

ajouter('01-C1-vrai-faux-angles-triangle', modele(
    'Cours : vrai ou faux sur les angles d\'un triangle', '5-058', N_TRI,
    [vrai_faux(r'Un triangle peut avoir deux angles droits.', False,
               [r'Deux angles droits font déjà $90^\circ + 90^\circ = 180^\circ$.',
                r'Il ne resterait rien pour le troisième angle : c\'est impossible. ' + SOMME],
               r'Combien resterait-il pour le troisième angle ?'),
     vrai_faux(r'Dans un triangle rectangle, la somme des deux angles aigus vaut $90^\circ$.', True,
               [r'L\'angle droit mesure $90^\circ$, et les trois angles font $180^\circ$.',
                r'Les deux autres font donc ensemble $180^\circ - 90^\circ = 90^\circ$.'],
               r'Que reste-t-il de $180^\circ$ quand on enlève l\'angle droit ?'),
     vrai_faux(r'Un triangle isocèle peut avoir deux angles de $100^\circ$.', False,
               [r'Deux angles de $100^\circ$ font déjà $200^\circ$, plus que $180^\circ$.',
                r'Dans un triangle isocèle, les deux angles égaux sont toujours aigus.'],
               r'Additionne les deux angles égaux.'),
     vrai_faux(r'Si deux triangles ont deux angles égaux deux à deux, alors leurs troisièmes angles sont'
               r' égaux aussi.', True,
               [r'Dans chaque triangle, le troisième angle vaut $180^\circ$ moins la somme des deux autres.',
                r'Les deux autres étant les mêmes, le troisième angle est le même.'],
               r'Comment calcule-t-on le troisième angle d\'un triangle ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : deux angles droits, angles aigus d\'un triangle rectangle, isocèle à deux angles de'
    ' 100°, troisième angle déterminé par les deux autres', intent='course', delay=20))

ajouter('02-M1-methode-somme-ou-alternes-internes', modele(
    'Méthode : somme des angles ou angles alternes-internes ?', '5-058', N_TRI,
    [choix(r'Sur la figure, on connaît $\widehat{ABC}$ et $\widehat{BAC}$, et on cherche $\widehat{ACB}$.'
           + fig_para([('ABC', '{{b}}°'), ('BAC', '{{a}}°'), ('ACB', '?')],
                      'Un triangle ABC ; les angles en B et en A sont marqués avec leurs mesures, l\'angle'
                      ' en C d\'un point d\'interrogation. La figure n\'est pas en vraie grandeur.',
                      parallele=False) + '\n\nQuelle propriété utiliser ?',
           r'la somme des angles d\'un triangle',
           [r'les angles alternes-internes', r'les angles opposés par le sommet',
            r'aucune : je mesure l\'angle au rapporteur'],
           [r'Les trois angles sont ceux d\'un même triangle : ' + SOMME,
            r'Il n\'y a ici ni droites parallèles, ni angles opposés par le sommet ; et une figure qui'
            r' n\'est pas en vraie grandeur ne se mesure pas.'],
           r'Les trois angles appartiennent-ils au même triangle ?',
           [('a', '40..80'), ('b', '35..70')]),
     choix(r'Sur la figure, la droite $(d)$ est parallèle à $(BC)$. On connaît $\widehat{ABC}$ et on'
           r' cherche $\widehat{EAB}$.'
           + fig_para([('ABC', '{{b}}°'), ('EAB', '?')],
                      'Un triangle ABC et la droite (d) parallèle à (BC) passant par A, avec les points E'
                      ' et F. L\'angle ABC est marqué avec sa mesure, l\'angle EAB d\'un point'
                      ' d\'interrogation. La figure n\'est pas en vraie grandeur.')
           + '\n\nQuelle propriété utiliser ?',
           r'les angles alternes-internes',
           [r'la somme des angles d\'un triangle', r'les angles supplémentaires',
            r'aucune : je mesure l\'angle au rapporteur'],
           [r'$\widehat{EAB}$ et $\widehat{ABC}$ sont **alternes-internes** : de part et d\'autre de la'
            r' sécante $(AB)$, entre les droites $(d)$ et $(BC)$.',
            r'Comme $(d) \parallel (BC)$, ils ont la même mesure. $\widehat{EAB}$ n\'est pas un angle du'
            r' triangle : la somme des angles ne sert pas ici.'],
           r'$\widehat{EAB}$ est-il un angle du triangle ? Où est-il par rapport à la sécante $(AB)$ ?',
           [('b', '35..70')])],
    specs_choix(0, 'somme des angles', ['alternes-internes', 'opposés', 'mesurer'], {'a': 60, 'b': 50})
    + specs_choix(1, 'alternes-internes', ['somme', 'supplémentaires', 'mesurer'], {'b': 50}),
    'Choix : somme des angles (trois angles d\'un triangle) ou angles alternes-internes (parallèle à (BC)'
    ' par A) ; pièges : opposés par le sommet, supplémentaires, mesurer', intent='method', delay=30))

M_P1_SOMME = 'Tu as additionné les deux angles connus : l\'angle cherché est ce qu\'il reste de 180°.'
M_P1_UN = 'Tu n\'as retiré de 180° qu\'un des deux angles connus du triangle.'
M_P1_DEUX = 'Tu n\'as retiré de 180° qu\'un angle : il faut retirer les deux angles connus du triangle.'
_p1_cond = ['x!=y', '(x+y-90)*(2*x+y-180)*(x+2*y-180)!=0']
_p1_filtre = lambda t: (t['x'] != t['y'] and t['x'] + t['y'] != 90 and 2 * t['x'] + t['y'] != 180
                        and t['x'] + 2 * t['y'] != 180)
_p1_dom = [('x', R(40, 75)), ('y', R(40, 80))]
_p1_filtre2 = lambda t: _p1_filtre(t) and 180 - t['x'] - t['y'] >= 25
_p1_0, _p1_0s = saisie(
    r'La droite $(d)$ passe par $A$ et elle est parallèle à $(BC)$. On sait que $\widehat{EAB} ='
    r' {{x}}^\circ$ et $\widehat{BAC} = {{y}}^\circ$.'
    + fig_para([('EAB', '{{x}}°'), ('BAC', '{{y}}°'), ('ACB', '?')],
               'Un triangle ABC et la droite (d) parallèle à (BC) passant par A, avec les points E et F.'
               ' Les angles EAB et BAC sont marqués avec leurs mesures, l\'angle ACB d\'un point'
               ' d\'interrogation. La figure n\'est pas en vraie grandeur.')
    + '\n\n$\\widehat{ACB} = ?^\\circ$',
    '{{eval:180-x-y}}', lambda t: 180 - t['x'] - t['y'],
    [Err('{{eval:x+y}}', M_P1_SOMME, 'x + y', lambda t: t['x'] + t['y']),
     Err('{{eval:180-x}}', M_P1_UN, '180 − x', lambda t: 180 - t['x']),
     Err('{{eval:180-y}}', M_P1_DEUX, '180 − y', lambda t: 180 - t['y'])],
    [r'$\widehat{EAB}$ et $\widehat{ABC}$ sont alternes-internes et $(d) \parallel (BC)$ : $\widehat{ABC}'
     r' = \widehat{EAB} = {{x}}^\circ$.',
     SOMME,
     r'$\widehat{ACB} = 180 - {{x}} - {{y}} = \textcolor{{{color:primary.0}}}{{{eval:180-x-y}}}^\circ$.'],
    r'Commence par trouver un deuxième angle du triangle $ABC$ grâce à la parallèle.',
    [('x', '40..75'), ('y', '40..80')], _p1_dom, _p1_filtre2, _p1_cond + ['180-x-y>=25'])
_p1_1, _p1_1s = saisie(
    r'La droite $(d)$ passe par $A$ et elle est parallèle à $(BC)$. On sait que $\widehat{FAC} ='
    r' {{x}}^\circ$ et $\widehat{ABC} = {{y}}^\circ$.'
    + fig_para([('FAC', '{{x}}°'), ('ABC', '{{y}}°'), ('BAC', '?')],
               'Un triangle ABC et la droite (d) parallèle à (BC) passant par A, avec les points E et F.'
               ' Les angles FAC et ABC sont marqués avec leurs mesures, l\'angle BAC d\'un point'
               ' d\'interrogation. La figure n\'est pas en vraie grandeur.')
    + '\n\n$\\widehat{BAC} = ?^\\circ$',
    '{{eval:180-x-y}}', lambda t: 180 - t['x'] - t['y'],
    [Err('{{eval:x+y}}', M_P1_SOMME, 'x + y', lambda t: t['x'] + t['y']),
     Err('{{eval:180-x}}', M_P1_UN, '180 − x', lambda t: 180 - t['x']),
     Err('{{eval:180-y}}', M_P1_DEUX, '180 − y', lambda t: 180 - t['y'])],
    [r'$\widehat{FAC}$ et $\widehat{ACB}$ sont alternes-internes et $(d) \parallel (BC)$ : $\widehat{ACB}'
     r' = \widehat{FAC} = {{x}}^\circ$.',
     SOMME,
     r'$\widehat{BAC} = 180 - {{x}} - {{y}} = \textcolor{{{color:primary.0}}}{{{eval:180-x-y}}}^\circ$.'],
    r'Commence par trouver un deuxième angle du triangle $ABC$ grâce à la parallèle.',
    [('x', '40..75'), ('y', '40..80')], _p1_dom, _p1_filtre2, _p1_cond + ['180-x-y>=25'])
_vx = lambda t: {'x': t['x'], 'y': t['y']}
ajouter('03-P1-probleme-triangle-et-parallele', modele(
    'Problème : un triangle et une parallèle', '5-058', N_TRI, [_p1_0, _p1_1],
    _p1_0s(0, _vx) + _p1_1s(1, _vx),
    'Saisie : (d) parallèle à (BC) par A, un angle alterne-interne et un angle du triangle donnés, le'
    ' troisième angle ; erreurs : somme des deux angles, un seul angle retiré de 180°', delay=60))

M_P2_PLAT = 'Tu as retiré l\'angle de 180°, comme pour un angle plat : le troisième angle du triangle est'\
    ' l\'angle droit, qu\'il faut retirer aussi.'
M_P2_MEME = 'Tu as recopié l\'angle au sol : les deux angles aigus d\'un triangle rectangle font ensemble 90°.'
M_P2_UN = 'Tu n\'as retiré qu\'un angle à la base : les deux angles à la base sont égaux, il faut retirer les'\
    ' deux.'
M_P2_90 = 'Tu as fait comme si le triangle était rectangle : il est isocèle, ses deux angles à la base sont'\
    ' égaux.'
M_P2_DOUBLE = 'Tu as additionné les deux angles à la base : l\'angle au sommet est ce qu\'il reste de 180°.'
_p2_0, _p2_0s = saisie(
    r'Une échelle est posée contre un mur vertical, sur un sol horizontal. Elle fait avec le sol un angle'
    r' de ${{a}}^\circ$.' + '\n\nQuel angle fait-elle avec le mur ?\n\n$\\text{angle} = ?^\\circ$',
    '{{eval:90-a}}', lambda t: 90 - t['a'],
    [Err('{{eval:180-a}}', M_P2_PLAT, '180 − a', lambda t: 180 - t['a']),
     Err('{{a}}', M_P2_MEME, 'a recopié', lambda t: t['a'])],
    [r'Le mur, le sol et l\'échelle forment un triangle **rectangle** : l\'angle entre le mur et le sol'
     r' est droit.',
     SOMME + r' Il reste $180 - 90 - {{a}} = \textcolor{{{color:primary.0}}}{{{eval:90-a}}}^\circ$.'],
    r'Dessine le triangle formé par le mur, le sol et l\'échelle : quels sont ses angles ?',
    [('a', '55..80')], [('a', R(55, 80))], lambda t: True)
_p2_1, _p2_1s = saisie(
    r'Le pignon d\'une maison est un triangle **isocèle** : ses deux pans de toit ont la même longueur.'
    r' Chaque pan fait avec le plancher du grenier un angle de ${{p}}^\circ$.'
    + '\n\nQuel est l\'angle au sommet du toit ?\n\n$\\text{angle} = ?^\\circ$',
    '{{eval:180-2*p}}', lambda t: 180 - 2 * t['p'],
    [Err('{{eval:180-p}}', M_P2_UN, '180 − p', lambda t: 180 - t['p']),
     Err('{{eval:90-p}}', M_P2_90, '90 − p', lambda t: 90 - t['p']),
     Err('{{eval:2*p}}', M_P2_DOUBLE, '2p', lambda t: 2 * t['p'])],
    [r'Le triangle est isocèle : ses deux angles à la base mesurent ${{p}}^\circ$ chacun.',
     SOMME + r' Angle au sommet : $180 - {{p}} - {{p}} = \textcolor{{{color:primary.0}}}{{{eval:180-2*p}}}'
     r'^\circ$.'],
    r'Combien d\'angles mesurent ${{p}}^\circ$ dans ce triangle ?',
    [('p', '25..50')], [('p', R(25, 50))], lambda t: t['p'] not in (30, 45), ['p!=30', 'p!=45'])
ajouter('04-P2-probleme-angles-triangle-situation', modele(
    'Problème : les angles d\'un triangle en situation', '5-058', N_TRI, [_p2_0, _p2_1],
    _p2_0s(0, lambda t: {'a': t['a']}) + _p2_1s(1, lambda t: {'p': t['p']}),
    'Saisie : échelle contre un mur (triangle rectangle), pignon isocèle (angle au sommet) ; erreurs :'
    ' angle plat, angle recopié, un seul angle à la base, triangle pris pour rectangle, somme', delay=45))

# =============================================================================================
# B. Démontrer la somme des angles (5-130)
# =============================================================================================

FIG_DEMO = fig_para([('EAB', ''), ('ABC', ''), ('FAC', ''), ('ACB', ''), ('BAC', '')],
                    'Un triangle ABC et la droite (d) parallèle à (BC) passant par A, avec E à gauche et F à'
                    ' droite de A. Les angles EAB et ABC sont marqués en bleu, FAC et ACB en rouge, BAC en'
                    ' vert.')
_d1 = modele(
    'Démonstration : la somme des angles d\'un triangle', '5-130', N_TRI,
    [ranger(r'On veut démontrer que, dans le triangle $ABC$, $\widehat{ABC} + \widehat{BAC} + \widehat{ACB}'
            r' = 180^\circ$.' + FIG_DEMO + '\n\nRange les étapes de la démonstration dans l\'ordre.',
            [r'On trace la droite $(d)$ parallèle à $(BC)$ qui passe par $A$.',
             r'$(d) \parallel (BC)$, et $\widehat{EAB}$ et $\widehat{ABC}$ sont alternes-internes : donc'
             r' $\widehat{EAB} = \widehat{ABC}$.',
             r'De même, $\widehat{FAC}$ et $\widehat{ACB}$ sont alternes-internes : donc $\widehat{FAC} ='
             r' \widehat{ACB}$.',
             r'$\widehat{EAB}$, $\widehat{BAC}$ et $\widehat{FAC}$ forment l\'angle plat $\widehat{EAF}$,'
             r' donc $\widehat{ABC} + \widehat{BAC} + \widehat{ACB} = 180^\circ$.'],
            [r'On commence par tracer la droite qui fait apparaître des angles alternes-internes : la'
             r' parallèle à $(BC)$ par $A$.',
             r'Avec la sécante $(AB)$, puis avec la sécante $(AC)$, on trouve deux angles égaux à ceux du'
             r' triangle en $B$ et en $C$.',
             r'En $A$, les trois angles mis bout à bout forment un angle plat : $180^\circ$.'],
            r'Par quoi faut-il commencer pour pouvoir parler d\'angles alternes-internes ?')],
    [], 'Étapes à ranger : parallèle à (BC) par A, deux paires d\'angles alternes-internes, angle plat',
    intent='proof', delay=60)
ajouter('05-D1-demonstration-somme-angles-etapes', _d1)

ajouter('06-D2-demonstration-somme-angles-justifier', modele(
    'Démonstration de la somme des angles : justifier une étape', '5-130', N_TRI,
    [choix(r'Pour démontrer que la somme des angles du triangle $ABC$ vaut $180^\circ$, on commence par'
           r' tracer une droite. Laquelle ?',
           r'la droite parallèle à $(BC)$ qui passe par $A$',
           [r'la droite perpendiculaire à $(BC)$ qui passe par $A$',
            r'la droite qui passe par $A$ et par le milieu de $[BC]$',
            r'la médiatrice du segment $[BC]$'],
           [r'Une parallèle à $(BC)$ fait apparaître des angles **alternes-internes** avec les sécantes'
            r' $(AB)$ et $(AC)$.',
            r'Ces angles sont égaux aux angles du triangle en $B$ et en $C$, et ils se placent en $A$.'],
           r'Quelle propriété du chapitre précédent fait intervenir deux droites parallèles ?'),
     choix(r'Dans la démonstration, $(d)$ est la parallèle à $(BC)$ passant par $A$, et $E$ est un point de'
           r' $(d)$.' + FIG_DEMO + '\n\n' + r'Pourquoi $\widehat{EAB} = \widehat{ABC}$ ?',
           r'ce sont des angles alternes-internes formés par deux droites parallèles',
           [r'ce sont des angles opposés par le sommet', r'ce sont des angles correspondants',
            r'on les a mesurés au rapporteur'],
           [r'$\widehat{EAB}$ et $\widehat{ABC}$ sont de part et d\'autre de la sécante $(AB)$, entre $(d)$'
            r' et $(BC)$ : ils sont **alternes-internes**.',
            r'Comme $(d) \parallel (BC)$, ils ont la même mesure. Une mesure ne prouve rien.'],
           r'Où sont ces deux angles par rapport à la sécante $(AB)$ ?'),
     choix(r'Dans la démonstration, on a obtenu $\widehat{EAB} = \widehat{ABC}$ et $\widehat{FAC} ='
           r' \widehat{ACB}$.' + FIG_DEMO + '\n\n' + r'Pourquoi $\widehat{EAB} + \widehat{BAC} + \widehat{FAC} = 180^\circ$ ?',
           r'ces trois angles forment l\'angle plat $\widehat{EAF}$',
           [r'ce sont les trois angles d\'un triangle', r'ces trois angles sont égaux',
            r'on l\'a vérifié sur plusieurs triangles'],
           [r'$E$, $A$ et $F$ sont alignés sur $(d)$ : les trois angles en $A$, mis bout à bout, forment'
            r' un angle plat, qui mesure $180^\circ$.',
            r'Dire « ce sont les angles d\'un triangle » serait utiliser ce qu\'on veut démontrer.'],
           r'Comment sont placés les points $E$, $A$ et $F$ ?')],
    specs_choix(0, 'parallèle', ['perpendiculaire', 'médiane', 'médiatrice'])
    + specs_choix(1, 'alternes-internes', ['opposés', 'correspondants', 'mesurés'])
    + specs_choix(2, 'angle plat', ['angles du triangle', 'égaux', 'vérifié']),
    'Choix : la droite à tracer, pourquoi deux angles sont égaux, pourquoi la somme vaut 180° ; pièges :'
    ' perpendiculaire, médiane, opposés, correspondants, mesure, raisonnement circulaire', intent='proof',
    delay=30))

ajouter('07-D3-demonstration-mesurer-n-est-pas-demontrer', modele(
    'Démonstration : mesurer n\'est pas démontrer', '5-130', N_TRI,
    [vrai_faux(r'Léo a mesuré au rapporteur les angles de dix triangles différents : à chaque fois, la'
               r' somme vaut $180^\circ$. Il a démontré que la somme des angles de **tous** les triangles'
               r' vaut $180^\circ$.', False,
               [r'Dix exemples, même justes, ne disent rien des autres triangles, et une mesure au'
                r' rapporteur n\'est jamais exacte.',
                r'Une démonstration utilise des propriétés vraies pour **tous** les triangles : la parallèle'
                r' à un côté, les angles alternes-internes, l\'angle plat.'],
               r'Dix triangles, est-ce tous les triangles ?'),
     vrai_faux(r'La démonstration de la somme des angles d\'un triangle utilise la propriété des angles'
               r' alternes-internes formés par deux droites parallèles.', True,
               [r'On trace la parallèle au côté $[BC]$ par $A$ : les angles alternes-internes ramènent en'
                r' $A$ les angles du triangle en $B$ et en $C$.',
                r'Avec l\'angle en $A$, ils forment un angle plat : $180^\circ$.'],
               r'Quelle droite trace-t-on au début de la démonstration ?')],
    specs_vf(0, False) + specs_vf(1, True),
    'Vrai ou faux : dix mesures ne démontrent pas ; la démonstration utilise les angles'
    ' alternes-internes', intent='proof', delay=25))

# =============================================================================================
# C. Construire un triangle (5-059)
# =============================================================================================

ajouter('08-C2-vrai-faux-donnees-construire-triangle', modele(
    'Cours : vrai ou faux sur les données pour construire un triangle', '5-059', N_TRI,
    [vrai_faux(r'Si on connaît deux côtés d\'un triangle et l\'angle qu\'ils forment, on peut construire ce'
               r' triangle.', True,
               [r'On trace le premier côté, puis l\'angle au rapporteur, et on reporte le second côté sur le'
                r' côté de l\'angle.',
                r'Il ne reste qu\'à relier les extrémités.'],
               r'Essaie de faire la construction dans ta tête, étape par étape.'),
     vrai_faux(r'Si on connaît les trois angles d\'un triangle, $50^\circ$, $60^\circ$ et $70^\circ$, on'
               r' peut construire **un seul** triangle.', False,
               [r'Les angles ne fixent pas la taille : on peut agrandir ou réduire le triangle sans changer'
                r' ses angles.',
                r'Il faut connaître au moins une longueur.'],
               r'Un petit triangle et un grand triangle peuvent-ils avoir les mêmes angles ?'),
     vrai_faux(r'On peut construire un triangle dont les côtés mesurent ${{a}}$ cm, ${{b}}$ cm et'
               r' ${{eval:a+b+d}}$ cm.', False,
               [r'Le plus long côté, ${{eval:a+b+d}}$ cm, est plus long que les deux autres réunis :'
                r' ${{a}} + {{b}} = {{eval:a+b}}$ cm.',
                r'Les deux arcs de cercle ne se coupent pas : le triangle n\'existe pas.'],
               r'Compare le plus long côté à la somme des deux autres.',
               [('a', '2..5'), ('b', '3..6'), ('d', '1..3')], ['a!=b']),
     vrai_faux(r'Si on connaît un côté d\'un triangle et les deux angles à ses extrémités, $100^\circ$ et'
               r' $90^\circ$, on peut construire ce triangle.', False,
               [r'$100^\circ + 90^\circ = 190^\circ$ : c\'est plus que $180^\circ$.',
                r'Les deux autres côtés ne se rencontrent pas : le triangle n\'existe pas.'],
               r'Additionne les deux angles connus.')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False, {'a': 3, 'b': 4, 'd': 1})
    + specs_vf(3, False),
    'Vrai ou faux : deux côtés et l\'angle compris, trois angles ne fixent pas la taille, trois longueurs'
    ' impossibles, deux angles de somme > 180°', intent='course', delay=20))

# =============================================================================================
# D. Tracer un triangle avec un programme (5-105, 5-106)
# =============================================================================================

ajouter('09-G1-tortue-triangle-equilateral-boucle', modele(
    'Tracer un triangle équilatéral avec une boucle (tortue)', '5-106', N_BOU,
    [{'statement': r'Fais tracer à la tortue le triangle équilatéral dessiné en gris, de côté ${{c}}$, en'
                   r' utilisant le bloc **répéter**.'
                   '\n\n```tortue\nattendu: répéter 3 [ avancer {{c}} ; tourner à gauche 120 ]\nmontrer: oui\n'
                   'comparer: forme\nblocs: 3\n```',
      'variables': [{'name': 'c', 'expression': '3..6'}],
      'correction': {'steps': [
          r'Un côté se trace en deux instructions : avancer de ${{c}}$, puis tourner.',
          r'À chaque coin, la tortue tourne de $120^\circ$, et non de $60^\circ$ : elle fait demi-tour'
          r' ($180^\circ$) moins l\'angle du triangle ($60^\circ$).',
          r'Le triangle a $3$ côtés : répéter $3$ [ avancer ${{c}}$ ; tourner à gauche $120$ ].']},
      'hint': r'De combien la tortue doit-elle tourner à chaque coin pour que le tracé se referme ?'},
     {'statement': r'Fais tracer à la tortue un triangle équilatéral de côté ${{c}}$, en utilisant le bloc'
                   r' **répéter**.'
                   '\n\n```tortue\nattendu: répéter 3 [ avancer {{c}} ; tourner à gauche 120 ]\n'
                   'comparer: forme\nblocs: 3\n```',
      'variables': [{'name': 'c', 'expression': '3..6'}],
      'correction': {'steps': [
          r'Un triangle équilatéral a trois côtés égaux et trois angles de $60^\circ$.',
          r'À chaque coin, la tortue tourne de $180^\circ - 60^\circ = 120^\circ$.',
          r'Programme : répéter $3$ [ avancer ${{c}}$ ; tourner à gauche $120$ ].']},
      'hint': r'Combien de fois faut-il répéter « avancer, tourner » ? De combien tourner ?'}],
    [spec('Triangle avec répéter', 0, 'répéter 3 [ avancer 4 ; tourner à gauche 120 ]', 'correct', {'c': '4'}),
     spec('Tourné à droite (même forme)', 0, 'répéter 3 [ avancer 4 ; tourner à droite 120 ]', 'correct',
          {'c': '4'}),
     spec('Erreur : tourner de 60°', 0, 'répéter 3 [ avancer 4 ; tourner à gauche 60 ]', 'incorrect',
          {'c': '4'}),
     spec('Erreur : mauvais côté', 0, 'répéter 3 [ avancer 3 ; tourner à gauche 120 ]', 'incorrect',
          {'c': '4'}),
     spec('Sans figure : triangle juste', 1, 'répéter 3 [ avancer 5 ; tourner à gauche 120 ]', 'correct',
          {'c': '5'}),
     spec('Erreur : quatre côtés', 1, 'répéter 4 [ avancer 5 ; tourner à gauche 90 ]', 'incorrect',
          {'c': '5'})],
    'Tortue : répéter 3 [avancer c ; tourner 120], avec ou sans figure, au plus 3 blocs', intent='algorithm',
    delay=60))

ajouter('10-G2-tortue-modifier-programme-triangle', modele(
    'Modifier le programme d\'un triangle (tortue)', '5-105', N_VAR,
    [{'statement': r'Le programme posé dans l\'espace de travail fait tracer à la tortue un triangle'
                   r' équilatéral de côté $3$.' + '\n\n' + r'Modifie-le pour qu\'elle trace un triangle'
                   r' équilatéral de côté ${{c}}$.'
                   '\n\n```tortue\nattendu: répéter 3 [ avancer {{c}} ; tourner à gauche 120 ]\ncomparer: forme\n'
                   'départ: répéter 3 [ avancer 3 ; tourner à gauche 120 ]\n```',
      'variables': [{'name': 'c', 'expression': '4..7'}],
      'correction': {'steps': [
          r'La longueur du côté est le nombre du bloc « avancer ».',
          r'On remplace $3$ par ${{c}}$ : répéter $3$ [ avancer ${{c}}$ ; tourner à gauche $120$ ].',
          r'Le nombre de répétitions et l\'angle ne changent pas : c\'est toujours un triangle équilatéral.']},
      'hint': r'Quel nombre du programme donne la longueur du côté ?'},
     {'statement': r'Ce programme devait tracer un triangle équilatéral de côté ${{c}}$, mais le tracé ne se'
                   r' referme pas.' + '\n\n' + r'Corrige-le.'
                   '\n\n```tortue\nattendu: répéter 3 [ avancer {{c}} ; tourner à gauche 120 ]\ncomparer: forme\n'
                   'départ: répéter 3 [ avancer {{c}} ; tourner à gauche 60 ]\n```',
      'variables': [{'name': 'c', 'expression': '3..6'}],
      'correction': {'steps': [
          r'En tournant de $60^\circ$, la tortue ne fait pas le bon angle : $60^\circ$ est l\'angle du'
          r' triangle, pas l\'angle dont elle doit tourner.',
          r'Elle doit tourner de $180^\circ - 60^\circ = 120^\circ$ à chaque coin.',
          r'Programme corrigé : répéter $3$ [ avancer ${{c}}$ ; tourner à gauche $120$ ].']},
      'hint': r'Imagine-toi à la place de la tortue : de combien dois-tu tourner pour repartir le long du'
              r' côté suivant ?'}],
    [spec('Côté changé', 0, 'répéter 3 [ avancer 5 ; tourner à gauche 120 ]', 'correct', {'c': '5'}),
     spec('Erreur : départ laissé tel quel', 0, 'répéter 3 [ avancer 3 ; tourner à gauche 120 ]', 'incorrect',
          {'c': '5'}),
     spec('Erreur : angle changé au lieu du côté', 0, 'répéter 3 [ avancer 3 ; tourner à gauche 60 ]',
          'incorrect', {'c': '5'}),
     spec('Angle corrigé', 1, 'répéter 3 [ avancer 4 ; tourner à gauche 120 ]', 'correct', {'c': '4'}),
     spec('Erreur : départ laissé tel quel', 1, 'répéter 3 [ avancer 4 ; tourner à gauche 60 ]', 'incorrect',
          {'c': '4'}),
     spec('Erreur : tourner de 90°', 1, 'répéter 3 [ avancer 4 ; tourner à gauche 90 ]', 'incorrect',
          {'c': '4'})],
    'Tortue : changer le côté d\'un triangle équilatéral (3 → c), corriger un programme qui tourne de 60°',
    intent='algorithm', delay=60))

ajouter('11-G3-tortue-angle-triangle-equilateral', modele(
    'Tortue : de combien tourner pour un triangle équilatéral ?', '5-106', N_BOU,
    [choix(r'Pour tracer un triangle équilatéral, la tortue répète trois fois : « avancer, puis tourner ».'
           r' De combien doit-elle tourner à chaque coin ?',
           r'$120^\circ$',
           [r'$60^\circ$', r'$180^\circ$', r'$90^\circ$'],
           [r'Les angles d\'un triangle équilatéral mesurent $60^\circ$, mais la tortue ne tourne pas de'
            r' l\'angle du triangle.',
            r'Pour repartir le long du côté suivant, elle fait demi-tour ($180^\circ$) moins $60^\circ$ :'
            r' $120^\circ$.',
            r'Vérification : en trois coins, elle fait un tour complet, $3 \times 120^\circ = 360^\circ$.'],
           r'Après les trois coins, la tortue regarde à nouveau dans la même direction : combien de degrés a-t-elle'
           r' tourné en tout ?')],
    specs_choix(0, '120°', ['60° (angle du triangle)', '180°', '90°']),
    'Choix : la tortue tourne de 120° (et non de 60°, l\'angle du triangle)', intent='algorithm', delay=25))

# =============================================================================================
# E. Hauteurs d'un triangle (5-062, 5-131, 5-063)
# =============================================================================================

ajouter('12-C3-cours-carte-hauteur-triangle', modele(
    'Cours : la hauteur d\'un triangle', '5-062', N_TRI,
    [carte_v(r'Qu\'est-ce que la hauteur issue de $A$ d\'un triangle $ABC$ ? Où est son pied ?',
             [r'La **hauteur issue de $A$** est la droite qui passe par $A$ et qui est **perpendiculaire** à'
              r' $(BC)$. On appelle aussi hauteur le segment $[AH]$, où $H$ est son **pied** sur $(BC)$.',
              r'Dans un triangle qui a un angle obtus, le pied d\'une hauteur peut être **hors du côté** : on'
              r' prolonge le côté.',
              r'Un triangle a **trois hauteurs**, une par sommet. Elles se coupent en un **même point**.'
              + FIG_HAUTEURS],
             r'Pense à l\'équerre : la hauteur part d\'un sommet.')],
    [], 'Carte de cours : définition de la hauteur, pied, triangle obtus, trois hauteurs concourantes',
    intent='course', carte=True))

ajouter('13-C4-vrai-faux-hauteurs-triangle', modele(
    'Cours : vrai ou faux sur les hauteurs d\'un triangle', '5-062', N_TRI,
    [vrai_faux(r'La hauteur issue de $A$ du triangle $ABC$ passe toujours par le milieu de $[BC]$.', False,
               [r'La hauteur issue de $A$ est perpendiculaire à $(BC)$ ; elle ne passe pas en général par le'
                r' milieu de $[BC]$.',
                r'C\'est la **médiane** issue de $A$ qui passe par le milieu de $[BC]$.'],
               r'Qu\'est-ce qui définit une hauteur : un milieu ou un angle droit ?'),
     vrai_faux(r'La hauteur issue de $A$ du triangle $ABC$ est perpendiculaire à la droite $(BC)$.', True,
               [r'C\'est la définition : la hauteur issue de $A$ passe par $A$ et elle est perpendiculaire à'
                r' $(BC)$.'],
               r'Relis la définition de la hauteur.'),
     vrai_faux(r'Les trois hauteurs d\'un triangle se coupent en un même point.', True,
               [r'Les trois hauteurs d\'un triangle sont **concourantes** : elles passent par un même point.'],
               r'Trace les trois hauteurs d\'un triangle à main levée.'),
     vrai_faux(r'Une hauteur d\'un triangle est toujours à l\'intérieur du triangle.', False,
               [r'Dans un triangle qui a un angle obtus, le pied de deux des hauteurs est sur le'
                r' **prolongement** d\'un côté : ces hauteurs sortent du triangle.'],
               r'Pense à un triangle qui a un angle obtus.')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : hauteur et milieu, perpendiculaire, concourantes, pas toujours à l\'intérieur',
    intent='course', delay=20))

_m2 = modele(
    'Méthode : les étapes pour tracer une hauteur d\'un triangle', '5-131', N_TRI,
    [ranger(r'Pour tracer la hauteur issue de $A$ du triangle $ABC$ avec l\'équerre, range les étapes dans'
            r' l\'ordre.',
            [r'Placer un côté de l\'angle droit de l\'équerre le long de la droite $(BC)$.',
             r'Faire glisser l\'équerre le long de $(BC)$ jusqu\'à ce que l\'autre côté de l\'angle droit'
             r' passe par $A$.',
             r'Tracer la droite qui passe par $A$ le long de l\'équerre, en prolongeant $(BC)$ si'
             r' besoin.'],
            [r'La hauteur doit être perpendiculaire à $(BC)$ : l\'angle droit de l\'équerre s\'appuie sur'
             r' $(BC)$.',
             r'Elle doit passer par $A$ : on fait glisser l\'équerre jusqu\'à $A$, puis on trace.'],
            r'Que doit vérifier la hauteur issue de $A$ ? Par quoi commencer ?')],
    [], 'Étapes à ranger : équerre le long de (BC), glisser jusqu\'à A, tracer', intent='method', delay=40)
ajouter('14-M2-methode-etapes-tracer-hauteur', _m2)

ajouter('15-M3-methode-troisieme-hauteur', modele(
    'Méthode : la troisième hauteur d\'un triangle', '5-063', N_TRI,
    [choix(r'Dans le triangle $ABC$, on a tracé la hauteur issue de $A$ et la hauteur issue de $B$ : elles'
           r' se coupent en $H$. Pour tracer la hauteur issue de $C$ sans équerre :',
           r'je trace la droite $(CH)$',
           [r'je trace la droite qui passe par $C$ et par le milieu de $[AB]$',
            r'je trace la médiatrice du segment $[AB]$',
            r'c\'est impossible sans équerre'],
           [r'Les trois hauteurs d\'un triangle se coupent en un même point.',
            r'La hauteur issue de $C$ passe donc par $C$ et par $H$ : c\'est la droite $(CH)$.'],
           r'Que sait-on des trois hauteurs d\'un triangle ?'),
     choix(r'Le triangle $ABC$ a un angle obtus en $A$. Les hauteurs issues de $B$ et de $C$, prolongées, se'
           r' coupent en $H$, hors du triangle. Pour tracer la hauteur issue de $A$ sans équerre :',
           r'je trace la droite $(AH)$',
           [r'je trace la droite qui passe par $A$ et par le milieu de $[BC]$',
            r'je trace la médiatrice du segment $[BC]$',
            r'c\'est impossible : $H$ est hors du triangle'],
           [r'Même quand elles sortent du triangle, les trois hauteurs (prolongées) se coupent en un même'
            r' point.',
            r'La hauteur issue de $A$ passe donc par $A$ et par $H$ : c\'est la droite $(AH)$.'],
           r'Le point de concours des hauteurs peut-il être hors du triangle ?')],
    specs_choix(0, '(CH)', ['milieu', 'médiatrice', 'impossible'])
    + specs_choix(1, '(AH)', ['milieu', 'médiatrice', 'impossible']),
    'Choix : la troisième hauteur passe par le point de concours des deux autres (triangle aigu, obtus) ;'
    ' pièges : milieu, médiatrice, impossible', intent='method', delay=30))

# =============================================================================================
# F. Médianes d'un triangle (5-064)
# =============================================================================================

ajouter('16-C5-cours-carte-mediane-triangle', modele(
    'Cours : la médiane d\'un triangle', '5-064', N_TRI,
    [carte_v(r'Qu\'est-ce que la médiane issue de $A$ d\'un triangle $ABC$ ? En quoi est-elle différente'
             r' de la hauteur et de la médiatrice ?',
             [r'La **médiane issue de $A$** est le segment $[AM]$ (ou la droite $(AM)$) qui joint $A$ au'
              r' **milieu** $M$ du côté opposé $[BC]$.',
              r'La **hauteur** issue de $A$ passe par $A$ et elle est **perpendiculaire** à $(BC)$.',
              r'La **médiatrice** de $[BC]$ est perpendiculaire à $[BC]$ **en son milieu** ; elle ne passe'
              r' pas en général par $A$.',
              r'Un triangle a trois médianes, une par sommet.' + FIG_TROIS_DROITES],
             r'« Médiane » : pense à « milieu ».')],
    [], 'Carte de cours : médiane (sommet et milieu du côté opposé), différence avec la hauteur et la'
    ' médiatrice', intent='course', carte=True))

ajouter('17-C6-vrai-faux-medianes-triangle', modele(
    'Cours : vrai ou faux sur les médianes d\'un triangle', '5-064', N_TRI,
    [vrai_faux(r'La médiane issue de $A$ du triangle $ABC$ passe par le milieu de $[BC]$.', True,
               [r'C\'est la définition : la médiane issue de $A$ joint $A$ au milieu du côté opposé'
                r' $[BC]$.'],
               r'Relis la définition de la médiane.'),
     vrai_faux(r'La médiane issue de $A$ du triangle $ABC$ est perpendiculaire à $(BC)$.', False,
               [r'C\'est la **hauteur** issue de $A$ qui est perpendiculaire à $(BC)$.',
                r'La médiane va au milieu de $[BC]$ ; en général, elle n\'est pas perpendiculaire à'
                r' $(BC)$.'],
               r'Qu\'est-ce qui définit une médiane : un milieu ou un angle droit ?'),
     vrai_faux(r'La médiatrice du côté $[BC]$ du triangle $ABC$ passe toujours par le sommet $A$.', False,
               [r'La médiatrice de $[BC]$ est perpendiculaire à $[BC]$ en son milieu.',
                r'Elle ne passe par $A$ que si $AB = AC$, c\'est-à-dire si le triangle est isocèle en'
                r' $A$.'],
               r'Quels points sont sur la médiatrice de $[BC]$ ?'),
     vrai_faux(r'Un triangle a trois médianes.', True,
               [r'Il y a une médiane issue de chaque sommet : trois en tout.'],
               r'Combien de sommets a un triangle ?')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : la médiane passe par le milieu, n\'est pas perpendiculaire, médiatrice et sommet, trois'
    ' médianes', intent='course', delay=20))

ajouter('18-M4-methode-hauteur-mediane-mediatrice', modele(
    'Méthode : hauteur, médiane ou médiatrice ?', '5-064', N_TRI,
    [choix(r'Dans le triangle $ABC$, une droite passe par le sommet $A$ et par le milieu du côté $[BC]$.'
           r' C\'est :',
           r'la médiane issue de $A$',
           [r'la hauteur issue de $A$', r'la médiatrice de $[BC]$', r'la bissectrice de l\'angle'
            r' $\widehat{BAC}$'],
           [r'Un sommet et le milieu du côté opposé : c\'est une **médiane**.',
            r'Rien ne dit qu\'elle est perpendiculaire à $(BC)$ : ce n\'est ni une hauteur, ni une'
            r' médiatrice.'],
           r'Passe-t-elle par un sommet ? par un milieu ? fait-elle un angle droit ?'),
     choix(r'Dans le triangle $ABC$, une droite passe par le sommet $A$ et elle est perpendiculaire à'
           r' $(BC)$. C\'est :',
           r'la hauteur issue de $A$',
           [r'la médiane issue de $A$', r'la médiatrice de $[BC]$', r'la bissectrice de l\'angle'
            r' $\widehat{BAC}$'],
           [r'Un sommet et un angle droit avec le côté opposé : c\'est une **hauteur**.',
            r'Rien ne dit qu\'elle passe par le milieu de $[BC]$ : ce n\'est ni une médiane, ni une'
            r' médiatrice.'],
           r'Passe-t-elle par un sommet ? par un milieu ? fait-elle un angle droit ?'),
     choix(r'Dans le triangle $ABC$, une droite est perpendiculaire au côté $[BC]$ et passe par son milieu.'
           r' C\'est :',
           r'la médiatrice de $[BC]$',
           [r'la hauteur issue de $A$', r'la médiane issue de $A$', r'la bissectrice de l\'angle'
            r' $\widehat{BAC}$'],
           [r'Perpendiculaire à un segment en son milieu : c\'est la **médiatrice** de ce segment.',
            r'Rien ne dit qu\'elle passe par $A$ : ce n\'est ni une hauteur, ni une médiane.'],
           r'Passe-t-elle par un sommet ? par un milieu ? fait-elle un angle droit ?')],
    specs_choix(0, 'médiane', ['hauteur', 'médiatrice', 'bissectrice'])
    + specs_choix(1, 'hauteur', ['médiane', 'médiatrice', 'bissectrice'])
    + specs_choix(2, 'médiatrice', ['hauteur', 'médiane', 'bissectrice']),
    'Choix : reconnaître médiane, hauteur, médiatrice d\'après ce qu\'elles vérifient ; pièges : les deux'
    ' autres et la bissectrice', intent='method', delay=30))

M_A1_RECOPIE = 'Tu as recopié BC : M est le milieu de [BC], donc BM n\'en est que la moitié.'
M_A1_DOUBLE = 'Tu as doublé au lieu de partager : M est le milieu de [BC], donc BM est la moitié de BC.'
M_A1_MOINS = 'Tu as retiré 1 : pour trouver BM, on partage BC en deux longueurs égales.'
M_A1_BM = 'Tu as recopié BM : M est le milieu de [BC], donc BC = 2 × BM.'
M_A1_MOITIE = 'Tu as partagé au lieu de doubler : BM n\'est que la moitié de BC.'
M_A1_TRIPLE = 'BC est formé de deux longueurs égales à BM, pas de trois : BC = 2 × BM.'
_a1_0, _a1_0s = saisie(
    r'$[AM]$ est la médiane issue de $A$ du triangle $ABC$, et $BC = {{eval:2*k}}$ cm.' + FIG_MEDIANE
    + '\n\n$BM = ?$ cm',
    '{{k}}', lambda t: t['k'],
    [Err('{{eval:2*k}}', M_A1_RECOPIE, 'BC recopié', lambda t: 2 * t['k']),
     Err('{{eval:4*k}}', M_A1_DOUBLE, 'double', lambda t: 4 * t['k']),
     Err('{{eval:2*k-1}}', M_A1_MOINS, 'BC − 1', lambda t: 2 * t['k'] - 1)],
    [r'$[AM]$ est la médiane issue de $A$ : $M$ est le **milieu** de $[BC]$.',
     r'$BM = BC \div 2 = {{eval:2*k}} \div 2 = \textcolor{{{color:primary.0}}}{{{k}}}$ cm.'],
    r'Où est le point $M$ sur le segment $[BC]$ ?', [('k', '3..9')], [('k', R(3, 9))], lambda t: True)
_a1_1, _a1_1s = saisie(
    r'$[AM]$ est la médiane issue de $A$ du triangle $ABC$, et $BM = {{m}}$ cm.' + FIG_MEDIANE
    + '\n\n$BC = ?$ cm',
    '{{eval:2*m}}', lambda t: 2 * t['m'],
    [Err('{{m}}', M_A1_BM, 'BM recopié', lambda t: t['m']),
     Err('{{eval:m/2}}', M_A1_MOITIE, 'moitié', lambda t: Fr(t['m'], 2)),
     Err('{{eval:3*m}}', M_A1_TRIPLE, 'triple', lambda t: 3 * t['m'])],
    [r'$M$ est le milieu de $[BC]$ : $MC = BM = {{m}}$ cm.',
     r'$BC = BM + MC = {{m}} + {{m}} = \textcolor{{{color:primary.0}}}{{{eval:2*m}}}$ cm.'],
    r'Où est le point $M$ sur le segment $[BC]$ ?', [('m', '3..9')], [('m', R(3, 9))], lambda t: True,
    decimal=True)
ajouter('19-A1-mediane-et-milieu-longueurs', modele(
    'Médiane et milieu : des longueurs', '5-064', N_TRI, [_a1_0, _a1_1],
    _a1_0s(0, lambda t: {'k': t['k']}) + _a1_1s(1, lambda t: {'m': t['m']}),
    'Saisie : BM à partir de BC, BC à partir de BM (M milieu, médiane) ; erreurs : recopié, double ou'
    ' moitié, BC − 1, triple', delay=40))

# =============================================================================================
# G. Triangles particuliers (5-060, 5-066)
# =============================================================================================

ajouter('20-C7-cours-carte-droites-remarquables-particuliers', modele(
    'Cours : les droites remarquables des triangles particuliers', '5-066', N_TRI,
    [carte_v(r'Que deviennent les hauteurs, les médianes et les médiatrices dans un triangle isocèle, un'
             r' triangle équilatéral, un triangle rectangle ?',
             [r'Triangle **isocèle en $A$** : la hauteur issue de $A$ est aussi la **médiane** issue de $A$'
              r' et la **médiatrice** de $[BC]$.',
              r'Triangle **équilatéral** : c\'est vrai pour les trois sommets.',
              r'Triangle **rectangle en $D$** : les deux côtés de l\'angle droit sont deux des hauteurs ; le'
              r' centre du **cercle circonscrit** est le **milieu de l\'hypoténuse**.'
              + FIG_PARTICULIERS],
             r'Pense à l\'axe de symétrie d\'un triangle isocèle.')],
    [], 'Carte de cours : isocèle (hauteur = médiane = médiatrice), équilatéral, rectangle (hauteurs,'
    ' centre du cercle circonscrit au milieu de l\'hypoténuse)', intent='course', carte=True))

ajouter('21-C8-vrai-faux-droites-remarquables-particuliers', modele(
    'Cours : vrai ou faux sur les droites remarquables des triangles particuliers', '5-066', N_TRI,
    [vrai_faux(r'Dans un triangle $ABC$ isocèle en $A$, la hauteur issue de $A$ passe par le milieu de'
               r' $[BC]$.', True,
               [r'Dans un triangle isocèle en $A$, la hauteur issue de $A$ est aussi la médiane issue de $A$ :'
                r' elle passe par le milieu de $[BC]$.'],
               r'Pense à l\'axe de symétrie du triangle isocèle.'),
     vrai_faux(r'Dans un triangle $ABC$ rectangle en $A$, la hauteur issue de $B$ est la droite $(BA)$.',
               True,
               [r'$(BA)$ passe par $B$ et elle est perpendiculaire à $(AC)$, puisque l\'angle en $A$ est'
                r' droit.',
                r'C\'est donc la hauteur issue de $B$.'],
               r'Quelle droite passe par $B$ et est perpendiculaire à $(AC)$ ?'),
     vrai_faux(r'Le centre du cercle circonscrit d\'un triangle rectangle est le sommet de l\'angle droit.',
               False,
               [r'Le centre du cercle circonscrit d\'un triangle rectangle est le **milieu de'
                r' l\'hypoténuse**.',
                r'Le sommet de l\'angle droit est sur le cercle, pas en son centre.'],
               r'Le centre est à la même distance des trois sommets.'),
     vrai_faux(r'Dans n\'importe quel triangle $ABC$, la hauteur issue de $A$ est aussi la médiane issue de'
               r' $A$.', False,
               [r'C\'est vrai seulement si le triangle est isocèle en $A$.',
                r'Dans un triangle quelconque, le pied de la hauteur n\'est pas le milieu de $[BC]$.'],
               r'Trace un triangle quelconque à main levée et ses deux droites.')],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False),
    'Vrai ou faux : isocèle (hauteur et milieu), rectangle (hauteur = côté), centre du cercle circonscrit'
    ' d\'un triangle rectangle, triangle quelconque', intent='course', delay=20))

ajouter('22-M5-methode-centre-cercle-circonscrit', modele(
    'Méthode : où est le centre du cercle circonscrit ?', '5-060', N_TRI,
    [choix(r'Le triangle $ABC$ est rectangle en $A$. Pour placer le centre de son cercle circonscrit, sans'
           r' tracer de médiatrice :',
           r'je place le milieu de l\'hypoténuse $[BC]$',
           [r'je prends le sommet $A$ de l\'angle droit', r'je place le milieu du côté $[AB]$',
            r'c\'est impossible : il faut tracer les trois médiatrices'],
           [r'Dans un triangle rectangle, le centre du cercle circonscrit est le **milieu de'
            r' l\'hypoténuse**.',
            r'Ici, l\'hypoténuse est $[BC]$, le côté opposé à l\'angle droit.'],
           r'Quel est le côté opposé à l\'angle droit ?'),
     choix(r'Le triangle $ABC$ est isocèle en $A$. Le centre de son cercle circonscrit est forcément :',
           r'sur la hauteur issue de $A$',
           [r'au sommet $A$', r'au milieu du côté $[AB]$', r'sur la hauteur issue de $B$'],
           [r'Le centre du cercle circonscrit est sur la médiatrice de $[BC]$.',
            r'Dans un triangle isocèle en $A$, cette médiatrice est aussi la hauteur issue de $A$.'],
           r'Dans un triangle isocèle en $A$, quelle droite est aussi la médiatrice de $[BC]$ ?')],
    specs_choix(0, 'milieu de l\'hypoténuse', ['sommet', 'milieu de [AB]', 'impossible'])
    + specs_choix(1, 'hauteur issue de A', ['sommet', 'milieu de [AB]', 'hauteur issue de B']),
    'Choix : centre du cercle circonscrit d\'un triangle rectangle (milieu de l\'hypoténuse), d\'un'
    ' triangle isocèle (sur la hauteur issue du sommet principal)', intent='method', delay=30))

M_P3_HYP = 'Tu as donné toute l\'hypoténuse : l\'arroseur est au milieu de l\'hypoténuse, la distance en est'\
    ' la moitié.'
M_P3_MOY = 'Faire la moyenne des trois côtés ne donne pas le centre : dans un triangle rectangle, il est au'\
    ' milieu de l\'hypoténuse.'
M_P3_COTE = 'Tu as pris la moitié d\'un côté de l\'angle droit : le centre est au milieu de l\'hypoténuse,'\
    ' le plus long côté.'


def _p3(u, v, w, objet, k_max):
    return saisie(
        f'Trois {objet} forment un triangle rectangle : les côtés de l\'angle droit mesurent'
        f' ${{{{eval:{u}*k}}}}$ m et ${{{{eval:{v}*k}}}}$ m, l\'hypoténuse ${{{{eval:{w}*k}}}}$ m. On veut'
        f' placer un arroseur à la même distance des trois.'
        '\n\nÀ quelle distance de chacun ?\n\n$\\text{distance} = ?$ m',
        f'{{{{eval:{w}*k/2}}}}', lambda t: Fr(w * t['k'], 2),
        [Err(f'{{{{eval:{w}*k}}}}', M_P3_HYP, 'hypoténuse', lambda t: w * t['k']),
         Err(f'{{{{eval:{u + v + w}*k/3}}}}', M_P3_MOY, 'moyenne des côtés', lambda t: Fr((u + v + w) * t['k'], 3)),
         Err(f'{{{{eval:{v}*k/2}}}}', M_P3_COTE, 'moitié d\'un côté', lambda t: Fr(v * t['k'], 2))],
        [r'Le point à la même distance des trois sommets est le centre du cercle circonscrit.',
         r'Le triangle est rectangle : ce centre est le **milieu de l\'hypoténuse**.',
         f'Distance : ${{{{eval:{w}*k}}}} \\div 2 = \\textcolor{{{{{{color:primary.0}}}}}}'
         f'{{{{{{eval:{w}*k/2;d}}}}}}$ m.'],
        r'Quel point est à la même distance des trois sommets d\'un triangle rectangle ?',
        [('k', f'1..{k_max}')], [('k', R(1, k_max))], lambda t: True, decimal=True)


_p3_0, _p3_0s = _p3(3, 4, 5, 'arbres', 5)
_p3_1, _p3_1s = _p3(5, 12, 13, 'lampadaires', 3)
ajouter('23-P3-probleme-egale-distance-trois-arbres', modele(
    'Problème : à égale distance de trois arbres', '5-060', N_TRI, [_p3_0, _p3_1],
    _p3_0s(0, lambda t: {'k': t['k']}) + _p3_1s(1, lambda t: {'k': t['k']}),
    'Saisie : triangle rectangle (3-4-5 ou 5-12-13), distance du milieu de l\'hypoténuse aux sommets ;'
    ' erreurs : hypoténuse, moyenne des côtés, moitié d\'un côté de l\'angle droit', delay=50))

M_P4_BASE = 'Tu as donné toute la base : le pied du poinçon est au milieu de [BC], la distance en est la'\
    ' moitié.'
M_P4_DOUBLE = 'Tu as doublé au lieu de partager : le pied du poinçon est au milieu de la base.'
M_P4_MOINS = 'Tu as retiré 1 : dans un triangle isocèle, la hauteur issue du sommet tombe au milieu de la'\
    ' base, on partage donc en deux.'
M_P4_D = 'Tu as recopié la distance : le pied du poinçon est au milieu de la base, la base est le double.'
M_P4_MOITIE = 'Tu as partagé au lieu de doubler : la distance donnée est la moitié de la base.'
M_P4_QUAD = 'La base est formée de deux longueurs égales à la distance donnée : on double, pas plus.'
_p4_0, _p4_0s = saisie(
    r'Le pignon d\'un toit est un triangle $ABC$ isocèle en $A$, de base $BC = {{eval:2*k}}$ m. Le poinçon'
    r' $[AH]$ descend du sommet $A$ perpendiculairement à $[BC]$.' + FIG_POINCON
    + '\n\n$BH = ?$ m',
    '{{k}}', lambda t: t['k'],
    [Err('{{eval:2*k}}', M_P4_BASE, 'base', lambda t: 2 * t['k']),
     Err('{{eval:4*k}}', M_P4_DOUBLE, 'double', lambda t: 4 * t['k']),
     Err('{{eval:2*k-1}}', M_P4_MOINS, 'base − 1', lambda t: 2 * t['k'] - 1)],
    [r'$[AH]$ est la hauteur issue de $A$ du triangle isocèle en $A$ : c\'est aussi la **médiane**.',
     r'$H$ est donc le milieu de $[BC]$ : $BH = {{eval:2*k}} \div 2 ='
     r' \textcolor{{{color:primary.0}}}{{{k}}}$ m.'],
    r'Dans un triangle isocèle, où tombe la hauteur issue du sommet principal ?',
    [('k', '3..7')], [('k', R(3, 7))], lambda t: True)
_p4_1, _p4_1s = saisie(
    r'Le pignon d\'un toit est un triangle $ABC$ isocèle en $A$. Le poinçon $[AH]$ descend du sommet $A$'
    r' perpendiculairement à $[BC]$, et $BH = {{k}}$ m.' + FIG_POINCON + '\n\n$BC = ?$ m',
    '{{eval:2*k}}', lambda t: 2 * t['k'],
    [Err('{{k}}', M_P4_D, 'BH recopié', lambda t: t['k']),
     Err('{{eval:k/2}}', M_P4_MOITIE, 'moitié', lambda t: Fr(t['k'], 2)),
     Err('{{eval:4*k}}', M_P4_QUAD, 'quadruple', lambda t: 4 * t['k'])],
    [r'$[AH]$ est la hauteur issue de $A$ du triangle isocèle en $A$ : c\'est aussi la médiane, et $H$ est'
     r' le milieu de $[BC]$.',
     r'$BC = 2 \times BH = 2 \times {{k}} = \textcolor{{{color:primary.0}}}{{{eval:2*k}}}$ m.'],
    r'Dans un triangle isocèle, où tombe la hauteur issue du sommet principal ?',
    [('k', '3..7')], [('k', R(3, 7))], lambda t: True, decimal=True)
ajouter('24-P4-probleme-poincon-toit', modele(
    'Problème : le poinçon d\'un toit', '5-066', N_TRI, [_p4_0, _p4_1],
    _p4_0s(0, lambda t: {'k': t['k']}) + _p4_1s(1, lambda t: {'k': t['k']}),
    'Saisie : pignon isocèle, la hauteur issue du sommet est la médiane (BH à partir de BC, BC à partir de'
    ' BH) ; erreurs : recopié, double, moitié, − 1', delay=45))

# =============================================================================================
# H. Aire d'un triangle (5-061)
# =============================================================================================

ajouter('25-C9-cours-carte-aire-triangle', modele(
    'Cours : l\'aire d\'un triangle', '5-061', N_AIRE,
    [carte_v(r'Comment calcule-t-on l\'aire d\'un triangle ?',
             [r'$$\text{Aire} = \text{base} \times \text{hauteur associée} \div 2$$',
              r'La **hauteur associée** à une base est la hauteur perpendiculaire à cette base : dans un'
              r' triangle qui a un angle obtus, elle peut tomber hors du triangle.',
              r'Un triangle est la **moitié d\'un rectangle** de mêmes base et hauteur.',
              r'Triangle **rectangle** : on peut prendre les deux côtés de l\'angle droit, l\'un comme base,'
              r' l\'autre comme hauteur.' + FIG_AIRE],
             r'Pense au rectangle de même base et de même hauteur.')],
    [], 'Carte de cours : base × hauteur associée ÷ 2, hauteur hors du triangle obtus, moitié d\'un'
    ' rectangle, triangle rectangle', intent='course', carte=True))

ajouter('26-C10-vrai-faux-aire-triangle', modele(
    'Cours : vrai ou faux sur l\'aire d\'un triangle', '5-061', N_AIRE,
    [vrai_faux(r'L\'aire d\'un triangle est égale à base $\times$ hauteur.', False,
               [r'Base $\times$ hauteur est l\'aire du **rectangle** de mêmes base et hauteur.',
                r'Le triangle en est la moitié : $\text{Aire} = \text{base} \times \text{hauteur} \div 2$.'],
               r'Quelle part d\'un rectangle occupe un triangle de mêmes base et hauteur ?'),
     vrai_faux(r'Pour calculer l\'aire d\'un triangle, on peut prendre n\'importe quel côté comme base, avec'
               r' la hauteur qui lui est associée.', True,
               [r'Les trois couples (base, hauteur associée) donnent la même aire.',
                r'Il faut seulement prendre la hauteur **associée** à la base choisie.'],
               r'Un triangle a-t-il une seule base ?'),
     vrai_faux(r'Dans un triangle rectangle, un côté de l\'angle droit est une hauteur.', True,
               [r'Les deux côtés de l\'angle droit sont perpendiculaires : chacun est la hauteur associée à'
                r' l\'autre.'],
               r'Une hauteur est perpendiculaire à la base.'),
     vrai_faux(r'Deux triangles qui ont la même base et la même hauteur associée ont la même aire.', True,
               [r'Leur aire est $\text{base} \times \text{hauteur} \div 2$ : le même calcul, donc la même'
                r' aire, même si leurs formes sont différentes.'],
               r'De quoi dépend l\'aire d\'un triangle ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, True),
    'Vrai ou faux : base × hauteur, n\'importe quelle base, côté de l\'angle droit, même base et même'
    ' hauteur', intent='course', delay=20))

ajouter('27-M6-methode-quelle-hauteur-avec-base', modele(
    'Méthode : quelle hauteur avec cette base ?', '5-061', N_AIRE,
    [choix(r'On veut calculer l\'aire du triangle $ABC$ en prenant $[BC]$ comme base.'
           + fig_trois_longueurs(False, ('BC', 'AB', 'AH'),
                                 'Un triangle ABC aux angles aigus ; H est le pied de la hauteur issue de A,'
                                 ' en pointillés bleus, perpendiculaire à [BC].')
           + '\n\nQuelle longueur faut-il prendre comme hauteur ?',
           r'$AH$',
           [r'$AB$', r'$AC$', r'$BH$'],
           [r'La hauteur associée à la base $[BC]$ est perpendiculaire à $[BC]$ et passe par le sommet'
            r' opposé $A$ : c\'est $[AH]$.',
            r'$[AB]$ et $[AC]$ sont des côtés : ils ne sont pas perpendiculaires à $[BC]$.'],
           r'Quel segment est perpendiculaire à la base $[BC]$ ?'),
     choix(r'On veut calculer l\'aire du triangle $ABC$, qui a un angle obtus en $B$, en prenant $[BC]$'
           r' comme base.'
           + fig_trois_longueurs(True, ('BC', 'AB', 'AH'),
                                 'Un triangle ABC qui a un angle obtus en B ; H est le pied de la hauteur'
                                 ' issue de A, sur le prolongement de [BC], en pointillés bleus.')
           + '\n\nQuelle longueur faut-il prendre comme hauteur ?',
           r'$AH$, même si $H$ est hors du triangle',
           [r'$AB$', r'$AC$', r'aucune : ce triangle n\'a pas de hauteur associée à $[BC]$'],
           [r'La hauteur associée à $[BC]$ passe par $A$ et elle est perpendiculaire à la droite $(BC)$.',
            r'Le triangle a un angle obtus en $B$ : le pied $H$ est sur le prolongement de $[BC]$. C\'est'
            r' quand même $AH$ qu\'on prend.'],
           r'La hauteur doit-elle rester à l\'intérieur du triangle ?')],
    specs_choix(0, 'AH', ['AB', 'AC', 'BH']) + specs_choix(1, 'AH', ['AB', 'AC', 'aucune']),
    'Choix sur figure : la hauteur associée à la base [BC] (triangle aigu ; obtus, hauteur hors du'
    ' triangle) ; pièges : les côtés', intent='method', delay=30))

ajouter('28-M7-methode-base-d-apres-aire', modele(
    'Méthode : retrouver une base d\'après l\'aire d\'un triangle', '5-061', N_AIRE,
    [choix(r'On connaît l\'aire d\'un triangle et la hauteur associée à une base. Pour trouver cette base,'
           r' on calcule :',
           r'$2 \times \text{aire} \div \text{hauteur}$',
           [r'$\text{aire} \div \text{hauteur}$', r'$\text{aire} \times 2 \times \text{hauteur}$',
            r'$\text{aire} \div 2 \div \text{hauteur}$'],
           [r'$\text{Aire} = \text{base} \times \text{hauteur} \div 2$, donc $\text{base} \times'
            r' \text{hauteur} = 2 \times \text{aire}$.',
            r'On divise ensuite par la hauteur : $\text{base} = 2 \times \text{aire} \div \text{hauteur}$.'],
           r'Écris la formule de l\'aire, puis remonte les calculs à l\'envers.')],
    specs_choix(0, '2 × aire ÷ hauteur', ['aire ÷ hauteur', 'aire × 2 × hauteur', 'aire ÷ 2 ÷ hauteur']),
    'Choix : base = 2 × aire ÷ hauteur ; pièges : oubli du 2, multiplier, diviser par 2', intent='method',
    delay=30))

M_A2_RECT = 'Tu as oublié de diviser par 2 : base × hauteur est l\'aire du rectangle, le triangle en est la'\
    ' moitié.'
M_A2_COTE = 'Tu as pris un côté comme hauteur : la hauteur associée à la base est perpendiculaire à la base.'
M_A2_SOMME = 'On multiplie la base par la hauteur, on ne les additionne pas.'


def _a2(obtus):
    desc = ('Un triangle ABC qui a un angle obtus en B ; la base [BC], le côté [AB] et la hauteur [AH],'
            ' sur le prolongement de [BC], sont marqués avec leurs longueurs. La figure n\'est pas en vraie'
            ' grandeur.' if obtus else
            'Un triangle ABC ; la base [BC], le côté [AB] et la hauteur [AH] sont marqués avec leurs'
            ' longueurs. La figure n\'est pas en vraie grandeur.')
    return saisie(
        r'Les longueurs sont en centimètres.'
        + fig_trois_longueurs(obtus, ('{{b}}', '{{s}}', '{{h}}'), desc)
        + '\n\nAire du triangle $ABC$ $= ?~\\unit{cm^2}$',
        '{{eval:b*h/2}}', lambda t: Fr(t['b'] * t['h'], 2),
        [Err('{{eval:b*h}}', M_A2_RECT, 'b × h', lambda t: t['b'] * t['h']),
         Err('{{eval:b*s/2}}', M_A2_COTE, 'b × s ÷ 2', lambda t: Fr(t['b'] * t['s'], 2)),
         Err('{{eval:(b+h)/2}}', M_A2_SOMME, '(b + h) ÷ 2', lambda t: Fr(t['b'] + t['h'], 2))],
        [r'La hauteur associée à la base $[BC]$ est $[AH]$, perpendiculaire à $(BC)$ : $AH = {{h}}$ cm.'
         r' Le côté $AB$ ne sert pas.',
         r'$\text{Aire} = {{b}} \times {{h}} \div 2 = \textcolor{{{color:primary.0}}}{{{eval:b*h/2;d}}}'
         r'~\unit{cm^2}$.'],
        r'Quelle longueur est perpendiculaire à la base $[BC]$ ?',
        [('b', '4..12'), ('h', '3..9'), ('s', '4..13')],
        [('b', R(4, 12)), ('h', R(3, 9)), ('s', R(4, 13))],
        lambda t: t['h'] < t['s'] <= t['h'] + 4 and t['s'] != 2 * t['h'],
        ['s>h', 's<=h+4', 's!=2*h'], decimal=True)


_a2_0, _a2_0s = _a2(False)
_a2_1, _a2_1s = _a2(True)
_vbhs = lambda t: {'b': t['b'], 'h': t['h'], 's': t['s']}
ajouter('29-A2-aire-triangle-sur-figure', modele(
    'L\'aire d\'un triangle sur une figure', '5-061', N_AIRE, [_a2_0, _a2_1],
    _a2_0s(0, _vbhs) + _a2_1s(1, _vbhs),
    'Saisie sur figure : base, hauteur associée et un côté en trop (triangle aigu, obtus) ; erreurs : oubli'
    ' du ÷ 2, côté pris pour la hauteur, somme', delay=50))

M_P5_SANS2 = 'Tu as oublié de diviser par 2 l\'aire du pignon : un triangle est la moitié d\'un rectangle.'
M_P5_RECT = 'Tu n\'as compté que le rectangle : il faut ajouter l\'aire du pignon triangulaire.'
M_P5_TRI = 'Tu n\'as compté que le pignon : il faut ajouter l\'aire du rectangle.'
M_P5_TOTAL = 'Tu as pris la hauteur totale de la maison pour le pignon : sa hauteur part du haut du'\
    ' rectangle.'
_p5_0, _p5_0s = saisie(
    r'La façade d\'une maison est un rectangle de ${{L}}$ m de large et ${{l}}$ m de haut, surmonté d\'un'
    r' pignon triangulaire de même base et de ${{t}}$ m de haut.'
    + fig_facade([(4, -0.6, '{{L}} m'), (-0.9, 2, '{{l}} m'), (4.55, 5.1, '{{t}} m')],
                 'Une façade : un rectangle surmonté d\'un triangle, avec la largeur, la hauteur du'
                 ' rectangle et la hauteur du triangle. La figure n\'est pas en vraie grandeur.')
    + '\n\nAire de la façade $= ?~\\unit{m^2}$',
    '{{eval:L*l+L*t/2}}', lambda t: t['L'] * t['l'] + Fr(t['L'] * t['t'], 2),
    [Err('{{eval:L*l+L*t}}', M_P5_SANS2, 'sans ÷ 2', lambda t: t['L'] * t['l'] + t['L'] * t['t']),
     Err('{{eval:L*l}}', M_P5_RECT, 'rectangle seul', lambda t: t['L'] * t['l']),
     Err('{{eval:L*t/2}}', M_P5_TRI, 'pignon seul', lambda t: Fr(t['L'] * t['t'], 2))],
    [r'Rectangle : ${{L}} \times {{l}} = {{eval:L*l}}~\unit{m^2}$.',
     r'Pignon : ${{L}} \times {{t}} \div 2 = {{eval:L*t/2;d}}~\unit{m^2}$.',
     r'Façade : ${{eval:L*l}} + {{eval:L*t/2;d}} = \textcolor{{{color:primary.0}}}{{{eval:L*l+L*t/2;d}}}'
     r'~\unit{m^2}$.'],
    r'Découpe la façade en deux figures dont tu connais les aires.',
    [('L', '6..12'), ('l', '3..6'), ('t', '2..5')], [('L', R(6, 12)), ('l', R(3, 6)), ('t', R(2, 5))],
    lambda t: True, decimal=True)
_p5_1, _p5_1s = saisie(
    r'La façade d\'une maison est un rectangle de ${{L}}$ m de large et ${{l}}$ m de haut, surmonté d\'un'
    r' pignon triangulaire de même base. Du sol au sommet du toit, la maison mesure ${{eval:l+t}}$ m.'
    + fig_facade([(4, -0.6, '{{L}} m'), (-0.9, 2, '{{l}} m'), (9.9, 3.25, '{{eval:l+t}} m')],
                 'Une façade : un rectangle surmonté d\'un triangle, avec la largeur, la hauteur du'
                 ' rectangle et la hauteur totale, du sol au sommet. La figure n\'est pas en vraie grandeur.',
                 cote_totale=True)
    + '\n\nAire de la façade $= ?~\\unit{m^2}$',
    '{{eval:L*l+L*t/2}}', lambda t: t['L'] * t['l'] + Fr(t['L'] * t['t'], 2),
    [Err('{{eval:L*l+L*(l+t)/2}}', M_P5_TOTAL, 'hauteur totale',
         lambda t: t['L'] * t['l'] + Fr(t['L'] * (t['l'] + t['t']), 2)),
     Err('{{eval:L*l+L*t}}', M_P5_SANS2, 'sans ÷ 2', lambda t: t['L'] * t['l'] + t['L'] * t['t']),
     Err('{{eval:L*l}}', M_P5_RECT, 'rectangle seul', lambda t: t['L'] * t['l'])],
    [r'Hauteur du pignon : ${{eval:l+t}} - {{l}} = {{t}}$ m.',
     r'Rectangle : ${{L}} \times {{l}} = {{eval:L*l}}~\unit{m^2}$ ; pignon : ${{L}} \times {{t}} \div 2 ='
     r' {{eval:L*t/2;d}}~\unit{m^2}$.',
     r'Façade : $\textcolor{{{color:primary.0}}}{{{eval:L*l+L*t/2;d}}}~\unit{m^2}$.'],
    r'Quelle est la hauteur du pignon seul ?',
    [('L', '6..12'), ('l', '3..6'), ('t', '2..5')], [('L', R(6, 12)), ('l', R(3, 6)), ('t', R(2, 5))],
    lambda t: t['l'] != t['t'], ['l!=t'], decimal=True)
_vllt = lambda t: {'L': t['L'], 'l': t['l'], 't': t['t']}
ajouter('30-P5-probleme-facade-maison', modele(
    'Problème : la façade d\'une maison', '5-061', N_AIRE, [_p5_0, _p5_1],
    _p5_0s(0, _vllt) + _p5_1s(1, _vllt),
    'Saisie : aire d\'une façade (rectangle + pignon), hauteur du pignon donnée ou à déduire ; erreurs :'
    ' sans ÷ 2, une seule figure, hauteur totale', delay=60))

M_P6_SANS2 = 'Tu as oublié de diviser par 2 : l\'aire d\'un triangle est base × hauteur ÷ 2.'
M_P6_AIRE = 'Tu as calculé l\'aire du terrain, en m² : il reste à la multiplier par la masse de graines'\
    ' pour 1 m².'
M_P6_SOMME = 'On multiplie la base par la hauteur pour l\'aire, on ne les additionne pas.'
_p6, _p6s = saisie(
    r'Un terrain a la forme d\'un triangle de base ${{b}}$ m et de hauteur associée ${{h}}$ m. Il faut'
    r' ${{g}}$ g de graines de gazon par $\unit{m^2}$.'
    + '\n\nMasse de graines $= ?$ g',
    '{{eval:b*h*g/2}}', lambda t: Fr(t['b'] * t['h'] * t['g'], 2),
    [Err('{{eval:b*h*g}}', M_P6_SANS2, 'sans ÷ 2', lambda t: t['b'] * t['h'] * t['g']),
     Err('{{eval:b*h/2}}', M_P6_AIRE, 'aire seule', lambda t: Fr(t['b'] * t['h'], 2)),
     Err('{{eval:(b+h)*g/2}}', M_P6_SOMME, 'somme', lambda t: Fr((t['b'] + t['h']) * t['g'], 2))],
    [r'Aire du terrain : ${{b}} \times {{h}} \div 2 = {{eval:b*h/2}}~\unit{m^2}$.',
     r'Graines : ${{eval:b*h/2}} \times {{g}} = \textcolor{{{color:primary.0}}}{{{eval:b*h*g/2}}}$ g.'],
    r'Calcule d\'abord l\'aire du terrain.',
    [('b', '6..12'), ('h', '4..10'), ('g', '10..30')],
    [('b', R(6, 12)), ('h', R(4, 10)), ('g', range(10, 31, 5))],
    lambda t: (t['b'] * t['h']) % 2 == 0, ['mod(b*h,2)==0', 'mod(g,5)==0'])
ajouter('31-P6-probleme-semer-terrain-triangulaire', modele(
    'Problème : semer un terrain triangulaire', '5-061', N_AIRE, [_p6],
    _p6s(0, lambda t: {'b': t['b'], 'h': t['h'], 'g': t['g']}),
    'Saisie : aire d\'un terrain triangulaire puis masse de graines ; erreurs : sans ÷ 2, aire seule,'
    ' somme', delay=50))

# =============================================================================================
# I. Une médiane partage l'aire en deux (5-065)
# =============================================================================================

FIG_MED_AIRES = '''

```figure
fenetre: -0.8 ; 8.8 ; -1 ; 5.4
grille: non
description: Un triangle ABC et sa médiane [AM] : M est le milieu de [BC], codé. Le triangle ABM est colorié en bleu, AMC en orange. La hauteur [AH] issue de A, commune aux deux triangles, est en pointillés.
---
B = point(0, 0, etiquette="bas-gauche")
C = point(8, 0, etiquette="bas-droite")
A = point(2.5, 4.5, etiquette="haut")
M = point(4, 0, etiquette="bas")
polygone(A, B, M, remplissage="bleu")
polygone(A, M, C, remplissage="orange")
marque_segment(B, M)
marque_segment(M, C)
H = point(2.5, 0, etiquette="bas")
segment(A, H, trait="pointilles")
angle(C, H, A, marque="carre")
```'''

_d4 = modele(
    'Démonstration : une médiane partage l\'aire d\'un triangle en deux', '5-065', N_TRI,
    [ranger(r'$[AM]$ est la médiane issue de $A$ du triangle $ABC$. On veut démontrer que les triangles'
            r' $ABM$ et $AMC$ ont la même aire.' + FIG_MED_AIRES
            + '\n\nRange les étapes de la démonstration dans l\'ordre.',
            [r'$[AM]$ est la médiane issue de $A$, donc $M$ est le milieu de $[BC]$ : $BM = MC$.',
             r'Les triangles $ABM$ et $AMC$ ont la même hauteur $[AH]$, issue de $A$, associée aux bases'
             r' $[BM]$ et $[MC]$.',
             r'Ils ont des bases de même longueur et la même hauteur, donc la même aire :'
             r' $BM \times AH \div 2 = MC \times AH \div 2$.'],
            [r'On part de la définition de la médiane : $M$ est le milieu de $[BC]$.',
             r'Les deux bases $[BM]$ et $[MC]$ sont sur la même droite $(BC)$ : la hauteur issue de $A$ est'
             r' la même pour les deux triangles.',
             r'Même base, même hauteur : même aire.'],
            r'Que dit la définition de la médiane ? Puis, de quoi dépend l\'aire d\'un triangle ?')],
    [], 'Étapes à ranger : M milieu donc BM = MC, même hauteur issue de A, même aire', intent='proof',
    delay=50)
ajouter('32-D4-demonstration-mediane-aires-etapes', _d4)

ajouter('33-D5-demonstration-mediane-aires-justifier', modele(
    'Démonstration de la médiane et des aires : justifier une étape', '5-065', N_TRI,
    [choix(r'$[AM]$ est la médiane issue de $A$ du triangle $ABC$.' + FIG_MED_AIRES
           + '\n\nPourquoi $BM = MC$ ?',
           r'$M$ est le milieu de $[BC]$, par définition de la médiane',
           [r'on les a mesurées sur la figure', r'la médiane est perpendiculaire à $(BC)$',
            r'le triangle $ABC$ est isocèle'],
           [r'La médiane issue de $A$ joint $A$ au **milieu** de $[BC]$ : donc $BM = MC$.',
            r'Rien ne dit que la médiane est perpendiculaire à $(BC)$, ni que le triangle est isocèle.'],
           r'Relis la définition de la médiane.'),
     choix(r'$[AM]$ est la médiane issue de $A$ du triangle $ABC$.' + FIG_MED_AIRES
           + '\n\nPourquoi les triangles $ABM$ et $AMC$ ont-ils la même hauteur ?',
           r'c\'est la même hauteur $[AH]$, issue de $A$ et perpendiculaire à $(BC)$',
           [r'$[AM]$ est leur hauteur commune', r'ils sont superposables',
            r'on l\'a mesurée sur la figure'],
           [r'Les bases $[BM]$ et $[MC]$ sont sur la même droite $(BC)$, et les deux triangles ont le même'
            r' sommet $A$.',
            r'La hauteur issue de $A$ est donc la même : $[AH]$. La médiane $[AM]$ n\'est pas, en général,'
            r' perpendiculaire à $(BC)$.'],
           r'Où sont les deux bases ? Quel est le sommet opposé ?')],
    specs_choix(0, 'définition de la médiane', ['mesure', 'perpendiculaire', 'isocèle'])
    + specs_choix(1, 'même hauteur AH', ['AM hauteur', 'superposables', 'mesure']),
    'Choix : justifier BM = MC (définition de la médiane) et la hauteur commune ; pièges : mesure, médiane'
    ' perpendiculaire, isocèle, superposables', intent='proof', delay=30))


# =============================================================================================
# Étapes à ranger : ordre affiché relevé par ranger-attendus.ts sous les variables des specs
# =============================================================================================

ORDRES = {
    '05-D1': ['3', '0', '1', '2'],
    '14-M2': ['2', '0', '1'],
    '32-D4': ['2', '0', '1'],
}


def poser_specs_ranger():
    for nom, m in MODELES:
        for prefixe, ordre in ORDRES.items():
            if nom.startswith(prefixe) and ordre:
                m['testSpecs'] = specs_ranger(0, ordre)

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
