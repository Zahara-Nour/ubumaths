"""Écrit les 14 modèles neufs du chantier series-4e-milieux (4e, « Démontrer avec les milieux : droite des milieux
et cercle circonscrit ») dans scripts/questions/4e-series-milieux/.

Phase 0 validée par David le 2026-12-21 : docs/wip/series-4e-milieux-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-4e-pythagore) :
- Cours : cartes à retourner (C1, C3 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE, sans calcul (bonne proposition écrite en premier, index 0, options mélangées), ou
  étapes à ranger (M2, M4 v0). Intention `method`.
- A1, P1, V1 v1, A3, P3, A4 v1 : cases numériques, trois erreurs prévues par case, vérifiées sur tous les
  tirages par `verifier()` (ni la bonne réponse, ni deux erreurs égales).
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point (lu en base) : 4-033 « droite des milieux » ; 4-036, 4-037, 4-038 « triangles ».

Usage : python3 docs/wip/questions/series-4e-milieux.py scripts/questions/4e-series-milieux
        python3 docs/wip/questions/series-4e-milieux.py --verifier
"""
import json
import os
import sys
from fractions import Fraction as Fr

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_DM = 'Géométrie > Théorème de Thalès > droite des milieux'
N_TR = 'Géométrie > Figures planes > triangles'
COUL = r'\textcolor{{{color:primary}}}'


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, variations, specs, description, intent=None, carte=False, delay=20):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title, 'description': description,
            'grades': ['4'], 'level': 1, 'delay': delay, 'status': 'draft', 'options': options,
            'shared': {}, 'variations': variations, 'testSpecs': specs}


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': x} for n, x in variables]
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


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, x in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + x, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec("Étapes dans l'ordre", vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect', variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def tape(x):
    """Nombre tel que l'élève le tape (virgule décimale)."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ('%.4f' % float(x)).rstrip('0').rstrip('.').replace('.', '{,}')


MODELES = []
NUM = {}  # (nom, vi) -> dict(dom, cond, juste, errs, spec)


def ajouter(nom, m):
    MODELES.append((nom, m))


def tirages(dom, cond=lambda t: True):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return [t for t in out if cond(t)]


def num_v(nom, vi, enonce, juste_tpl, errs, steps, hint, variables, conditions, dom, cond, juste, spec_t):
    """Case numérique. errs = [(label, gabarit, message, valeur(t))]."""
    NUM[(nom, vi)] = dict(dom=dom, cond=cond, juste=juste, errs=[x[3] for x in errs], spec=spec_t,
                          labels=[x[0] for x in errs], msgs=[x[2] for x in errs])
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': juste_tpl, 'expectedErrors': [
                       {'label': l, 'answer': a, 'message': m} for l, a, m, _ in errs]}],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def resoudre(msg, t):
    for k, v in t.items():
        msg = msg.replace('{{' + k + '}}', str(v))
    assert '{{' not in msg, msg
    return msg


def specs_num(nom):
    out = []
    for (n, vi), d in sorted(NUM.items(), key=lambda x: x[0][1]):
        if n != nom:
            continue
        t = d['spec']
        out.append(spec('Juste : ' + tape(d['juste'](t)), vi, tape(d['juste'](t)), 'correct', t))
        for l, f, m in zip(d['labels'], d['errs'], d['msgs']):
            out.append(spec('Erreur prévue : ' + l[0].lower() + l[1:], vi, tape(f(t)), 'incorrect', t,
                            resoudre(m, t)))
    return out


R = lambda a, b: list(range(a, b + 1))

# --- Figures ----------------------------------------------------------------------------------------------

FIG_MN = r"""

```figure
fenetre: 0 ; 10 ; 0 ; 9
description: Triangle ABC ; M est le milieu de [AB], N est le milieu de [AC].
---
A = point(4, 7.5, etiquette="haut")
B = point(1, 1, etiquette="bas-gauche")
C = point(9, 1.5, etiquette="bas-droite")
M = milieu(A, B)
N = milieu(A, C)
style(M, etiquette="gauche")
style(N, etiquette="droite")
segment(A, B)
segment(B, C)
segment(C, A)
segment(M, N)
marque_segment(A, M)
marque_segment(M, B)
marque_segment(A, N, traits=2)
marque_segment(N, C, traits=2)
```"""

FIG_IJK = r"""

```figure
fenetre: 0 ; 10 ; 0 ; 9
description: Triangle ABC ; I, J et K sont les milieux de [BC], [CA] et [AB] ; triangle IJK. La figure n'est pas en vraie grandeur.
---
A = point(4, 7.5, etiquette="haut")
B = point(1, 1, etiquette="bas-gauche")
C = point(9, 1.5, etiquette="bas-droite")
I = milieu(B, C)
J = milieu(C, A)
K = milieu(A, B)
style(I, etiquette="bas")
style(J, etiquette="droite")
style(K, etiquette="gauche")
segment(A, B)
segment(B, C)
segment(C, A)
segment(I, J)
segment(J, K)
segment(K, I)
marque_segment(B, I)
marque_segment(I, C)
marque_segment(C, J, traits=2)
marque_segment(J, A, traits=2)
marque_segment(A, K, traits=3)
marque_segment(K, B, traits=3)
```"""

FIG_RECT = r"""

```figure
fenetre: 0 ; 10 ; 0 ; 8
description: Triangle ABC rectangle en A ; M est le milieu de l'hypoténuse [BC] ; médiane [AM]. La figure n'est pas en vraie grandeur.
---
A = point(1, 1, etiquette="bas-gauche")
B = point(9, 1, etiquette="bas-droite")
C = point(1, 7, etiquette="haut-gauche")
M = milieu(B, C)
style(M, etiquette="haut-droite")
segment(A, B)
segment(B, C)
segment(C, A)
segment(A, M)
angle(B, A, C, marque="carre")
marque_segment(B, M)
marque_segment(M, C)
```"""


def fig_quad(perp):
    pts = (('A = point(4, 1, etiquette="bas")', 'B = point(9, 4, etiquette="droite")',
            'C = point(4, 8, etiquette="haut")', 'D = point(1, 4, etiquette="gauche")') if perp else
           ('A = point(1, 2, etiquette="bas-gauche")', 'B = point(7, 1, etiquette="bas-droite")',
            'C = point(9, 6, etiquette="haut-droite")', 'D = point(3, 8, etiquette="haut-gauche")'))
    desc = ('Quadrilatère ABCD aux diagonales perpendiculaires ; I, J, K, L milieux de ses côtés ; quadrilatère IJKL.'
            if perp else 'Quadrilatère ABCD ; I, J, K, L milieux de ses côtés ; quadrilatère IJKL ; diagonales'
            ' [AC] et [BD]. La figure n\'est pas en vraie grandeur.')
    return ('\n\n```figure\nfenetre: 0 ; 10 ; 0 ; 9\ndescription: ' + desc + '\n---\n' + '\n'.join(pts) + '\n'
            'I = milieu(A, B)\nJ = milieu(B, C)\nK = milieu(C, D)\nL = milieu(D, A)\n'
            'style(I, etiquette="bas")\nstyle(J, etiquette="droite")\nstyle(K, etiquette="haut")\n'
            'style(L, etiquette="gauche")\n'
            'segment(A, B)\nsegment(B, C)\nsegment(C, D)\nsegment(D, A)\n'
            'segment(I, J)\nsegment(J, K)\nsegment(K, L)\nsegment(L, I)\n'
            'segment(A, C)\nsegment(B, D)\n```')


# =============================================================================================
# 1. Théorèmes des milieux (4-033)
# =============================================================================================

TH1 = "dans un triangle, la droite qui passe par les milieux de deux côtés est **parallèle** au troisième côté"
TH2 = "dans un triangle, le segment qui joint les milieux de deux côtés mesure la **moitié** du troisième côté"
TH3 = ("dans un triangle, la droite qui passe par le milieu d'un côté et qui est **parallèle** à un deuxième côté"
       " coupe le troisième côté **en son milieu**")

ajouter('01-C1-carte-droite-des-milieux', modele(
    'Cours : la droite des milieux', N_DM, '4-033',
    [carte_v(r"Que disent les trois théorèmes de la droite des milieux ? À quoi sert chacun ?" + FIG_MN,
             [r"Dans le triangle $ABC$, $M$ est le milieu de $[AB]$ et $N$ est le milieu de $[AC]$.",
              r"**1.** La droite $(MN)$ est **parallèle** à $(BC)$ : il sert à prouver que deux droites sont"
              r" parallèles.",
              r"**2.** $MN = \dfrac{BC}{2}$ : il sert à calculer une longueur (ou, dans l'autre sens,"
              r" $BC = 2 \times MN$).",
              r"**3.** Si $M$ est le milieu de $[AB]$ et si la parallèle à $(BC)$ qui passe par $M$ coupe $[AC]$ en"
              r" $N$, alors $N$ est le **milieu** de $[AC]$ : il sert à prouver qu'un point est un milieu.",
              r"Pour le troisième, il faut un milieu **et** une parallèle ; un milieu seul ne suffit pas."],
             r"Quelles droites et quelles longueurs la figure permet-elle de comparer ?")],
    [], "Carte de cours : les trois théorèmes de la droite des milieux (parallèle, moitié, milieu) et ce que prouve"
    " chacun", 'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-droite-des-milieux', modele(
    'Cours : vrai ou faux sur la droite des milieux', N_DM, '4-033',
    [vrai_faux(r"Dans un triangle, la droite qui passe par les milieux de deux côtés est parallèle au troisième"
               r" côté.", True,
               [r"C'est le premier théorème de la droite des milieux.",
                r"Il sert à prouver que deux droites sont parallèles."],
               r"Trace un triangle, place les milieux de deux côtés : que remarques-tu ?"),
     vrai_faux(r"Dans un triangle, le segment qui joint les milieux de deux côtés mesure le double du troisième"
               r" côté.", False,
               [r"Il mesure la **moitié** du troisième côté : $MN = \dfrac{BC}{2}$.",
                r"C'est le troisième côté qui mesure le double du segment des milieux."],
               r"Le segment des milieux est-il plus court ou plus long que le troisième côté ?"),
     vrai_faux(r"Dans un triangle $ABC$, une droite qui passe par le milieu de $[AB]$ coupe toujours $[AC]$ en son"
               r" milieu.", False,
               [r"Il faut aussi que cette droite soit **parallèle** à $(BC)$.",
                r"Une droite qui passe par le milieu de $[AB]$ peut couper $[AC]$ n'importe où."],
               r"Que faut-il savoir de plus sur la droite pour utiliser le troisième théorème ?"),
     vrai_faux(r"Dans un triangle $ABC$, $M$ est le milieu de $[AB]$, le point $N$ est sur $[AC]$ et les droites"
               r" $(MN)$ et $(BC)$ sont parallèles. Alors $N$ est le milieu de $[AC]$.", True,
               [r"On a un milieu et une parallèle au troisième côté : c'est le troisième théorème de la droite des"
                r" milieux.",
                r"Donc $N$ est le milieu de $[AC]$."],
               r"Quel théorème part d'un milieu et d'une parallèle ?")],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    "Vrai ou faux : la droite des milieux est parallèle, le segment mesure la moitié (pas le double), il faut une"
    " parallèle pour conclure à un milieu", 'course'))

ajouter('03-M1-methode-quel-theoreme', modele(
    'Méthode : quel théorème des milieux ?', N_DM, '4-033',
    [choix(r"$M$ et $N$ sont les milieux de $[AB]$ et $[AC]$. Pour prouver que $(MN)$ et $(BC)$ sont parallèles, on"
           r" utilise le théorème…",
           r"« la droite qui passe par les milieux de deux côtés est parallèle au troisième côté »",
           [r"« la parallèle à un côté qui passe par un milieu coupe le troisième côté en son milieu »",
            r"de Pythagore",
            r"qui dit qu'il suffit de mesurer les angles"],
           [r"On connaît **deux milieux** et on veut une **parallèle** : c'est le premier théorème.",
            r"Le théorème « parallèle et milieu » part d'une parallèle, qu'on ne connaît pas encore ; Pythagore"
            r" calcule une longueur ; une mesure ne prouve rien."],
           r"Que sait-on, et que veut-on prouver ?"),
     choix(r"$M$ et $N$ sont les milieux de $[AB]$ et $[AC]$, et on connaît la longueur $BC$. Pour calculer $MN$,"
           r" on…",
           r"divise $BC$ par $2$",
           [r"multiplie $BC$ par $2$", r"écrit $MN = BC$", r"utilise le théorème de Pythagore"],
           [r"Le segment qui joint les milieux de deux côtés mesure la **moitié** du troisième côté :"
            r" $MN = \dfrac{BC}{2}$.",
            r"Multiplier par $2$ donne le troisième côté à partir de $MN$, pas l'inverse ; rien ne dit que le"
            r" triangle est rectangle."],
           r"Le segment $[MN]$ est-il plus court ou plus long que $[BC]$ ?"),
     choix(r"$M$ est le milieu de $[AB]$ et $N$ est un point de $[AC]$. Pour prouver que $N$ est le milieu de $[AC]$,"
           r" il faut savoir de plus que…",
           r"$(MN)$ est parallèle à $(BC)$",
           [r"rien de plus : $N$ est sur $[AC]$", r"$MN = AM$", r"$MN = BC$"],
           [r"Le troisième théorème demande un **milieu** et une **parallèle** au troisième côté : avec"
            r" $(MN) \parallel (BC)$, on conclut que $N$ est le milieu de $[AC]$.",
            r"Un point de $[AC]$ n'en est pas forcément le milieu ; $MN = AM$ ne dit rien de $N$ ; et $MN$ vaut la"
            r" moitié de $BC$, pas $BC$."],
           r"Quel théorème a pour conclusion « est le milieu » ?")],
    specs_choix(0, 'Premier théorème', ['troisième théorème', 'Pythagore', 'mesurer'])
    + specs_choix(1, 'Moitié', ['double', 'égal', 'Pythagore'])
    + specs_choix(2, 'Parallèle', ['rien de plus', 'MN = AM', 'MN = BC']),
    "Choisir sans calculer le théorème des milieux selon le but : prouver un parallélisme, calculer une longueur,"
    " prouver un milieu", 'method'))

M2_V = [
    ranger(r"Range les étapes de la démonstration dans l'ordre.\n\nDans le triangle $ABC$, $M$ est le milieu de"
           r" $[AB]$ et $N$ est le milieu de $[AC]$. On veut prouver que $(MN)$ et $(BC)$ sont parallèles.",
           [r"On sait que $M$ est le milieu de $[AB]$ et que $N$ est le milieu de $[AC]$.",
            r"Or, " + TH1.replace('**', '') + ".",
            r"Donc $(MN)$ et $(BC)$ sont parallèles."],
           [r"Une démonstration part de ce qu'on **sait** (les données), cite une **propriété** du cours, puis"
            r" **conclut**.",
            r"On sait que $M$ et $N$ sont les milieux de $[AB]$ et $[AC]$. Or " + TH1 + r". Donc"
            r" $(MN) \parallel (BC)$."],
           r"Par quoi commence une démonstration : la conclusion, la propriété ou les données ?"),
    ranger(r"Range les étapes de la démonstration dans l'ordre.\n\nDans le triangle $ABC$, $M$ est le milieu de"
           r" $[AB]$ ; la parallèle à $(BC)$ qui passe par $M$ coupe $[AC]$ en $N$. On veut prouver que $N$ est le"
           r" milieu de $[AC]$.",
           [r"On sait que $M$ est le milieu de $[AB]$ et que $(MN)$ est parallèle à $(BC)$.",
            r"Or, " + TH3.replace('**', '') + ".",
            r"Donc $N$ est le milieu de $[AC]$."],
           [r"Une démonstration part de ce qu'on **sait** (les données), cite une **propriété** du cours, puis"
            r" **conclut**.",
            r"On sait que $M$ est le milieu de $[AB]$ et que $(MN) \parallel (BC)$. Or " + TH3 + r". Donc $N$ est"
            r" le milieu de $[AC]$."],
           r"Quelle phrase commence par « Or » ? Quelle phrase commence par « Donc » ?"),
]
ORDRES_M2 = {0: ({}, ['2', '0', '1']), 1: ({}, ['2', '0', '1'])}

ajouter('04-M2-methode-rediger', modele(
    'Méthode : rédiger avec la droite des milieux', N_DM, '4-033', M2_V, [],
    "Ranger les étapes d'une démonstration courte (on sait que, or, donc) : la droite des milieux est parallèle ;"
    " le milieu par la parallèle", 'method'))

# --- A1 : le triangle des milieux -------------------------------------------------------------------------

T_TRI = dict(a=R(4, 15), b=R(4, 15), c=R(4, 15))
C_TRI = lambda t: t['a'] < t['b'] + t['c'] and t['b'] < t['a'] + t['c'] and t['c'] < t['a'] + t['b']
A1 = '05-A1-triangle-des-milieux'
A1_V = [
    num_v(A1, 0,
          r"Le triangle $ABC$ a pour côtés $BC = {{a}}~\unit{cm}$, $CA = {{b}}~\unit{cm}$ et $AB = {{c}}~\unit{cm}$."
          r" $I$, $J$ et $K$ sont les milieux de $[BC]$, $[CA]$ et $[AB]$." + FIG_IJK
          + r"\n\nPérimètre du triangle $IJK$ : $p = ?~\unit{cm}$",
          '{{eval:(a+b+c)/2;d}}',
          [('Périmètre de ABC recopié', '{{eval:a+b+c}}',
            "C'est le périmètre du triangle $ABC$. Chaque côté de $IJK$ joint deux milieux : il mesure la"
            " **moitié** d'un côté de $ABC$.", lambda t: t['a'] + t['b'] + t['c']),
           ('Double au lieu de la moitié', '{{eval:2*(a+b+c)}}',
            "Les côtés de $IJK$ sont plus **courts** que ceux de $ABC$ : chacun en mesure la moitié, pas le"
            " double.", lambda t: 2 * (t['a'] + t['b'] + t['c'])),
           ('Un seul côté divisé', '{{eval:a/2+b+c;d}}',
            "Les **trois** côtés de $IJK$ joignent des milieux : chacun mesure la moitié d'un côté de $ABC$.",
            lambda t: Fr(t['a'], 2) + t['b'] + t['c'])],
          [r"Chaque côté du triangle $IJK$ joint les milieux de deux côtés de $ABC$ : il mesure la **moitié** du"
           r" troisième côté. Par exemple $JK = \dfrac{BC}{2}$.",
           r"$p = \dfrac{ {{a}} }{2} + \dfrac{ {{b}} }{2} + \dfrac{ {{c}} }{2} = \dfrac{ {{eval:a+b+c}} }{2} = "
           + COUL + r"{ {{eval:(a+b+c)/2;d}} }~\unit{cm}$."],
          r"Quel côté de $ABC$ le segment $[JK]$ fait-il penser ? Quelle fraction en mesure-t-il ?",
          [('a', '4..15'), ('b', '4..15'), ('c', '4..15')], ['a < b + c', 'b < a + c', 'c < a + b'],
          T_TRI, C_TRI, lambda t: Fr(t['a'] + t['b'] + t['c'], 2), dict(a=7, b=8, c=10)),
    num_v(A1, 1,
          r"$I$, $J$ et $K$ sont les milieux des côtés du triangle $ABC$. Le triangle $IJK$ a pour périmètre"
          r" ${{p}}~\unit{cm}$." + FIG_IJK + r"\n\nPérimètre du triangle $ABC$ : $P = ?~\unit{cm}$",
          '{{eval:2*p}}',
          [('Périmètre recopié', '{{p}}',
            "C'est le périmètre du triangle $IJK$. Le triangle $ABC$ est plus grand : chacun de ses côtés mesure le"
            " **double** d'un côté de $IJK$.", lambda t: t['p']),
           ('Moitié au lieu du double', '{{eval:p/2;d}}',
            "Le triangle $ABC$ est plus **grand** que $IJK$ : chacun de ses côtés mesure le double, pas la"
            " moitié.", lambda t: Fr(t['p'], 2)),
           ('Doublé deux fois', '{{eval:4*p}}',
            "On ne double qu'une fois : chaque côté de $ABC$ mesure le double du côté de $IJK$ qui lui est"
            " parallèle.", lambda t: 4 * t['p'])],
          [r"Chaque côté de $IJK$ mesure la moitié d'un côté de $ABC$ : chaque côté de $ABC$ mesure donc le"
           r" **double** d'un côté de $IJK$.",
           r"$P = 2 \times {{p}} = " + COUL + r"{ {{eval:2*p}} }~\unit{cm}$."],
          r"Les côtés de $ABC$ sont-ils plus longs ou plus courts que ceux de $IJK$ ? Combien de fois ?",
          [('p', '8..30')], [], dict(p=R(8, 30)), lambda t: True, lambda t: 2 * t['p'], dict(p=13)),
]
ajouter(A1, modele('Le triangle des milieux', N_DM, '4-033', A1_V, specs_num(A1),
                   "Le triangle formé par les milieux des trois côtés : son périmètre est la moitié de celui du"
                   " triangle, et l'inverse", delay=40))

# --- P1 : problèmes en situation --------------------------------------------------------------------------

P1 = '06-P1-probleme-milieux'
M_MOITIE = "Le segment qui joint les milieux de deux côtés mesure la **moitié** du troisième côté."
P1_V = [
    num_v(P1, 0,
          r"Pour mesurer la largeur $AB$ d'un étang, sans le traverser, Naïm choisit un point $S$ sur la rive. Il"
          r" plante un piquet $M$ au milieu de $[SA]$ et un piquet $N$ au milieu de $[SB]$, puis il mesure"
          r" $MN = {{d}}~\unit{m}$.\n\n$AB = ?~\unit{m}$",
          '{{eval:2*d}}',
          [('Longueur recopiée', '{{d}}', "Dans le triangle $SAB$, $MN$ joint deux milieux : " + M_MOITIE[0].lower()
            + M_MOITIE[1:] + " L'étang est donc plus large.", lambda t: t['d']),
           ('Moitié au lieu du double', '{{eval:d/2;d}}', "$MN$ est la moitié de $AB$ : c'est $AB$ qui mesure le"
            " **double** de $MN$, pas la moitié.", lambda t: Fr(t['d'], 2)),
           ('Doublé deux fois', '{{eval:4*d}}', "On ne double qu'une fois : $AB = 2 \\times MN$.",
            lambda t: 4 * t['d'])],
          [r"Dans le triangle $SAB$, $M$ est le milieu de $[SA]$ et $N$ celui de $[SB]$ : " + TH2 + ".",
           r"$MN = \dfrac{AB}{2}$, donc $AB = 2 \times {{d}} = " + COUL + r"{ {{eval:2*d}} }~\unit{m}$."],
          r"Dans quel triangle les points $M$ et $N$ sont-ils des milieux de côtés ?",
          [('d', '12..45')], [], dict(d=R(12, 45)), lambda t: True, lambda t: 2 * t['d'], dict(d=23)),
    num_v(P1, 1,
          r"Les deux montants d'un escabeau ouvert ont la même longueur. Une corde tendue relie leurs milieux ; elle"
          r" est parallèle au sol et mesure ${{c}}~\unit{cm}$.\n\nÉcartement des pieds de l'escabeau sur le sol :"
          r" $d = ?~\unit{cm}$",
          '{{eval:2*c}}',
          [('Longueur recopiée', '{{c}}', "La corde joint les milieux des deux montants : elle mesure la moitié"
            " de l'écartement, qui est donc plus grand.", lambda t: t['c']),
           ('Moitié au lieu du double', '{{eval:c/2;d}}', "C'est la corde qui mesure la moitié de l'écartement :"
            " l'écartement en est le **double**.", lambda t: Fr(t['c'], 2)),
           ('Doublé deux fois', '{{eval:4*c}}', "On ne double qu'une fois : l'écartement vaut deux fois la"
            " corde.", lambda t: 4 * t['c'])],
          [r"Les deux montants et le sol forment un triangle ; la corde joint les milieux de deux de ses côtés :"
           r" " + TH2 + ".",
           r"L'écartement vaut donc le double de la corde : $d = 2 \times {{c}} = " + COUL
           + r"{ {{eval:2*c}} }~\unit{cm}$."],
          r"Quel triangle forment les deux montants et le sol ?",
          [('c', '30..60')], [], dict(c=R(30, 60)), lambda t: True, lambda t: 2 * t['c'], dict(c=37)),
    num_v(P1, 2,
          r"Le pignon d'un abri de jardin a la forme d'un triangle : deux chevrons partent du faîte et reposent sur"
          r" les murs, distants de ${{L}}~\unit{m}$. Une traverse relie les milieux des deux chevrons.\n\n"
          r"Longueur de la traverse : $\ell = ?~\unit{m}$",
          '{{eval:L/2;d}}',
          [('Largeur recopiée', '{{L}}', "La traverse est plus courte que la largeur de l'abri : elle joint les"
            " milieux de deux côtés, elle mesure la moitié du troisième.", lambda t: t['L']),
           ('Double au lieu de la moitié', '{{eval:2*L}}', "La traverse est plus **courte** que la largeur :"
            " elle en mesure la moitié, pas le double.", lambda t: 2 * t['L']),
           ('Moitié de la moitié', '{{eval:L/4;d}}', "On ne divise qu'une fois par $2$ : la traverse mesure la"
            " moitié de la largeur.", lambda t: Fr(t['L'], 4))],
          [r"Les deux chevrons et le segment qui relie leurs pieds forment un triangle ; la traverse joint les"
           r" milieux de deux de ses côtés : " + TH2 + ".",
           r"$\ell = \dfrac{ {{L}} }{2} = " + COUL + r"{ {{eval:L/2;d}} }~\unit{m}$."],
          r"Quel triangle forment les deux chevrons et le sol de l'abri ?",
          [('L', '3..9')], [], dict(L=R(3, 9)), lambda t: True, lambda t: Fr(t['L'], 2), dict(L=5)),
]
ajouter(P1, modele('Problème : la droite des milieux en situation', N_DM, '4-033', P1_V, specs_num(P1),
                   "Problèmes en situation : largeur d'un étang par les milieux, écartement d'un escabeau, traverse"
                   " d'une charpente", delay=60))

# --- V1 : le parallélogramme des milieux (Varignon) ------------------------------------------------------

V1 = '07-V1-parallelogramme-des-milieux'
V1_V = [
    choix(r"$ABCD$ est un quadrilatère quelconque. $I$, $J$, $K$ et $L$ sont les milieux de $[AB]$, $[BC]$, $[CD]$"
          r" et $[DA]$. Le quadrilatère $IJKL$ est…" + fig_quad(False),
          r"un parallélogramme",
          [r"un rectangle", r"un losange", r"un quadrilatère dont on ne peut rien dire"],
          [r"Dans le triangle $ABC$, $(IJ)$ joint deux milieux : elle est parallèle à $(AC)$. Dans le triangle"
           r" $ADC$, $(LK)$ est parallèle à $(AC)$ aussi.",
           r"Donc $(IJ) \parallel (LK)$ ; de même $(JK) \parallel (IL)$, parallèles à $(BD)$ : $IJKL$ est un"
           r" **parallélogramme** (théorème de Varignon). Rien ne dit que ses angles sont droits ou ses côtés"
           r" égaux."],
          r"Dans le triangle $ABC$, que dit la droite des milieux de $(IJ)$ ?"),
    num_v(V1, 1,
          r"$ABCD$ est un quadrilatère ; ses diagonales mesurent $AC = {{p}}~\unit{cm}$ et $BD = {{q}}~\unit{cm}$."
          r" $I$, $J$, $K$ et $L$ sont les milieux de $[AB]$, $[BC]$, $[CD]$ et $[DA]$." + fig_quad(False)
          + r"\n\nPérimètre du quadrilatère $IJKL$ : $P = ?~\unit{cm}$",
          '{{eval:p+q}}',
          [('Double', '{{eval:2*(p+q)}}', "Chaque côté de $IJKL$ mesure la **moitié** d'une diagonale, pas"
            " une diagonale entière.", lambda t: 2 * (t['p'] + t['q'])),
           ('Moitié de la somme', '{{eval:(p+q)/2;d}}', "$IJKL$ a **quatre** côtés : deux mesurent la moitié de"
            " $AC$, deux la moitié de $BD$.", lambda t: Fr(t['p'] + t['q'], 2)),
           ('Quart de la somme', '{{eval:(p+q)/4;d}}', "On ne divise qu'une fois par $2$, et il y a quatre côtés :"
            " deux moitiés de $AC$, deux moitiés de $BD$.", lambda t: Fr(t['p'] + t['q'], 4))],
          [r"Dans le triangle $ABC$ : $IJ = \dfrac{AC}{2}$ ; dans le triangle $ADC$ : $LK = \dfrac{AC}{2}$. De même"
           r" $JK = IL = \dfrac{BD}{2}$.",
           r"$P = 2 \times \dfrac{ {{p}} }{2} + 2 \times \dfrac{ {{q}} }{2} = {{p}} + {{q}} = " + COUL
           + r"{ {{eval:p+q}} }~\unit{cm}$."],
          r"Dans quel triangle $[IJ]$ joint-il deux milieux ? Quelle longueur en mesure-t-il la moitié ?",
          [('p', '4..15'), ('q', '4..15')], [], dict(p=R(4, 15), q=R(4, 15)), lambda t: True,
          lambda t: t['p'] + t['q'], dict(p=9, q=6)),
    choix(r"$ABCD$ est un quadrilatère dont les diagonales $[AC]$ et $[BD]$ sont perpendiculaires. $I$, $J$, $K$ et"
          r" $L$ sont les milieux de ses côtés. Le quadrilatère $IJKL$ est…" + fig_quad(True),
          r"un rectangle",
          [r"un losange", r"un carré", r"un parallélogramme qui n'a pas d'angle droit"],
          [r"$IJKL$ est un parallélogramme ; ses côtés sont parallèles aux diagonales : $(IJ) \parallel (AC)$ et"
           r" $(JK) \parallel (BD)$.",
           r"Comme $(AC) \perp (BD)$, on a $(IJ) \perp (JK)$ : un parallélogramme qui a un angle droit est un"
           r" **rectangle**. Ce serait un losange si les diagonales avaient la même **longueur**."],
          r"À quelles droites les côtés de $IJKL$ sont-ils parallèles ?"),
]
ajouter(V1, modele('Problème : le parallélogramme des milieux', N_DM, '4-033', V1_V,
                   specs_choix(0, 'Parallélogramme', ['rectangle', 'losange', 'rien']) + specs_num(V1)
                   + specs_choix(2, 'Rectangle', ['losange', 'carré', "pas d'angle droit"]),
                   "Théorème de Varignon par la droite des milieux : les milieux d'un quadrilatère forment un"
                   " parallélogramme, de périmètre AC + BD, rectangle si les diagonales sont perpendiculaires",
                   delay=60))

# =============================================================================================
# 2. Triangle rectangle et cercle circonscrit (4-036, 4-037)
# =============================================================================================

ajouter('08-C3-carte-cercle-triangle-rectangle', modele(
    'Cours : triangle rectangle et cercle circonscrit', N_TR, '4-036',
    [carte_v(r"Que sait-on du cercle circonscrit à un triangle rectangle ? Comment prouver qu'un triangle est"
             r" rectangle avec un cercle ?" + FIG_RECT,
             [r"Si le triangle $ABC$ est rectangle en $A$, son cercle circonscrit a pour **diamètre** l'hypoténuse"
              r" $[BC]$.",
              r"Son **centre** est le milieu $M$ de $[BC]$, son **rayon** vaut $\dfrac{BC}{2}$.",
              r"Donc la médiane $[AM]$ mesure la moitié de l'hypoténuse : $AM = MB = MC = \dfrac{BC}{2}$.",
              r"Réciproquement, si le point $A$ est sur le cercle de diamètre $[BC]$ (et distinct de $B$ et $C$),"
              r" alors le triangle $ABC$ est **rectangle en $A$** : il est inscrit dans un demi-cercle."],
             r"Où est le centre du cercle qui passe par les trois sommets d'un triangle rectangle ?")],
    [], "Carte de cours : cercle circonscrit d'un triangle rectangle (diamètre = hypoténuse, centre au milieu,"
    " rayon = moitié), médiane, triangle inscrit dans un demi-cercle", 'course', carte=True, delay=30))

ajouter('09-C4-vrai-faux-cercle', modele(
    'Cours : vrai ou faux sur le triangle rectangle et son cercle', N_TR, '4-036',
    [vrai_faux(r"Le centre du cercle circonscrit à un triangle rectangle est le milieu de son hypoténuse.", True,
               [r"L'hypoténuse est un diamètre du cercle circonscrit : son milieu est le centre.",
                r"On le place sans tracer de médiatrice."],
               r"Quel côté du triangle rectangle est un diamètre de son cercle circonscrit ?"),
     vrai_faux(r"Le centre du cercle circonscrit à un triangle rectangle est le sommet de l'angle droit.", False,
               [r"Le centre est le **milieu de l'hypoténuse**, le côté opposé à l'angle droit.",
                r"Le sommet de l'angle droit est **sur** le cercle, comme les deux autres sommets."],
               r"Le cercle circonscrit passe-t-il par le sommet de l'angle droit ?"),
     vrai_faux(r"$A$ est un point du cercle de diamètre $[BC]$, distinct de $B$ et de $C$. Alors le triangle $ABC$"
               r" est rectangle en $A$.", True,
               [r"Un triangle inscrit dans un cercle qui a pour diamètre l'un de ses côtés est rectangle.",
                r"L'angle droit est au sommet opposé au diamètre : en $A$."],
               r"Quel côté du triangle est un diamètre du cercle ?"),
     vrai_faux(r"Le rayon du cercle circonscrit à un triangle rectangle est égal à la longueur de son hypoténuse.",
               False,
               [r"L'hypoténuse est un **diamètre** : le rayon en est la **moitié**.",
                r"$r = \dfrac{\text{hypoténuse}}{2}$."],
               r"Rayon et diamètre : lequel est le double de l'autre ?")],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    "Vrai ou faux : centre au milieu de l'hypoténuse (pas au sommet de l'angle droit), triangle inscrit dans un"
    " demi-cercle, rayon = moitié de l'hypoténuse", 'course'))

ajouter('10-M3-methode-angle-droit', modele(
    'Méthode : cercle ou Pythagore pour prouver un angle droit ?', N_TR, '4-036',
    [choix(r"On veut prouver que le triangle $ABC$ est rectangle, et on connaît les longueurs de ses trois côtés."
           r" On utilise…",
           r"la réciproque du théorème de Pythagore",
           [r"la propriété du triangle inscrit dans un demi-cercle", r"la droite des milieux",
            r"une mesure de l'angle au rapporteur"],
           [r"Avec trois longueurs, on compare le carré du plus long côté et la somme des carrés des deux autres :"
            r" c'est la réciproque du théorème de Pythagore.",
            r"Le demi-cercle demande de savoir que $A$ est sur un cercle ; la droite des milieux ne donne pas"
            r" d'angle droit ; une mesure ne prouve rien."],
           r"Avec des longueurs, quel théorème du chapitre de Pythagore prouve un angle droit ?"),
     choix(r"On veut prouver que le triangle $ABC$ est rectangle, et on sait que $A$ est sur le cercle de diamètre"
           r" $[BC]$. On utilise…",
           r"la propriété du triangle inscrit dans un demi-cercle",
           [r"le théorème de Pythagore", r"la contraposée du théorème de Pythagore", r"la droite des milieux"],
           [r"Un triangle inscrit dans un cercle qui a pour diamètre l'un de ses côtés est rectangle : $ABC$ est"
            r" rectangle en $A$.",
            r"Le théorème de Pythagore suppose déjà le triangle rectangle ; la contraposée prouve qu'il ne l'est"
            r" **pas** ; aucune longueur n'est donnée."],
           r"Que dit le cours d'un point placé sur un cercle de diamètre $[BC]$ ?"),
     choix(r"$O$ est le milieu de $[BC]$ et $OA = OB$. Pour prouver que le triangle $ABC$ est rectangle, on"
           r" remarque que…",
           r"$A$ est sur le cercle de diamètre $[BC]$",
           [r"le triangle $ABC$ est isocèle", r"le triangle $ABC$ est équilatéral",
            r"on ne peut rien conclure sans rapporteur"],
           [r"$OA = OB = OC$ : les trois sommets sont sur le cercle de centre $O$ et de rayon $OB$, dont $[BC]$ est"
            r" un diamètre.",
            r"Donc $ABC$ est inscrit dans un demi-cercle : il est rectangle en $A$. Les triangles isocèles"
            r" $OAB$ et $OAC$ ne disent pas que $ABC$ est isocèle."],
           r"$O$ est le milieu de $[BC]$ : que vaut $OC$ ? Sur quel cercle sont $A$, $B$ et $C$ ?")],
    specs_choix(0, 'Réciproque de Pythagore', ['demi-cercle', 'droite des milieux', 'rapporteur'])
    + specs_choix(1, 'Demi-cercle', ['Pythagore', 'contraposée', 'droite des milieux'])
    + specs_choix(2, 'Cercle de diamètre [BC]', ['isocèle', 'équilatéral', 'rien']),
    "Choisir sans calculer comment prouver un angle droit : trois longueurs (réciproque de Pythagore), point sur"
    " le cercle de diamètre [BC], OA = OB = OC", 'method'))

A3 = '11-A3-mediane-angle-droit'
A3_V = [
    num_v(A3, 0,
          r"Le triangle $ABC$ est rectangle en $A$, et $M$ est le milieu de l'hypoténuse $[BC]$. On donne"
          r" $BC = {{x}}~\unit{cm}$." + FIG_RECT + r"\n\n$AM = ?~\unit{cm}$",
          '{{eval:x/2;d}}',
          [('Hypoténuse recopiée', '{{x}}', "$AM$ n'est pas l'hypoténuse : c'est un **rayon** du cercle circonscrit, dont"
            " l'hypoténuse est un diamètre.", lambda t: t['x']),
           ('Double au lieu de la moitié', '{{eval:2*x}}', "La médiane issue de $A$ est plus **courte** que"
            " l'hypoténuse : elle en mesure la moitié.", lambda t: 2 * t['x']),
           ('Moitié de la moitié', '{{eval:x/4;d}}', "On ne divise qu'une fois par $2$ : $AM = MB$, la moitié"
            " de $BC$.", lambda t: Fr(t['x'], 4))],
          [r"Le cercle circonscrit au triangle rectangle $ABC$ a pour centre $M$, milieu de l'hypoténuse : $MA$,"
           r" $MB$ et $MC$ en sont des rayons.",
           r"$AM = MB = \dfrac{BC}{2} = \dfrac{ {{x}} }{2} = " + COUL + r"{ {{eval:x/2;d}} }~\unit{cm}$."],
          r"Quel cercle passe par $A$, $B$ et $C$ ? Où est son centre ?",
          [('x', '6..20')], [], dict(x=R(6, 20)), lambda t: True, lambda t: Fr(t['x'], 2), dict(x=13)),
    num_v(A3, 1,
          r"Le triangle $ABC$ est rectangle en $A$, et $M$ est le milieu de l'hypoténuse $[BC]$. On donne"
          r" $AM = {{y}}~\unit{cm}$." + FIG_RECT + r"\n\n$BC = ?~\unit{cm}$",
          '{{eval:2*y}}',
          [('Médiane recopiée', '{{y}}', "$BC$ est un **diamètre** du cercle circonscrit, $AM$ un rayon :"
            " $BC$ est plus long.", lambda t: t['y']),
           ('Moitié au lieu du double', '{{eval:y/2;d}}', "C'est $AM$ qui mesure la moitié de $BC$ : $BC$ en"
            " est le **double**.", lambda t: Fr(t['y'], 2)),
           ('Doublé deux fois', '{{eval:4*y}}', "On ne double qu'une fois : $BC = MB + MC = 2 \\times AM$.",
            lambda t: 4 * t['y'])],
          [r"$M$ est le centre du cercle circonscrit au triangle rectangle $ABC$ : $MA = MB = MC$, et $[BC]$ est un"
           r" diamètre.",
           r"$BC = 2 \times AM = 2 \times {{y}} = " + COUL + r"{ {{eval:2*y}} }~\unit{cm}$."],
          r"$MB$ et $MC$ sont-ils égaux à $AM$ ? Pourquoi ?",
          [('y', '3..12')], [], dict(y=R(3, 12)), lambda t: True, lambda t: 2 * t['y'], dict(y=7)),
]
ajouter(A3, modele("La médiane issue de l'angle droit", N_TR, '4-037', A3_V, specs_num(A3),
                   "Triangle rectangle : la médiane issue de l'angle droit mesure la moitié de l'hypoténuse (AM"
                   " connaissant BC, puis BC connaissant AM)", delay=30))

P3 = '12-P3-angle-droit-situation'
TRIP = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20)]
P3_V = [
    num_v(P3, 0,
          r"Une photographe veut voir les deux extrémités $A$ et $B$ d'une façade de ${{L}}~\unit{m}$ « sous un angle"
          r" droit » : l'angle $\widehat{APB}$ doit être droit, $P$ étant sa place devant la façade. $O$ est le"
          r" milieu de $[AB]$.\n\nDistance entre la photographe et le milieu de la façade : $OP = ?~\unit{m}$",
          '{{eval:L/2;d}}',
          [('Façade recopiée', '{{L}}', "La façade est un **diamètre** du cercle où se place la photographe ;"
            " $OP$ en est un rayon.", lambda t: t['L']),
           ('Double au lieu de la moitié', '{{eval:2*L}}', "Le rayon est plus **court** que le diamètre : il en"
            " mesure la moitié.", lambda t: 2 * t['L']),
           ('Moitié de la moitié', '{{eval:L/4;d}}', "On ne divise qu'une fois par $2$ : $OP = OA$, la moitié"
            " de $AB$.", lambda t: Fr(t['L'], 4))],
          [r"Le triangle $APB$ est rectangle en $P$ : $P$ est sur le cercle de diamètre $[AB]$, de centre $O$.",
           r"$OP$ est un rayon : $OP = \dfrac{AB}{2} = \dfrac{ {{L}} }{2} = " + COUL
           + r"{ {{eval:L/2;d}} }~\unit{m}$."],
          r"Où sont tous les points $P$ tels que le triangle $APB$ soit rectangle en $P$ ?",
          [('L', '12..40')], [], dict(L=R(12, 40)), lambda t: True, lambda t: Fr(t['L'], 2), dict(L=25)),
    num_v(P3, 1,
          r"Lina se tient au point $C$, à ${{u}}~\unit{m}$ d'un arbre $A$ et à ${{w}}~\unit{m}$ d'un arbre $B$. Elle"
          r" est sur le cercle de diamètre $[AB]$.\n\nDistance entre les deux arbres : $AB = ?~\unit{m}$",
          '{{z}}',
          [('Distances ajoutées', '{{eval:u+w}}', "On n'ajoute pas les longueurs : ce sont leurs **carrés** qui"
            " s'ajoutent (théorème de Pythagore), puis on prend la racine carrée.", lambda t: t['u'] + t['w']),
           ('Racine oubliée', '{{eval:u^2+w^2}}', "Tu as calculé $AB^2$ : il reste à prendre sa racine"
            " carrée.", lambda t: t['u'] ** 2 + t['w'] ** 2),
           ('Distances soustraites', '{{eval:w-u}}', "Le triangle $ABC$ est rectangle en $C$ : le côté opposé à $C$"
            " est l'hypoténuse, le plus long côté. On ajoute les carrés des deux autres côtés.",
            lambda t: t['w'] - t['u'])],
          [r"$C$ est sur le cercle de diamètre $[AB]$ : le triangle $ABC$ est **rectangle en $C$**, d'hypoténuse"
           r" $[AB]$.",
           r"D'après le théorème de Pythagore : $AB^2 = {{u}}^2 + {{w}}^2 = {{eval:u^2+w^2}}$, donc"
           r" $AB = \sqrt{ {{eval:u^2+w^2}} } = " + COUL + r"{ {{z}} }~\unit{m}$."],
          r"Que dit la position de Lina sur l'angle $\widehat{ACB}$ ?",
          [('t', '0..5'),
           ('u', ''.join('{{if:t==%d|%d|}}' % (k, a) for k, (a, b, c) in enumerate(TRIP))),
           ('w', ''.join('{{if:t==%d|%d|}}' % (k, b) for k, (a, b, c) in enumerate(TRIP))),
           ('z', ''.join('{{if:t==%d|%d|}}' % (k, c) for k, (a, b, c) in enumerate(TRIP)))], [],
          dict(t=R(0, 5)), lambda t: True, lambda t: TRIP[t['t']][2], dict(t=2)),
]
# P3 v1 : variables tirées par t ; la spec et la vérification lisent u, w, z dans TRIP.


def p3v1(t):
    a, b, c = TRIP[t['t']]
    return {'t': t['t'], 'u': a, 'w': b, 'z': c}


ajouter(P3, None)

# =============================================================================================
# 3. Rectangle sans équerre (4-038)
# =============================================================================================

M4_V = [
    ranger(r"On veut construire, sans équerre, le rectangle $ABCD$ dont on connaît le côté $AB$ et la diagonale"
           r" $AC$. Range les étapes de la construction dans l'ordre.",
           [r"Tracer la diagonale $[AC]$.",
            r"Placer le milieu $O$ de $[AC]$.",
            r"Tracer le cercle de centre $O$ qui passe par $A$.",
            r"Placer $B$ sur ce cercle, à la distance $AB$ de $A$ (au compas).",
            r"Placer $D$ sur la droite $(BO)$, de l'autre côté de $O$, avec $OD = OB$, puis tracer les côtés."],
           [r"Les diagonales d'un rectangle ont le **même milieu** et la **même longueur** : on part de $[AC]$ et"
            r" de son milieu $O$.",
            r"$B$ est sur le cercle de diamètre $[AC]$ : l'angle en $B$ est droit. Ce cercle se trace avant de"
            r" placer $B$, et $D$ se place après $B$, symétrique de $B$ par rapport à $O$."],
           r"Pour placer $B$ sur le cercle, de quoi a-t-on besoin d'abord ?"),
    choix(r"Dans la construction du rectangle $ABCD$, sans équerre, on a placé $B$ sur le cercle de diamètre $[AC]$."
          r" L'angle en $B$ est droit parce que…",
          r"$B$ est sur le cercle de diamètre $[AC]$",
          [r"$AB$ est plus court que $AC$", r"$OB = OA$, donc le triangle $OAB$ est isocèle",
           r"on l'a vérifié à l'œil sur la figure"],
          [r"Un triangle inscrit dans un cercle qui a pour diamètre l'un de ses côtés est rectangle : $ABC$ est"
           r" rectangle en $B$.",
           r"Être plus court ne donne pas d'angle droit ; $OAB$ isocèle ne parle pas de l'angle $\widehat{ABC}$ ;"
           r" l'œil ne prouve rien."],
          r"Quelle propriété du cours relie un cercle et un angle droit ?"),
    choix(r"Deux segments $[AC]$ et $[BD]$ ont la même longueur et le même milieu. Le quadrilatère $ABCD$ est…",
          r"un rectangle",
          [r"un losange", r"un carré", r"un trapèze"],
          [r"Des diagonales qui ont le même milieu : $ABCD$ est un parallélogramme. Un parallélogramme dont les"
           r" diagonales ont la même longueur est un **rectangle**.",
           r"Le losange demande des diagonales **perpendiculaires** ; le carré, les deux à la fois ; rien ne dit"
           r" ici que les diagonales sont perpendiculaires."],
          r"Que dit le cours d'un parallélogramme dont les diagonales ont la même longueur ?"),
]
ORDRES_M4 = {0: ({}, ['4', '0', '1', '2', '3'])}
ajouter('13-M4-methode-rectangle', modele(
    'Méthode : construire un rectangle sans équerre', N_TR, '4-038', M4_V,
    specs_choix(1, 'Cercle de diamètre [AC]', ['plus court', 'isocèle', 'à l\'œil'])
    + specs_choix(2, 'Rectangle', ['losange', 'carré', 'trapèze']),
    "Construire un rectangle sans équerre : l'ordre de la construction par le cercle de diamètre la diagonale, et"
    " les propriétés qui la justifient", 'method'))

A4 = '14-A4-corde-treize-noeuds'
A4_V = [
    choix(r"Une corde à treize nœuds est partagée en $12$ intervalles égaux. Pour obtenir un angle droit, les"
          r" bâtisseurs la tendaient en triangle, avec des côtés de…",
          r"$3$, $4$ et $5$ intervalles",
          [r"$4$, $4$ et $4$ intervalles", r"$2$, $5$ et $5$ intervalles", r"$3$, $3$ et $6$ intervalles"],
          [r"$3^2 + 4^2 = 9 + 16 = 25 = 5^2$ : d'après la réciproque du théorème de Pythagore, le triangle est"
           r" rectangle.",
           r"$4$, $4$, $4$ donne un triangle équilatéral ; $2^2 + 5^2 \neq 5^2$ ; et $3 + 3 = 6$ : la corde serait"
           r" toute à plat, sans triangle."],
          r"Pour chaque proposition, compare le carré du plus long côté et la somme des carrés des deux autres."),
    num_v(A4, 1,
          r"Pour tracer un angle droit au coin d'un potager, un jardinier marque un point à ${{eval:3*k}}~\unit{m}$ du"
          r" coin sur un côté, et un point à ${{eval:4*k}}~\unit{m}$ du coin sur l'autre côté.\n\nDistance entre"
          r" les deux marques quand l'angle est droit : $d = ?~\unit{m}$",
          '{{eval:5*k}}',
          [('Longueurs ajoutées', '{{eval:7*k}}', "On n'ajoute pas les longueurs : ce sont leurs **carrés** qui"
            " s'ajoutent (théorème de Pythagore), puis on prend la racine carrée.", lambda t: 7 * t['k']),
           ('Racine oubliée', '{{eval:25*k^2}}', "Tu as calculé $d^2$ : il reste à prendre sa racine carrée.",
            lambda t: 25 * t['k'] ** 2),
           ('Toute la corde', '{{eval:12*k}}', "Ce nombre est le tour complet du triangle, pas la distance entre"
            " les deux marques.", lambda t: 12 * t['k'])],
          [r"L'angle au coin est droit : le coin et les deux marques forment un triangle rectangle, d'hypoténuse"
           r" le segment qui joint les marques.",
           r"$d^2 = {{eval:3*k}}^2 + {{eval:4*k}}^2 = {{eval:25*k^2}}$, donc $d = " + COUL
           + r"{ {{eval:5*k}} }~\unit{m}$. C'est le triangle $3$, $4$, $5$ de la corde à treize nœuds, agrandi."],
          r"Si l'angle est droit, quel triangle forment le coin et les deux marques ?",
          [('k', '1..6')], [], dict(k=R(1, 6)), lambda t: True, lambda t: 5 * t['k'], dict(k=2)),
]
ajouter(A4, modele('La corde à treize nœuds', N_TR, '4-038', A4_V,
                   specs_choix(0, '3, 4 et 5', ['4, 4, 4', '2, 5, 5', '3, 3, 6']) + specs_num(A4),
                   "Angle droit sans équerre par le triangle 3-4-5 : la corde à treize nœuds, la distance entre deux"
                   " marques", delay=40))


# =============================================================================================
# P3 (déclaré plus haut) : specs lues sur les triplets
# =============================================================================================

def p3_modele():
    specs = []
    for vi in (0, 1):
        d = NUM[(P3, vi)]
        t = d['spec'] if vi == 0 else p3v1(d['spec'])
        var = t if vi == 0 else {'t': t['t']}
        specs.append(spec('Juste : ' + tape(d['juste'](t)), vi, tape(d['juste'](t)), 'correct', var))
        for l, f, m in zip(d['labels'], d['errs'], d['msgs']):
            specs.append(spec('Erreur prévue : ' + l[0].lower() + l[1:], vi, tape(f(t)), 'incorrect', var,
                              resoudre(m, t)))
    return modele('Problème : voir un segment sous un angle droit', N_TR, '4-036', P3_V, specs,
                  "Triangle inscrit dans un demi-cercle en situation : distance au milieu d'une façade vue sous un"
                  " angle droit, longueur d'un segment vu sous un angle droit (Pythagore)", delay=60)


MODELES[[n for n, _ in MODELES].index(P3)] = (P3, p3_modele())


# =============================================================================================
# Étapes à ranger : ordre affiché (relevé par ranger-attendus.ts, sous les variables des specs)
# =============================================================================================

def poser_specs_ranger(ordres):
    for nom, m in MODELES:
        if nom in ordres:
            for vi, (var, ordre) in sorted(ordres[nom].items()):
                assert ordre is not None, (nom, vi, 'ordre à relever par ranger-attendus.ts')
                m['testSpecs'] = [s for s in m['testSpecs'] if s['variationIndex'] != vi] + specs_ranger(vi, ordre,
                                                                                                         var)
            m['testSpecs'].sort(key=lambda s: s['variationIndex'])


ORDRES = {'04-M2-methode-rediger': ORDRES_M2, '13-M4-methode-rectangle': ORDRES_M4}


# =============================================================================================
# Vérification des erreurs prévues sur tous les tirages
# =============================================================================================

def verifier():
    soucis = 0
    for (nom, vi), d in NUM.items():
        ts = tirages(d['dom'], d['cond'])
        if nom == P3 and vi == 1:
            ts = [p3v1(t) for t in ts]
        for t in ts:
            j = Fr(d['juste'](t))
            vals = [Fr(f(t)) for f in d['errs']]
            if j in vals or len(set(vals)) < len(vals) or any(v <= 0 for v in vals):
                soucis += 1
                print('SOUCI', nom, vi, t, j, vals)
            for v in [j] + vals:
                if (v * 10000).denominator != 1 or v >= 10000:
                    soucis += 1
                    print('SOUCI (décimal long ou ≥ 10 000)', nom, vi, t, v)
        print(f'  {nom} v{vi} : {len(ts)} tirages')
    print('soucis :', soucis)
    return soucis


# =============================================================================================
# Écriture
# =============================================================================================

def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple ; `\\n` littéral des chaînes brutes → saut de ligne."""
    if isinstance(x, str):
        return x.replace("\\'", "'").replace('\\n', '\n')
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(dossier, nom, m):
    m = sans_barre(m)
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, nom + '.json')
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    if verifier():
        sys.exit(1)
    if '--verifier' in sys.argv:
        sys.exit(0)
    sans_ordre = '--sans-ordre' in sys.argv
    if not sans_ordre:
        poser_specs_ranger(ORDRES)
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1], '(sans les specs des étapes à ranger)' if sans_ordre
          else '')
