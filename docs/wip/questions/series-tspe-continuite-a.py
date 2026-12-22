"""Écrit les modèles des groupes A à E du chantier series-tspe-continuite (Terminale spécialité,
partie « Continuité ») dans scripts/questions/tspe-series-continuite-a/.

Phase 0 validée par David : docs/wip/series-tspe-continuite-progress.md, section « Lot des
modèles : phase 0 », groupes A, B, C, D, E (16 modèles) :
- A. Continuité en un point · Cours : A1 à A5 (TSPE-425, TSPE-426) ; A2 = carte à retourner,
  modèle à part (`courseCard`, non évaluable, vaut pour le modèle entier) ;
- B. Continuité en un point · Méthodes : B1 à B5 (TSPE-425, TSPE-426, TSPE-437) ;
- C. Continuité en un point · Applications : C1 (TSPE-425) ;
- D. Suites et fonctions continues · Cours : D1 (TSPE-427), D2 à D4 (TSPE-432) ;
- E. Suites et fonctions continues · Applications : E1 (TSPE-432).

Formes (comme le lot bilan-chapitre de 1re spé) :
- Cours (A, D) : marqueur « question de cours » (`options.courseQuestion`) ; case choix mélangée,
  la bonne proposition écrite en premier (index 0) ; vrai/faux en `melanger: non` (Vrai = 0,
  Faux = 1) ; plusieurs réponses (`plusieurs: oui`) : indices d'origine triés, séparés par `;`.
  Un choix multiple incomplet (sans proposition fausse) est jugé « forme non optimale », pas faux
  (`statusFromChoices`) : la spec le dit.
- Méthodes (B) : choix simple de la démarche, jamais de calcul, pas de marqueur de cours.
- Applications (C, E) : une case d'écriture mathématique, trois erreurs prévues chacune (vraies
  erreurs d'élèves), spec `incorrect` qui nomme chaque message (forme réécrite).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : nœuds vérifiés dans scripts/questions (n1-continuite-fonction-par-morceaux.json pour
la continuité, n4-limite-f-de-un.json pour le point fixe) et dans la migration
20261011200000_rangements_modeles_exercices.sql (notion « Suites > Suites récurrentes »).

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues sans `$f(a)$` brut ; pas de
`{{eval:…}}` dans un bloc python (aucun ici).

Usage : python3 docs/wip/questions/series-tspe-continuite-a.py scripts/questions/tspe-series-continuite-a
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

NOEUD_CONT = 'Fonctions > Continuité > continuité en un point'
NOEUD_PF = 'Suites > Suites récurrentes > point fixe'
NOEUD_REC = 'Suites > Suites récurrentes'

LIM_N = r'\displaystyle\lim_{n\to+\infty}'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, shared=None, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_SPE'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def plusieurs(enonce, propositions, bonnes, steps, hint):
    bloc = ('\n\n```choix\nplusieurs: oui\n' + ''.join('- ' + l + '\n' for l in propositions)
            + '```')
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': ';'.join(str(b) for b in bonnes)}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'conditions': [], 'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(enonce, attendue, erreurs, steps, hint, variables, conditions=None):
    blank = {'expectedAnswer': attendue}
    if erreurs:
        blank['expectedErrors'] = erreurs
    return {'statement': enonce, 'variables': variables, 'conditions': conditions or [],
            'blanks': [blank], 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def signe(v):
    """Terme constant d'une variable du modèle, signe compris, rien s'il est nul."""
    return '{{if:' + v + '==0||{{if:' + v + '>0|+}}{{' + v + '}}}}'


def moins(v):
    """« − v » écrit proprement après un terme : rien si v est nul."""
    return '{{if:' + v + '==0||{{if:' + v + '>0|-{{' + v + '}}|+{{eval:-' + v + '}}}}}}'


def cas(gauche, cond_g, droite, cond_d):
    return (r'$$f(x)=\begin{cases}' + gauche + r' & \text{si } ' + cond_g + r'\\' + droite
            + r' & \text{si } ' + cond_d + r'\end{cases}$$')


MODELES = []

# =============================================================================================
# A. Continuité en un point · Cours
# =============================================================================================

# A1 — définition, TSPE-425
H_DEF = ('La continuité en $a$ relie deux nombres : la limite de $f$ en $a$ et l\'image de $a$.')
MODELES.append(('A1-cours-definition-continuite-en-un-point', modele(
    'Cours : définition de la continuité en un point', NOEUD_CONT, 'TSPE-425', 1,
    [choix(r'Soit $f$ une fonction définie sur un intervalle $I$ et $a$ un réel de $I$. La'
           r' fonction $f$ est continue en $a$ lorsque :',
           r'$\displaystyle\lim_{x\to a}f(x)=f(a)$',
           [r'$f(a)$ existe', r'$\displaystyle\lim_{x\to a}f(x)=0$',
            r'$\displaystyle\lim_{x\to+\infty}f(x)=f(a)$'],
           [r'Par définition, $f$ est continue en $a$ lorsque $f$ admet une limite en $a$ égale'
            r' à $f(a)$ : $\displaystyle\lim_{x\to a}f(x)=f(a)$.'], H_DEF),
     choix(r'Dire qu\'une fonction $f$ est continue sur un intervalle $I$ signifie que :',
           r'$f$ est continue en chaque réel de $I$',
           [r'$f$ est continue en au moins un réel de $I$',
            r'$f$ est définie en chaque réel de $I$', r'$f$ est croissante sur $I$'],
           [r'$f$ est continue sur $I$ lorsqu\'elle est continue en **tout** réel $a$ de $I$ :'
            r' sa courbe se trace sans lever le crayon.'],
           'Une propriété « sur un intervalle » doit être vraie en chacun de ses points.'),
     choix(r'La fonction $f$ est continue en ${{a}}$ et $f({{a}})={{b}}$. Alors'
           r' $\displaystyle\lim_{x\to {{a}}}f(x)$ est égale à :', '${{b}}$',
           ['${{a}}$', '$0$', 'on ne peut pas le savoir sans l\'expression de $f$'],
           [r'$f$ est continue en ${{a}}$, donc $\displaystyle\lim_{x\to {{a}}}f(x)=f({{a}})'
            r'={{b}}$.'], H_DEF, [var('a', '-5..5'), var('b', '-5..5')],
           ['a != b', 'a != 0', 'b != 0'])],
    specs_choix(0, 'limite égale à l\'image', ['image seule', 'limite nulle', 'limite en l\'infini'])
    + specs_choix(1, 'en chaque réel', ['un seul réel', 'définie', 'croissante'])
    + specs_choix(2, 'f(a)', ['a', 'zéro', 'on ne peut pas savoir'], {'a': 2, 'b': -3}),
    'Question de cours : lim f(x) = f(a) quand x tend vers a, continuité sur un intervalle',
    cours=True)))

# A2 — carte de la définition, TSPE-425
VERSO_DEF = [
    r'Soit $f$ une fonction définie sur un intervalle $I$ et $a$ un réel de $I$. La fonction $f$'
    r' est **continue en $a$** lorsque $f$ admet une limite en $a$ égale à $f(a)$ :'
    '\n\n'
    r'$$\lim_{x\to a}f(x)=f(a).$$'
    '\n\n'
    r'$f$ est **continue sur $I$** lorsqu\'elle est continue en tout réel de $I$ : sa courbe se'
    r' trace sans lever le crayon.']
MODELES.append(('A2-cours-carte-definition-continuite', modele(
    'Cours : énoncer la définition de la continuité en un point', NOEUD_CONT, 'TSPE-425', 1,
    [carte_v('Énonce la définition de la continuité d\'une fonction $f$ en un réel $a$.',
             VERSO_DEF, 'Pense à deux nombres à comparer : une limite et une image.'),
     carte_v('Que signifie « $f$ est continue sur l\'intervalle $I$ » ?', VERSO_DEF,
             'Commence par la continuité en un seul réel $a$ de $I$.')],
    [], 'Carte de cours : définition de la continuité en a et sur un intervalle', cours=True,
    carte=True)))

# A3 — fonction par morceaux, vrai/faux, TSPE-425
H_MORC = ('Pour une fonction définie par morceaux, compare trois nombres en $a$ : la limite à'
          ' gauche, la limite à droite et l\'image.')
MODELES.append(('A3-cours-vrai-faux-fonction-par-morceaux', modele(
    'Cours : vrai ou faux sur la continuité d\'une fonction définie par morceaux', NOEUD_CONT,
    'TSPE-425', 2,
    [vrai_faux(r'Une fonction $f$ est définie par une expression pour $x<a$ et par une autre pour'
               r' $x\geqslant a$. Elle est continue en $a$ si et seulement si sa limite à gauche'
               r' en $a$ et sa limite à droite en $a$ sont toutes les deux égales à $f(a)$.',
               True,
               [r' : $f$ admet une limite en $a$ égale à $f(a)$ exactement quand les limites à'
                r' gauche et à droite existent et valent toutes les deux $f(a)$.'], H_MORC),
     vrai_faux(r'Si la limite à gauche et la limite à droite de $f$ en $a$ sont égales, alors'
               r' $f$ est continue en $a$.', False,
               [r' : il faut aussi que cette limite commune soit égale à $f(a)$. Exemple :'
                r' $f(x)=0$ pour $x\neq0$ et $f(0)=1$ ; les deux limites en $0$ valent $0$, mais'
                r' $f(0)=1$.'], H_MORC),
     vrai_faux('La fonction $f$ définie sur $\\mathbb{R}$ par\n\n'
               + cas('x+1', 'x<1', '2x', r'x\geqslant 1')
               + '\n\nest continue en $1$.', True,
               [r' : à gauche, $x+1$ tend vers $2$ ; à droite, $2x$ tend vers $2$ ; et'
                r' $f(1)=2\times1=2$. Les trois nombres sont égaux.'], H_MORC),
     vrai_faux('La fonction $f$ définie sur $\\mathbb{R}$ par\n\n'
               + cas('x^2', 'x<1', 'x+1', r'x\geqslant 1')
               + '\n\nest continue en $1$.', False,
               [r' : à gauche, $x^2$ tend vers $1$, alors que $f(1)=1+1=2$. La courbe fait un'
                r' saut en $1$.'], H_MORC)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Question de cours : limites à gauche, à droite et image pour une fonction par morceaux',
    cours=True)))

# A4 — dérivable implique continue, réciproque fausse, TSPE-426
H_RECIP = ('Dérivable en $a$ entraîne continue en $a$. Pour la réciproque, cherche une courbe'
           ' sans saut mais avec une pointe, ou une tangente verticale, en $0$.')
MODELES.append(('A4-cours-derivable-implique-continue', modele(
    'Cours : dérivable implique continue, la réciproque est fausse', NOEUD_CONT, 'TSPE-426', 2,
    [choix(r'Toute fonction dérivable en $a$ est continue en $a$, mais la réciproque est fausse.'
           r' Laquelle de ces fonctions est continue en $0$ sans être dérivable en $0$ ?',
           r'$x\mapsto|x|$',
           [r'$x\mapsto x^2$', r'$x\mapsto\mathrm{e}^x$', r'$x\mapsto\dfrac{1}{x}$'],
           [r'$x\mapsto|x|$ est continue en $0$ (sa courbe ne fait pas de saut), mais'
            r' $\dfrac{|h|}{h}$ vaut $-1$ pour $h<0$ et $1$ pour $h>0$ : le taux'
            r' d\'accroissement n\'a pas de limite en $0$. La courbe a un point anguleux.',
            r'$x\mapsto x^2$ et $x\mapsto\mathrm{e}^x$ sont dérivables en $0$ ;'
            r' $x\mapsto\dfrac{1}{x}$ n\'est pas définie en $0$.'], H_RECIP),
     choix(r'Laquelle de ces fonctions, définies sur $[0\,;+\infty[$, est continue en $0$ sans'
           r' être dérivable en $0$ ?', r'$x\mapsto\sqrt{x}$',
           [r'$x\mapsto x^3$', r'$x\mapsto 2x+1$', r'$x\mapsto x^2-x$'],
           [r'$x\mapsto\sqrt{x}$ est continue en $0$, mais pour $h>0$,'
            r' $\dfrac{\sqrt{h}-\sqrt{0}}{h}=\dfrac{1}{\sqrt{h}}$ tend vers $+\infty$ : la'
            r' courbe a une tangente verticale en $0$.',
            'Les trois autres fonctions sont des polynômes, dérivables en $0$.'], H_RECIP),
     choix('Laquelle de ces affirmations est vraie ?',
           r'Toute fonction dérivable en $a$ est continue en $a$.',
           [r'Toute fonction continue en $a$ est dérivable en $a$.',
            r'Une fonction continue en $a$ n\'est jamais dérivable en $a$.',
            r'Être continue en $a$ et être dérivable en $a$, c\'est la même chose.'],
           [r'Dérivable en $a$ entraîne continue en $a$ ; la réciproque est fausse :'
            r' $x\mapsto|x|$ est continue en $0$ sans y être dérivable.'],
           'Pense à la fonction valeur absolue en $0$.')],
    specs_choix(0, 'valeur absolue', ['carré', 'exponentielle', 'inverse'])
    + specs_choix(1, 'racine carrée', ['cube', 'affine', 'second degré'])
    + specs_choix(2, 'dérivable ⇒ continue', ['réciproque', 'jamais', 'équivalence']),
    'Question de cours : dérivable en a entraîne continue en a, contre-exemples |x| et √x en 0',
    cours=True)))

# A5 — fonctions usuelles continues sur ℝ, TSPE-425
H_USU = ('Pour chaque fonction, demande-toi d\'abord si elle est définie en tout réel, puis si sa'
         ' courbe se trace sans lever le crayon.')
MODELES.append(('A5-cours-fonctions-usuelles-continues', modele(
    'Cours : fonctions usuelles continues sur ℝ', NOEUD_CONT, 'TSPE-425', 1,
    [plusieurs(r'Coche chaque fonction qui est continue sur $\mathbb{R}$.',
               [r'$x\mapsto x^3-2x+1$', r'$x\mapsto\mathrm{e}^x$', r'$x\mapsto|x|$',
                r'$x\mapsto\dfrac{1}{x}$', r'$x\mapsto\sqrt{x}$'],
               [0, 1, 2],
               [r'Les polynômes, la fonction exponentielle et la valeur absolue sont continues sur'
                r' $\mathbb{R}$.',
                r'$x\mapsto\dfrac{1}{x}$ n\'est pas définie en $0$ et $x\mapsto\sqrt{x}$ ne l\'est'
                r' pas pour $x<0$ : elles ne sont pas continues sur $\mathbb{R}$ (elles le sont sur'
                r' leur ensemble de définition).'], H_USU),
     plusieurs(r'Coche chaque fonction qui est continue sur $\mathbb{R}$.',
               [r'$x\mapsto\dfrac{1}{x^2+1}$', r'$x\mapsto\dfrac{1}{x-2}$',
                r'$x\mapsto\mathrm{e}^{-x}$', r'$x\mapsto\sqrt{x-1}$', r'$x\mapsto|x-3|$'],
               [0, 2, 4],
               [r'$x^2+1$ ne s\'annule jamais : $x\mapsto\dfrac{1}{x^2+1}$ est continue sur'
                r' $\mathbb{R}$, comme $x\mapsto\mathrm{e}^{-x}$ et $x\mapsto|x-3|$.',
                r'$x\mapsto\dfrac{1}{x-2}$ n\'est pas définie en $2$, et $x\mapsto\sqrt{x-1}$'
                r' ne l\'est pas pour $x<1$.'], H_USU)],
    [spec('les trois continues', 0, '0;1;2', 'correct'),
     spec('Erreur : inverse cochée', 0, '0;1;2;3', 'incorrect'),
     spec('Erreur : racine carrée cochée', 0, '0;1;2;4', 'incorrect'),
     spec('Erreur : valeur absolue oubliée, inverse cochée', 0, '0;1;3', 'incorrect'),
     spec('Incomplet : valeur absolue oubliée', 0, '0;1', 'unoptimal_form'),
     spec('les trois continues', 1, '0;2;4', 'correct'),
     spec('Erreur : 1/(x − 2) cochée', 1, '0;1;2;4', 'incorrect'),
     spec('Erreur : √(x − 1) cochée', 1, '0;2;3;4', 'incorrect'),
     spec('Erreur : tout coché', 1, '0;1;2;3;4', 'incorrect'),
     spec('Incomplet : quotient oublié', 1, '2;4', 'unoptimal_form')],
    'Question de cours : reconnaître les fonctions usuelles continues sur ℝ', cours=True)))

# =============================================================================================
# B. Continuité en un point · Méthodes
# =============================================================================================

# B1 — fonction par morceaux : que calculer ?, TSPE-425
H_B1 = ('Une fonction est continue en $a$ quand sa limite en $a$ existe et vaut $f(a)$ : de'
        ' chaque côté de $a$, utilise l\'expression qui y est valable.')
MODELES.append(('B1-methode-continuite-fonction-par-morceaux', modele(
    'Méthode : étudier la continuité d\'une fonction par morceaux', NOEUD_CONT, 'TSPE-425', 2,
    [choix('La fonction $f$ est définie par une expression pour $x<a$ et par une autre pour'
           r' $x\geqslant a$. Sans faire de calcul : pour savoir si $f$ est continue en $a$, que'
           ' faut-il faire ?',
           r'calculer la limite à gauche en $a$, la limite à droite en $a$ et $f(a)$, puis'
           ' vérifier qu\'elles sont égales',
           [r'calculer seulement $f(a)$', r'calculer le nombre dérivé de $f$ en $a$',
            r'calculer la limite de $f$ en $+\infty$'],
           [r'$f$ est continue en $a$ lorsque $\displaystyle\lim_{x\to a}f(x)=f(a)$. Pour une'
            ' fonction par morceaux, on calcule la limite de chaque côté avec la bonne'
            r' expression, et on compare à $f(a)$.'], H_B1),
     choix('Soit $f$ la fonction définie sur $\\mathbb{R}$ par\n\n'
           + cas('x^2+{{q}}', 'x<{{a}}', '{{p}}x' + signe('r'), r'x\geqslant {{a}}')
           + '\n\nSans faire de calcul : quels nombres faut-il comparer pour savoir si $f$ est'
           ' continue en ${{a}}$ ?',
           r'${{a}}^2+{{q}}$ (limite à gauche) et ${{p}}\times{{a}}' + signe('r')
           + r'$ (limite à droite, égale à $f({{a}})$)',
           [r'$f({{a}})$ seulement',
            r'$f({{eval:a-1}})$ et $f({{eval:a+1}})$',
            r'les dérivées des deux expressions en ${{a}}$'],
           [r'Les deux expressions sont des polynômes, donc continues : la limite à gauche en'
            r' ${{a}}$ est ${{a}}^2+{{q}}$, la limite à droite est ${{p}}\times{{a}}' + signe('r')
            + r'$, qui est aussi $f({{a}})$.',
            r'$f$ est continue en ${{a}}$ si ces deux nombres sont égaux.'], H_B1,
           [var('a', '1..3'), var('q', '1..5'), var('p', '2..4'), var('r', '-5..5')])],
    specs_choix(0, 'les trois nombres', ['image seule', 'nombre dérivé', 'limite en l\'infini'])
    + specs_choix(1, 'valeurs des deux expressions en a', ['image en 0', 'images voisines',
                                                           'dérivées'],
                  {'a': 2, 'q': 1, 'p': 3, 'r': -1}),
    'Choisir la démarche sans calculer : limite à gauche, limite à droite et image en a',
    delay=60)))

# B2 — paramètre : quelle égalité écrire ?, TSPE-425
H_B2 = ('La fonction est continue en ce réel quand les deux expressions y donnent la même'
        ' valeur : écris cette égalité, l\'inconnue est le paramètre.')
MODELES.append(('B2-methode-parametre-continuite', modele(
    'Méthode : trouver le paramètre qui rend une fonction continue', NOEUD_CONT, 'TSPE-425', 2,
    [choix('Soit $m$ un réel et $f$ la fonction définie sur $\\mathbb{R}$ par\n\n'
           + cas('x^2+m', r'x\leqslant {{a}}', '{{p}}x+{{q}}', 'x>{{a}}')
           + '\n\nSans faire de calcul : pour trouver la valeur de $m$ qui rend $f$ continue en'
           ' ${{a}}$, quelle égalité faut-il écrire ?',
           r'${{a}}^2+m={{p}}\times{{a}}+{{q}}$',
           [r'$x^2+m={{p}}x+{{q}}$ pour tout réel $x$', r'$m={{p}}\times{{a}}+{{q}}$',
            r'$2\times{{a}}={{p}}$'],
           [r'$f({{a}})={{a}}^2+m$ et la limite à droite en ${{a}}$ est'
            r' ${{p}}\times{{a}}+{{q}}$ : $f$ est continue en ${{a}}$ quand'
            r' ${{a}}^2+m={{p}}\times{{a}}+{{q}}$, une équation d\'inconnue $m$.',
            r'L\'égalité des dérivées, $2\times{{a}}={{p}}$, servirait à la dérivabilité, pas à'
            ' la continuité.'], H_B2,
           [var('a', '1..3'), var('p', '2..5'), var('q', '1..6')]),
     choix('Soit $m$ un réel et $f$ la fonction définie sur $\\mathbb{R}$ par\n\n'
           + cas(r'\mathrm{e}^x+m', 'x<0', 'x^2+{{q}}', r'x\geqslant 0')
           + '\n\nSans faire de calcul : pour trouver la valeur de $m$ qui rend $f$ continue en'
           ' $0$, quelle égalité faut-il écrire ?',
           r'$\mathrm{e}^0+m=0^2+{{q}}$',
           [r'$m={{q}}$', r'$\mathrm{e}^x+m=x^2+{{q}}$ pour tout réel $x$',
            r'$\mathrm{e}^0+m=0$'],
           [r'À gauche, $\mathrm{e}^x+m$ tend vers $\mathrm{e}^0+m$ ; et $f(0)=0^2+{{q}}$.'
            r' $f$ est continue en $0$ quand $\mathrm{e}^0+m=0^2+{{q}}$.'], H_B2,
           [var('q', '2..6')])],
    specs_choix(0, 'égalité en a', ['pour tout x', 'carré oublié', 'dérivées'],
                {'a': 2, 'p': 3, 'q': 1})
    + specs_choix(1, 'égalité en 0', ['exponentielle oubliée', 'pour tout x', 'image oubliée'],
                  {'q': 4}),
    'Choisir la démarche sans calculer : l\'égalité en a qui donne le paramètre', delay=60)))

# B3 — sur une courbe : saut ou point anguleux ?, TSPE-425
FENETRE = 'x: -3 ; 4\ny: -3 ; 5\ngrille: 1 ; 1\n'
COURBE_SAUT = ('\n\n```courbe\n' + FENETRE
               + 'f(x) = x+1 sur [-3 ; 1]   bleu   nom=C_f\ng(x) = x-1 sur ]1 ; 4]   bleu\n'
               'taille: moyenne\ndescription: Courbe de f en deux morceaux : une droite qui'
               ' monte jusqu\'au point (1 ; 2), puis une autre droite qui repart du point'
               ' (1 ; 0), non compris.\n```\n\n')
COURBE_ANGLE = ('\n\n```courbe\n' + FENETRE
                + 'f(x) = 3-abs(x-1) sur [-2 ; 4]   bleu   nom=C_f\ntaille: moyenne\n'
                'description: Courbe de f en forme de toit : elle monte jusqu\'au point (1 ; 3)'
                ' puis redescend, avec une pointe en ce point.\n```\n\n')
COURBE_LISSE = ('\n\n```courbe\n' + FENETRE
                + 'f(x) = 3-0.5*(x-1)^2 sur [-2 ; 4]   bleu   nom=C_f\ntaille: moyenne\n'
                'description: Courbe de f en forme de parabole tournée vers le bas, de sommet'
                ' (1 ; 3).\n```\n\n')
CONSTATS = [r'$f$ n\'est pas continue en $1$',
            r'$f$ est continue en $1$ mais pas dérivable en $1$',
            r'$f$ est continue et dérivable en $1$',
            r'$f$ est dérivable en $1$ mais pas continue en $1$']
H_B3 = ('Regarde d\'abord si la courbe se trace sans lever le crayon en $1$, puis si elle y a une'
        ' tangente (pas de pointe).')
Q_B3 = 'La courbe de la fonction $f$ est tracée ci-dessous.'


def b3(courbe, k, steps):
    return choix(Q_B3 + courbe + 'Que peut-on dire de $f$ en $1$ ?', CONSTATS[k],
                 [c for j, c in enumerate(CONSTATS) if j != k], steps, H_B3)


MODELES.append(('B3-methode-saut-ou-point-anguleux', modele(
    'Méthode : saut ou point anguleux sur une courbe ?', NOEUD_CONT, 'TSPE-425', 2,
    [b3(COURBE_SAUT, 0,
        [r'La courbe fait un **saut** en $1$ : il faut lever le crayon. $f$ n\'est pas continue'
         r' en $1$, donc pas dérivable non plus.']),
     b3(COURBE_ANGLE, 1,
        [r'La courbe se trace sans lever le crayon : $f$ est continue en $1$.',
         r'Elle a une **pointe** (point anguleux) en $1$ : deux demi-tangentes différentes, pas'
         r' de tangente. $f$ n\'est pas dérivable en $1$.']),
     b3(COURBE_LISSE, 2,
        [r'La courbe se trace sans lever le crayon et sans pointe : elle a une tangente'
         r' (horizontale) en $1$. $f$ est continue et dérivable en $1$.'])],
    specs_choix(0, 'saut', ['continue', 'dérivable', 'dérivable sans être continue'])
    + specs_choix(1, 'point anguleux', ['pas continue', 'dérivable',
                                        'dérivable sans être continue'])
    + specs_choix(2, 'lisse', ['pas continue', 'continue non dérivable',
                               'dérivable sans être continue']),
    'Lire sur une courbe : saut (non continue), point anguleux (continue, non dérivable)',
    delay=60)))

# B4 — montrer que f n'est pas dérivable en a, TSPE-426
H_B4 = ('Dérivable en $a$ veut dire : le taux d\'accroissement en $a$ a une limite finie quand'
        ' $h$ tend vers $0$.')
MODELES.append(('B4-methode-montrer-non-derivable', modele(
    'Méthode : montrer qu\'une fonction n\'est pas dérivable en a', NOEUD_CONT, 'TSPE-426', 2,
    [choix(r'Sans faire de calcul : pour montrer qu\'une fonction $f$, continue en $a$, n\'est'
           r' pas dérivable en $a$, quelle limite faut-il étudier ?',
           r'la limite de $\dfrac{f(a+h)-f(a)}{h}$ quand $h$ tend vers $0$, pour montrer'
           ' qu\'elle n\'existe pas ou qu\'elle est infinie',
           [r'la limite de $f(x)$ quand $x$ tend vers $a$',
            r'la limite de $\dfrac{f(a+h)-f(a)}{h}$ quand $h$ tend vers $+\infty$',
            r'la limite de $f(x)$ quand $x$ tend vers $+\infty$'],
           [r'$f$ est dérivable en $a$ lorsque le taux d\'accroissement'
            r' $\dfrac{f(a+h)-f(a)}{h}$ a une limite finie quand $h$ tend vers $0$. On montre'
            ' que ce n\'est pas le cas.',
            r'La limite de $f(x)$ en $a$ ne renseigne que sur la continuité.'], H_B4),
     choix(r'On veut montrer que $x\mapsto\sqrt{x}$ n\'est pas dérivable en $0$. Sans faire de'
           ' calcul : quelle limite faut-il étudier ?',
           r'la limite de $\dfrac{\sqrt{h}}{h}$ quand $h$ tend vers $0$, avec $h>0$',
           [r'la limite de $\sqrt{x}$ quand $x$ tend vers $0$',
            r'la valeur de $\sqrt{0}$',
            r'la limite de $\dfrac{\sqrt{h}}{h}$ quand $h$ tend vers $+\infty$'],
           [r'Le taux d\'accroissement en $0$ est $\dfrac{\sqrt{0+h}-\sqrt{0}}{h}'
            r'=\dfrac{\sqrt{h}}{h}$ ; on étudie sa limite quand $h$ tend vers $0$ ($h>0$).'],
           H_B4),
     choix(r'On veut montrer que $x\mapsto|x|$ n\'est pas dérivable en $0$. On étudie'
           r' $\dfrac{|h|}{h}$ quand $h$ tend vers $0$. Sans faire de calcul : que faut-il'
           ' montrer ?',
           r'que ses limites à gauche et à droite de $0$ sont différentes',
           [r'que sa limite en $0$ est nulle',
            r'que $x\mapsto|x|$ n\'est pas continue en $0$',
            r'que $\dfrac{|h|}{h}$ n\'est pas défini pour $h=0$'],
           [r'Pour $h<0$, $\dfrac{|h|}{h}$ vaut $-1$ ; pour $h>0$, il vaut $1$. Les deux'
            r' limites diffèrent : le taux d\'accroissement n\'a pas de limite en $0$.',
            r'Le taux d\'accroissement n\'est jamais défini pour $h=0$ : ce n\'est pas une'
            ' raison.'], H_B4)],
    specs_choix(0, 'taux d\'accroissement en 0', ['limite de f', 'h vers l\'infini',
                                                  'f en l\'infini'])
    + specs_choix(1, 'taux en 0 à droite', ['limite de f', 'image', 'h vers l\'infini'])
    + specs_choix(2, 'limites à gauche et à droite', ['limite nulle', 'non continue',
                                                      'non défini en 0']),
    'Choisir la démarche sans calculer : le taux d\'accroissement pour la non-dérivabilité',
    delay=60)))

# B5 — prolonger par continuité, TSPE-437
H_B5 = ('Prolonger par continuité, c\'est donner à $f(a)$ la seule valeur qui rend $f$ continue'
        ' en $a$ : pense à la définition de la continuité.')
MODELES.append(('B5-methode-prolonger-par-continuite', modele(
    'Méthode : prolonger une fonction par continuité', NOEUD_CONT, 'TSPE-437', 2,
    [choix(r'La fonction $f$ est définie sur $\mathbb{R}\setminus\{a\}$ et admet une limite finie'
           r' $\ell$ en $a$. Sans faire de calcul : comment prolonger $f$ par continuité en $a$ ?',
           r'on pose $f(a)=\ell$, la limite de $f$ en $a$',
           [r'on pose $f(a)=0$', r'on remplace $x$ par $a$ dans l\'expression de $f$',
            r'c\'est impossible, puisque $f$ n\'est pas définie en $a$'],
           [r'Avec $f(a)=\ell$, on a $\displaystyle\lim_{x\to a}f(x)=f(a)$ : la fonction'
            r' prolongée est continue en $a$.'], H_B5),
     choix(r'La fonction $f$ est définie sur $\mathbb{R}\setminus\{ {{k}} \}$ par'
           r' $f(x)=\dfrac{x^2-{{eval:k*k}}}{x-{{k}}}$. Sans faire de calcul : comment la'
           r' prolonger par continuité en ${{k}}$ ?',
           r'simplifier par $x-{{k}}$, calculer la limite de $f$ en ${{k}}$, et prendre cette'
           r' limite comme valeur en ${{k}}$',
           [r'poser $f({{k}})=0$, car le numérateur s\'annule en ${{k}}$',
            r'remplacer $x$ par ${{k}}$ dans l\'expression de $f$',
            r'c\'est impossible, car le dénominateur s\'annule en ${{k}}$'],
           [r'Pour $x\neq{{k}}$, $x^2-{{eval:k*k}}=(x-{{k}})(x+{{k}})$ : $f(x)=x+{{k}}$, qui a'
            r' une limite finie en ${{k}}$.',
            r'On prolonge $f$ en lui donnant cette limite comme valeur en ${{k}}$.'], H_B5,
           [var('k', '2..6')]),
     choix(r'La fonction $f$ est définie sur $\mathbb{R}\setminus\{0\}$ par'
           r' $f(x)=\dfrac{\mathrm{e}^x-1}{x}$. Sans faire de calcul : quelle valeur donner à'
           r' $f(0)$ pour la prolonger par continuité en $0$ ?',
           r'la limite de $f$ en $0$, qui est le nombre dérivé de $x\mapsto\mathrm{e}^x$ en $0$',
           [r'$0$, car le numérateur s\'annule en $0$', r'$\mathrm{e}^0$, en remplaçant $x$'
            r' par $0$ au numérateur seulement',
            r'aucune : $f$ n\'est pas définie en $0$'],
           [r'$\dfrac{\mathrm{e}^x-1}{x}=\dfrac{\mathrm{e}^{0+x}-\mathrm{e}^0}{x}$ est le taux'
            r' d\'accroissement de $x\mapsto\mathrm{e}^x$ en $0$ : sa limite en $0$ est le'
            ' nombre dérivé, que l\'on prend comme valeur de $f(0)$.'], H_B5)],
    specs_choix(0, 'f(a) = limite', ['zéro', 'remplacer x', 'impossible'])
    + specs_choix(1, 'simplifier puis limite', ['zéro', 'remplacer x', 'impossible'], {'k': 3})
    + specs_choix(2, 'nombre dérivé', ['zéro', 'e⁰', 'aucune']),
    'Choisir la démarche sans calculer : f(a) = limite de f en a pour prolonger par continuité',
    delay=60)))

# =============================================================================================
# C. Continuité en un point · Applications
# =============================================================================================

# C1 — paramètre qui rend f continue, TSPE-425
H_C1 = ('Écris que les deux expressions donnent la même valeur au réel où la définition change,'
        ' puis résous l\'équation d\'inconnue $a$.')
M_DIV = 'Tu as trouvé le produit de $a$ par ${{c}}$ : il reste à diviser par ${{c}}$.'
M_PENTE = ('Continue ne veut pas dire même coefficient directeur : écris que les deux expressions'
           ' prennent la même valeur en ${{c}}$.')
M_SIGNE = 'Vérifie les signes quand tu isoles le terme en $a$.'
M_CARRE = 'N\'oublie pas le terme $x^2$ : il vaut ${{eval:c*c}}$ en ${{c}}$.'
M_CONST = 'N\'oublie pas le terme constant de la première expression.'
M_PENTE_E = ('Continue ne veut pas dire même pente : écris que les deux expressions prennent la'
             ' même valeur en ${{c}}$.')
QUESTION_C1 = '\n\nDétermine la valeur de $a$ pour laquelle $f$ est continue en ${{c}}$.\n\n$a=?$'
ENONCE_C1 = 'Soit $a$ un réel et $f$ la fonction définie sur $\\mathbb{R}$ par\n\n'
MODELES.append(('C1-application-parametre-continuite', modele(
    'Trouver le paramètre qui rend une fonction par morceaux continue', NOEUD_CONT, 'TSPE-425',
    2,
    [case(ENONCE_C1 + cas('ax' + signe('q'), 'x<{{c}}', '{{p}}x' + signe('r'),
                          r'x\geqslant {{c}}') + QUESTION_C1,
          '{{s}}',
          [erreur('{{eval:s*c}}', M_DIV, 'Division par c oubliée'),
           erreur('{{p}}', M_PENTE, 'Même coefficient directeur'),
           erreur('{{eval:s+2*q/c}}', M_SIGNE, 'Erreur de signe sur la constante')],
          [r'À gauche, $ax' + signe('q') + r'$ tend vers ${{c}}a' + signe('q')
           + r'$ ; et $f({{c}})={{p}}\times{{c;()}}' + signe('r') + '={{eval:p*c+r}}$.',
           r'$f$ est continue en ${{c}}$ si ${{c}}a' + signe('q') + r'={{eval:p*c+r}}$, soit'
           r' ${{c}}a={{eval:s*c}}$, donc $a=\textcolor{{{color:primary.0}}}{ {{s}} }$.'],
          H_C1,
          [var('s', '1..5;±'), var('c', '2..3;±'), var('p', '2..4;±'), var('q', '1..5;±'),
           var('r', '{{eval:s*c+q-p*c}}')],
          ['s != p', 's*c != p', 's*c*c != s*c+2*q', 'p*c != s*c+2*q']),
     case(ENONCE_C1 + cas('x^2+ax', r'x\leqslant {{c}}', '{{p}}x' + signe('r'), 'x>{{c}}')
          + QUESTION_C1,
          '{{s}}',
          [erreur('{{eval:s+c}}', M_CARRE, 'Carré oublié'),
           erreur('{{eval:s*c}}', M_DIV, 'Division par c oubliée'),
           erreur('{{eval:s+2*c}}', M_SIGNE, 'Erreur de signe sur le carré')],
          [r'$f({{c}})={{c;()}}^2' + '{{if:c>0|+}}' + r'{{c}}a={{eval:c*c}}' + '{{if:c>0|+}}'
           + r'{{c}}a$.',
           r'À droite, ${{p}}x' + signe('r') + r'$ tend vers ${{p}}\times{{c;()}}' + signe('r')
           + '={{eval:p*c+r}}$.',
           r'$f$ est continue en ${{c}}$ si ${{eval:c*c}}' + '{{if:c>0|+}}' + r'{{c}}a'
           r'={{eval:p*c+r}}$, soit ${{c}}a={{eval:s*c}}$, donc'
           r' $a=\textcolor{{{color:primary.0}}}{ {{s}} }$.'],
          H_C1,
          [var('s', '1..5;±'), var('c', '2..3;±'), var('p', '2..4;±'),
           var('r', '{{eval:s*c+c*c-p*c}}')],
          ['s*c != s+c', 's*c != s+2*c']),
     case(ENONCE_C1 + cas(r'a\,\mathrm{e}^{x' + moins('c') + '}' + signe('q'), 'x<{{c}}',
                          '{{p}}x' + signe('r'), r'x\geqslant {{c}}') + QUESTION_C1,
          '{{s}}',
          [erreur('{{eval:s+q}}', M_CONST, 'Constante oubliée'),
           erreur('{{eval:s+2*q}}', M_SIGNE, 'Erreur de signe sur la constante'),
           erreur('{{p}}', M_PENTE_E, 'Même pente')],
          [r'À gauche, $x\mapsto a\,\mathrm{e}^{x' + moins('c') + '}' + signe('q') + r'$ est continue :'
           r' elle tend vers $a\,\mathrm{e}^{0}' + signe('q') + '=a' + signe('q') + '$.',
           r'$f({{c}})={{p}}\times{{c;()}}' + signe('r') + '={{eval:p*c+r}}$.',
           r'$f$ est continue en ${{c}}$ si $a' + signe('q') + r'={{eval:p*c+r}}$, donc'
           r' $a=\textcolor{{{color:primary.0}}}{ {{s}} }$.'],
          'Que vaut $\\mathrm{e}^{x' + moins('c') + '}$ quand $x$ vaut ${{c}}$ ? Écris ensuite que les deux'
          ' expressions donnent la même valeur en ${{c}}$.',
          [var('s', '1..5;±'), var('c', '-2..2'), var('p', '2..4;±'), var('q', '1..5;±'),
           var('r', '{{eval:s+q-p*c}}')],
          ['p != s', 'p != s+q', 'p != s+2*q'])],
    [spec('v0 : a = 2', 0, '2', 'correct', {'s': 2, 'c': 3, 'p': -2, 'q': 4, 'r': 16}),
     spec('v0 : 6/3, fraction non simplifiée', 0, '\\frac{6}{3}', 'unoptimal_form',
          {'s': 2, 'c': 3, 'p': -2, 'q': 4, 'r': 16}, violations=['reducedFractions']),
     spec('Erreur : division oubliée', 0, '6', 'incorrect',
          {'s': 2, 'c': 3, 'p': -2, 'q': 4, 'r': 16},
          'Tu as trouvé le produit de $a$ par $3$ : il reste à diviser par $3$.'),
     spec('Erreur : même coefficient directeur', 0, '-2', 'incorrect',
          {'s': 2, 'c': 3, 'p': -2, 'q': 4, 'r': 16},
          'Continue ne veut pas dire même coefficient directeur : écris que les deux'
          ' expressions prennent la même valeur en $3$.'),
     spec('Erreur : signe de la constante', 0, '\\frac{14}{3}', 'incorrect',
          {'s': 2, 'c': 3, 'p': -2, 'q': 4, 'r': 16}, M_SIGNE),
     spec('v0 : c négatif, a = −3', 0, '-3', 'correct',
          {'s': -3, 'c': -2, 'p': 2, 'q': -1, 'r': 9}),
     spec('v1 : a = 3', 1, '3', 'correct', {'s': 3, 'c': 2, 'p': 4, 'r': 2}),
     spec('Erreur : carré oublié', 1, '5', 'incorrect', {'s': 3, 'c': 2, 'p': 4, 'r': 2},
          'N\'oublie pas le terme $x^2$ : il vaut $4$ en $2$.'),
     spec('Erreur : division oubliée', 1, '6', 'incorrect', {'s': 3, 'c': 2, 'p': 4, 'r': 2},
          'Tu as trouvé le produit de $a$ par $2$ : il reste à diviser par $2$.'),
     spec('Erreur : signe du carré', 1, '7', 'incorrect', {'s': 3, 'c': 2, 'p': 4, 'r': 2},
          M_SIGNE),
     spec('v1 : c négatif, a = 1', 1, '1', 'correct', {'s': 1, 'c': -3, 'p': 2, 'r': 12}),
     spec('v2 : a = 3', 2, '3', 'correct', {'s': 3, 'c': 1, 'p': 2, 'q': -2, 'r': -1}),
     spec('v2 : 3,0, zéro inutile', 2, '3{,}0', 'unoptimal_form',
          {'s': 3, 'c': 1, 'p': 2, 'q': -2, 'r': -1}, violations=['zeros']),
     spec('Erreur : constante oubliée', 2, '1', 'incorrect',
          {'s': 3, 'c': 1, 'p': 2, 'q': -2, 'r': -1}, M_CONST),
     spec('Erreur : signe de la constante', 2, '-1', 'incorrect',
          {'s': 3, 'c': 1, 'p': 2, 'q': -2, 'r': -1}, M_SIGNE),
     spec('Erreur : même pente', 2, '2', 'incorrect',
          {'s': 3, 'c': 1, 'p': 2, 'q': -2, 'r': -1},
          'Continue ne veut pas dire même pente : écris que les deux expressions prennent la'
          ' même valeur en $1$.')],
    'Valeur du paramètre a qui rend continue une fonction par morceaux (affine, second degré,'
    ' exponentielle)', shared={'cleanCoefficients': True}, delay=90)))

# =============================================================================================
# D. Suites et fonctions continues · Cours
# =============================================================================================

# D1 — f(uₙ) → f(ℓ), TSPE-427
H_D1 = ('Une fonction continue en $\\ell$ « transporte » les limites : si $u_n$ s\'approche de'
        ' $\\ell$, $f(u_n)$ s\'approche de $f(\\ell)$.')
MODELES.append(('D1-cours-image-d-une-suite-convergente', modele(
    'Cours : image d\'une suite convergente par une fonction continue', NOEUD_PF, 'TSPE-427', 2,
    [choix(r'La suite $(u_n)$ converge vers un réel $\ell$ et la fonction $f$ est continue en'
           r' $\ell$. Alors :',
           r'$' + LIM_N + r'f(u_n)=f(\ell)$',
           [r'$' + LIM_N + r'f(u_n)=\ell$', r'$' + LIM_N + r'f(u_n)=f(u_0)$',
            r'la suite $\big(f(u_n)\big)$ n\'a pas forcément de limite'],
           [r'C\'est le théorème : si $u_n$ tend vers $\ell$ et si $f$ est continue en $\ell$,'
            r' alors $f(u_n)$ tend vers $f(\ell)$.'], H_D1),
     choix(r'La suite $(u_n)$ est définie pour tout entier naturel $n$ par'
           r' $u_n={{k}}+\dfrac{1}{n+1}$. Alors $' + LIM_N + r'\mathrm{e}^{u_n}$ est égale à :',
           r'$\mathrm{e}^{ {{k}} }$',
           [r'${{k}}$', r'$+\infty$', r'$\mathrm{e}^{ {{eval:k+1}} }$'],
           [r'$\dfrac{1}{n+1}$ tend vers $0$, donc $u_n$ tend vers ${{k}}$.',
            r'La fonction exponentielle est continue en ${{k}}$, donc $\mathrm{e}^{u_n}$ tend'
            r' vers $\mathrm{e}^{ {{k}} }$.'], H_D1, [var('k', '2..6')]),
     choix(r'La suite $(u_n)$ converge vers $\ell$. Pour affirmer que $f(u_n)$ tend vers'
           r' $f(\ell)$, il faut que :',
           r'$f$ soit continue en $\ell$',
           [r'$f$ soit croissante', r'la suite $(u_n)$ soit croissante', r'$f(\ell)=\ell$'],
           [r'L\'hypothèse du théorème est la continuité de $f$ en $\ell$ : sans elle, $f(u_n)$'
            r' peut tendre vers autre chose que $f(\ell)$, ou ne pas avoir de limite.'],
           'Quelle propriété de $f$ fait le lien entre une limite et une image ?')],
    specs_choix(0, 'f(ℓ)', ['ℓ', 'f(u₀)', 'pas de limite'])
    + specs_choix(1, 'e^k', ['k', '+∞', 'e^(k+1)'], {'k': 3})
    + specs_choix(2, 'continue en ℓ', ['croissante', 'suite croissante', 'point fixe']),
    'Question de cours : si uₙ → ℓ et f continue en ℓ, alors f(uₙ) → f(ℓ)', cours=True)))

# D2 — la limite vérifie ℓ = f(ℓ), TSPE-432
H_D2 = ('Passe à la limite des deux côtés de $u_{n+1}=f(u_n)$ : $u_{n+1}$ et $u_n$ ont la même'
        ' limite.')
MODELES.append(('D2-cours-limite-point-fixe', modele(
    'Cours : la limite d\'une suite récurrente vérifie ℓ = f(ℓ)', NOEUD_REC, 'TSPE-432', 2,
    [choix(r'La suite $(u_n)$ est définie par $u_{n+1}=f(u_n)$, où $f$ est continue sur un'
           r' intervalle $I$ qui contient tous les termes $u_n$. Si $(u_n)$ converge vers un réel'
           r' $\ell$ de $I$, alors :', r'$f(\ell)=\ell$',
           [r'$f(\ell)=0$', r'$\ell=u_0$', r'$f(\ell)=u_0$'],
           [r'$u_{n+1}$ tend vers $\ell$ ; et comme $f$ est continue en $\ell$, $f(u_n)$ tend'
            r' vers $f(\ell)$. Par unicité de la limite, $f(\ell)=\ell$.'], H_D2),
     choix(r'La suite $(u_n)$ est définie par $u_0={{u}}$ et $u_{n+1}=0{,}5u_n+{{b}}$. On admet'
           r' qu\'elle converge vers un réel $\ell$. La fonction $x\mapsto0{,}5x+{{b}}$ est'
           r' continue sur $\mathbb{R}$. Quelle équation vérifie $\ell$ ?',
           r'$\ell=0{,}5\ell+{{b}}$',
           [r'$0{,}5\ell+{{b}}=0$', r'$\ell=0{,}5\times{{u}}+{{b}}$', r'$\ell={{b}}$'],
           [r'On passe à la limite dans $u_{n+1}=0{,}5u_n+{{b}}$ : $u_{n+1}$ tend vers $\ell$,'
            r' et $0{,}5u_n+{{b}}$ tend vers $0{,}5\ell+{{b}}$. Donc $\ell=0{,}5\ell+{{b}}$.'],
           H_D2, [var('u', '1..9'), var('b', '1..9')], ['u != b'])],
    specs_choix(0, 'f(ℓ) = ℓ', ['f(ℓ) = 0', 'ℓ = u₀', 'f(ℓ) = u₀'])
    + specs_choix(1, 'ℓ = 0,5ℓ + b', ['= 0', 'u₁', 'ℓ = b'], {'u': 2, 'b': 3}),
    'Question de cours : uₙ₊₁ = f(uₙ) convergente et f continue, la limite vérifie ℓ = f(ℓ)',
    cours=True)))

# D3 — vrai/faux sur le point fixe, TSPE-432
H_D3 = ('Le théorème part d\'une suite qui converge et d\'une fonction continue ; il ne dit pas'
        ' qu\'une solution de $f(x)=x$ est forcément une limite.')
MODELES.append(('D3-cours-vrai-faux-point-fixe', modele(
    'Cours : vrai ou faux sur la limite d\'une suite récurrente', NOEUD_REC, 'TSPE-432', 3,
    [vrai_faux(r'Si $\alpha$ est une solution de l\'équation $f(x)=x$, alors la suite définie par'
               r' $u_0$ et $u_{n+1}=f(u_n)$ converge vers $\alpha$.', False,
               [r' : la suite peut diverger, ou converger vers une autre solution. Le théorème'
                r' dit seulement que **si** la suite converge vers $\ell$ (avec $f$ continue),'
                r' alors $f(\ell)=\ell$.'], H_D3),
     vrai_faux(r'La suite définie par $u_0=2$ et $u_{n+1}=u_n^2$ converge vers $0$ ou vers $1$,'
               r' car ce sont les solutions de $x^2=x$.', False,
               [r' : $u_1=4$, $u_2=16$… la suite tend vers $+\infty$. Les solutions de'
                r' $x^2=x$ ne sont que les limites **possibles**, si la suite converge.'], H_D3),
     vrai_faux(r'La fonction $f$ est continue sur $\mathbb{R}$. Si la suite définie par'
               r' $u_{n+1}=f(u_n)$ converge vers $\ell$, alors $\ell$ est une solution de'
               r' l\'équation $f(x)=x$.', True,
               [r' : $f$ est continue en $\ell$, donc $f(u_n)$ tend vers $f(\ell)$ ; et'
                r' $u_{n+1}$ tend vers $\ell$. Donc $f(\ell)=\ell$.'], H_D3),
     vrai_faux(r'Si la suite définie par $u_{n+1}=f(u_n)$ converge vers $\ell$, alors'
               r' $f(\ell)=\ell$, même si $f$ n\'est pas continue en $\ell$.', False,
               [r' : sans continuité, $f(u_n)$ peut tendre vers un autre nombre que $f(\ell)$.'
                r' Exemple : $f(x)=\dfrac{x}{2}$ pour $x\neq0$ et $f(0)=1$, avec $u_0=1$ :'
                r' $u_n=\dfrac{1}{2^n}$ tend vers $0$, mais $f(0)=1\neq0$.'],
               'Quelle hypothèse sur $f$ sert à passer à la limite dans $f(u_n)$ ?')],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Question de cours : une solution de f(x) = x n\'est pas forcément la limite ; sans'
    ' continuité, ℓ = f(ℓ) peut tomber', cours=True)))

# D4 — intervalle stable, TSPE-432
H_D4 = ('Si $u_n$ est dans l\'intervalle et si $f$ envoie l\'intervalle dans lui-même, où est'
        ' $u_{n+1}=f(u_n)$ ?')
MODELES.append(('D4-cours-intervalle-stable', modele(
    'Cours : intervalle stable et suite récurrente', NOEUD_REC, 'TSPE-432', 2,
    [choix(r'La suite $(u_n)$ est définie par $u_0$ et $u_{n+1}=f(u_n)$. On sait que'
           r' $u_0\in[a\,;b]$ et que, pour tout $x\in[a\,;b]$, $f(x)\in[a\,;b]$. Alors :',
           r'pour tout entier naturel $n$, $u_n\in[a\,;b]$',
           [r'la suite $(u_n)$ converge', r'la suite $(u_n)$ est croissante',
            r'la suite $(u_n)$ converge vers $a$ ou vers $b$'],
           [r'Par récurrence : $u_0\in[a\,;b]$, et si $u_n\in[a\,;b]$, alors'
            r' $u_{n+1}=f(u_n)\in[a\,;b]$.',
            'On ne sait rien, en revanche, du sens de variation ni de la convergence.'], H_D4),
     choix(r'On sait que $u_0\in[a\,;b]$ et que $f(x)\in[a\,;b]$ pour tout $x\in[a\,;b]$. Pour'
           r' démontrer que $u_n\in[a\,;b]$ pour tout entier naturel $n$, où'
           r' $u_{n+1}=f(u_n)$, on utilise :',
           'un raisonnement par récurrence',
           ['le théorème des valeurs intermédiaires', 'le calcul de $u_1$ et de $u_2$',
            'la limite de $f$ en $+\\infty$'],
           [r'Initialisation : $u_0\in[a\,;b]$. Hérédité : si $u_n\in[a\,;b]$, alors'
            r' $u_{n+1}=f(u_n)\in[a\,;b]$. La propriété est vraie pour tout $n$.'], H_D4),
     choix(r'La fonction $f$ définie par $f(x)=\sqrt{x+2}$ est croissante sur $[0\,;2]$, avec'
           r' $f(0)=\sqrt{2}$ et $f(2)=2$. La suite $(u_n)$ est définie par $u_0=0$ et'
           r' $u_{n+1}=f(u_n)$. Que peut-on en déduire ?',
           r'pour tout entier naturel $n$, $0\leqslant u_n\leqslant2$',
           [r'pour tout entier naturel $n$, $u_n=2$',
            r'pour tout entier naturel $n$, $u_n\geqslant2$',
            r'pour tout entier naturel $n$, $u_n\leqslant\sqrt{2}$'],
           [r'Pour $x\in[0\,;2]$, $f$ croissante donne $\sqrt{2}\leqslant f(x)\leqslant2$ : $f$'
            r' envoie $[0\,;2]$ dans $[0\,;2]$.',
            r'Comme $u_0=0\in[0\,;2]$, une récurrence donne $0\leqslant u_n\leqslant2$ pour tout'
            r' $n$.'], H_D4)],
    specs_choix(0, 'uₙ dans [a ; b]', ['converge', 'croissante', 'limite a ou b'])
    + specs_choix(1, 'récurrence', ['TVI', 'premiers termes', 'limite en +∞'])
    + specs_choix(2, '0 ≤ uₙ ≤ 2', ['constante', '≥ 2', '≤ √2']),
    'Question de cours : f([a ; b]) ⊂ [a ; b] et u₀ ∈ [a ; b] ⟹ uₙ ∈ [a ; b] pour tout n',
    cours=True)))

# =============================================================================================
# E. Suites et fonctions continues · Applications
# =============================================================================================

# E1 — ℓ = f(ℓ) avec f(x) = ax/(x + c), TSPE-432
M_ZERO = ('$0$ est bien une solution de l\'équation, mais elle ne respecte pas la minoration'
          ' de la suite.')
M_SIGNE_E = 'Vérifie le signe quand tu isoles $\\ell$ dans le facteur qui reste.'
M_NEG = 'Ta valeur est négative : elle ne respecte pas la minoration de la suite.'
MODELES.append(('E1-application-limite-point-fixe-homographique', modele(
    'Limite d\'une suite récurrente : résoudre ℓ = f(ℓ) et choisir la bonne solution', NOEUD_REC,
    'TSPE-432', 3,
    [case(r'La suite $(u_n)$ est définie par $u_0=1$ et $u_{n+1}=f(u_n)$, où'
          r' $f(x)=\dfrac{ {{a}}x}{x+{{c}}}$.'
          '\n\n'
          r'On admet que, pour tout entier naturel $n$, $u_n\geqslant1$, et que la suite $(u_n)$'
          r' converge vers un réel $\ell$. La fonction $f$ est continue sur $[1\,;+\infty[$.'
          '\n\nDétermine $\\ell$.\n\n$\\ell=?$',
          '{{eval:a-c}}',
          [erreur('0', M_ZERO, 'Solution 0 gardée'),
           erreur('{{eval:a+c}}', M_SIGNE_E, 'Erreur de signe'),
           erreur('{{eval:c-a}}', M_NEG, 'Solution négative')],
          [r'$f$ est continue en $\ell$, donc $\ell$ vérifie $f(\ell)=\ell$ :'
           r' $\dfrac{ {{a}}\ell}{\ell+{{c}}}=\ell$, soit ${{a}}\ell=\ell^2+{{c}}\ell$.',
           r'$\ell^2-{{eval:a-c}}\ell=0$, soit $\ell(\ell-{{eval:a-c}})=0$ : $\ell=0$ ou'
           r' $\ell={{eval:a-c}}$.',
           r'Comme $u_n\geqslant1$ pour tout $n$, $\ell\geqslant1$ : on écarte $0$, et'
           r' $\ell=\textcolor{{{color:primary.0}}}{ {{eval:a-c}} }$.'],
          r'Écris $f(\ell)=\ell$, chasse le dénominateur et factorise par $\ell$ ; la minoration'
          r' de la suite permet ensuite de choisir.',
          [var('a', '3..9'), var('c', '1..4')], ['a-c >= 2'])],
    [spec('a = 7, c = 3 → 4', 0, '4', 'correct', {'a': 7, 'c': 3}),
     spec('8/2, fraction non simplifiée', 0, '\\frac{8}{2}', 'unoptimal_form', {'a': 7, 'c': 3},
          violations=['reducedFractions']),
     spec('Erreur : 0 gardé', 0, '0', 'incorrect', {'a': 7, 'c': 3}, M_ZERO),
     spec('Erreur : signe', 0, '10', 'incorrect', {'a': 7, 'c': 3}, M_SIGNE_E),
     spec('Erreur : solution négative', 0, '-4', 'incorrect', {'a': 7, 'c': 3}, M_NEG),
     spec('a = 5, c = 1 → 4', 0, '4', 'correct', {'a': 5, 'c': 1})],
    'La limite d\'une suite uₙ₊₁ = axₙ/(xₙ + c) vérifie ℓ = f(ℓ) : deux solutions, garder celle'
    ' compatible avec la minoration', shared={'cleanCoefficients': True}, delay=90)))


def sans_barre(x):
    """Les chaînes brutes r'…\\'…' gardent la barre oblique devant l'apostrophe : on la retire
    (sans ce filtre, 32 modèles publiés montraient « d\\'un » aux élèves, écart V282)."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(v) for v in x]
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
