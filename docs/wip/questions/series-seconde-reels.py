"""Écrit les 19 modèles neufs du chantier series-seconde-reels (Seconde, « Situer et encadrer un
nombre : les nombres réels ») dans scripts/questions/2-series-reels/.

Phase 0 validée par David le 2026-12-12 : docs/archive/wip/series-seconde-reels-progress.md, section
« Lot des modèles : phase 0 », groupes A à I.

Formes (comme le lot series-tspe-denombrement) :
- Cours (A, B, C, D, F, G) : marqueur « question de cours » (`options.courseQuestion`) ; case choix
  mélangée, la bonne proposition écrite en premier (index 0) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes (E, H) : choix simple de la démarche, jamais de calcul.
- Problèmes (I) : une case, valeurs tirées dans une table (m = 0..4) comme 22b0a9d6, erreurs
  prévues, spec `incorrect` qui nomme chaque message.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : nœuds des points relevés dans l'arbre en prod (2026-12-12).

Pièges : pas de variable `e` (Euler) ; 𝔻 écrit en caractère, comme les modèles publiés ; messages
d'erreurs prévues sans formule (réécriture à la résolution).

Usage : python3 docs/wip/questions/series-seconde-reels.py scripts/questions/2-series-reels
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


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
         'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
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


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def chaine(valeurs, v='m'):
    """{{if:m==0|a|{{if:m==1|b|…}}}} : une valeur par tirage de m."""
    s = valeurs[-1]
    for k in range(len(valeurs) - 2, -1, -1):
        s = '{{if:' + v + '==' + str(k) + '|' + valeurs[k] + '|' + s + '}}'
    return s


def cs(x, n):
    """x arrondi à n chiffres significatifs, écrit avec un point (case)."""
    if x == 0:
        return '0'
    p = n - 1 - math.floor(math.log10(abs(x)))
    r = round(x, p)
    s = f'{r:.{max(p, 0)}f}'
    return s


def fr(s):
    """Écriture française d'un décimal pour l'énoncé : 2.5 → 2{,}5."""
    return s.replace('.', '{,}')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


N_OPS = 'Ensembles > Opérations sur les ensembles'
N_NB = 'Ensembles > Ensembles de nombres > ℕ, ℤ, 𝔻, ℚ, ℝ'
N_INT = 'Ensembles > Ensembles de nombres > intervalles'
N_VAD = 'Fonctions > Fonction valeur absolue > définition et distance'
N_VAE = 'Fonctions > Fonction valeur absolue > équations et inéquations'
N_ENC = 'Nombres et calculs > Décimaux : numération > encadrement'
N_ARR = 'Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur'

DEC = {'blankDefaults': {'acceptDecimal': True}}
D = '𝔻'


# =============================================================================================
# A. Ensembles et symboles · Cours
# =============================================================================================

# A1 — carte, 2-203
VERSO_A1 = [
    r'$x\in A$ : $x$ est un **élément** de $A$ ($x$ appartient à $A$). Sinon, $x\notin A$.',
    r'$B\subset A$ : $B$ est un **sous-ensemble** de $A$ ($B$ est inclus dans $A$) : tout élément'
    r' de $B$ est un élément de $A$.',
    r'$\varnothing$ : l\'**ensemble vide**, qui n\'a aucun élément.',
    r'$A\cap B$ (« $A$ inter $B$ ») : les éléments qui sont dans $A$ **et** dans $B$.' '\n\n'
    r'$A\cup B$ (« $A$ union $B$ ») : les éléments qui sont dans $A$ **ou** dans $B$, y compris'
    r' ceux qui sont dans les deux.']
ajouter('A1-cours-carte-symboles-ensembles', modele(
    'Cours : les symboles ∈, ⊂, ∅, ∩ et ∪', N_OPS, '2-203', 1,
    [carte_v(r'Que signifient les symboles $\in$, $\subset$, $\varnothing$, $\cap$ et $\cup$ ?',
             VERSO_A1, 'Deux symboles comparent un objet et un ensemble, ou deux ensembles ; deux'
             ' autres fabriquent un ensemble à partir de deux.'),
     carte_v(r'Comment se lisent $x\in A$, $B\subset A$, $A\cap B$ et $A\cup B$ ?', VERSO_A1,
             'L\'un parle d\'un élément, l\'autre d\'une partie ; « et », « ou ».')],
    [], 'Carte de cours : appartenance, inclusion, ensemble vide, intersection, réunion',
    cours=True, carte=True))

# A2 — intersection ou réunion, 2-404
H_A2 = '« Et » : il faut être dans les deux. « Ou » : il suffit d\'être dans l\'un des deux.'
ajouter('A2-cours-intersection-ou-reunion', modele(
    'Cours : intersection ou réunion de deux ensembles', N_OPS, '2-404', 1,
    [choix('L\'ensemble des éléments qui sont dans $A$ **et** dans $B$ se note :',
           r'$A\cap B$', [r'$A\cup B$', r'$A\subset B$', r'$A\in B$'],
           [r'Être dans $A$ et dans $B$, c\'est être dans l\'**intersection** $A\cap B$.',
            r'$A\cup B$ est la réunion ; $A\subset B$ et $A\in B$ ne sont pas des ensembles, ce'
            r' sont des affirmations.'], H_A2),
     choix('L\'ensemble des éléments qui sont dans $A$ **ou** dans $B$ se note :',
           r'$A\cup B$', [r'$A\cap B$', r'$A\subset B$', r'$B\subset A$'],
           [r'Être dans $A$ ou dans $B$, c\'est être dans la **réunion** $A\cup B$.',
            r'$A\cap B$ est l\'intersection ; $A\subset B$ et $B\subset A$ sont des'
            r' affirmations.'], H_A2),
     choix(r'$A=\{1\,;2\,;3\}$ et $B=\{3\,;4\}$. Quel ensemble est $A\cup B$ ?',
           r'$\{1\,;2\,;3\,;4\}$', [r'$\{1\,;2\,;4\}$', r'$\{3\}$', r'$\{1\,;2\}$'],
           [r'$A\cup B$ contient les éléments qui sont dans $A$ ou dans $B$, **y compris** ceux qui'
            r' sont dans les deux, comme $3$.',
            r'$A\cup B=\textcolor{{{color:primary.0}}}{\{1\,;2\,;3\,;4\}}$ ; $\{3\}$ est'
            r' $A\cap B$.'],
           'Un élément qui est à la fois dans $A$ et dans $B$ est-il dans $A\\cup B$ ?')],
    specs_choix(0, 'intersection', ['réunion', 'inclusion', 'appartenance'])
    + specs_choix(1, 'réunion', ['intersection', 'A inclus dans B', 'B inclus dans A'])
    + specs_choix(2, '{1 ; 2 ; 3 ; 4}', ['« ou » exclusif', 'intersection', 'A privé de B']),
    'Intersection (« et ») ou réunion (« ou ») : notation, et réunion qui garde les éléments'
    ' communs', cours=True, delay=45))


# =============================================================================================
# B. ℕ, ℤ, 𝔻, ℚ, ℝ · Cours
# =============================================================================================

# B3 — carte, 2-243
VERSO_B3 = [
    rf'$\mathbb{{N}}\subset\mathbb{{Z}}\subset {D}\subset\mathbb{{Q}}\subset\mathbb{{R}}$ :'
    r' entiers naturels, entiers relatifs, décimaux, rationnels, réels.',
    r'Un **décimal** s\'écrit $\dfrac{a}{10^n}$, avec $a$ entier relatif et $n$ entier naturel :'
    r' $3{,}25=\dfrac{325}{100}$.',
    r'Un **rationnel** s\'écrit $\dfrac{p}{q}$, avec $p$ et $q$ entiers relatifs, $q\neq0$ :'
    r' $\dfrac{1}{3}$ est rationnel, mais pas décimal.',
    r'Un réel qui n\'est pas rationnel est **irrationnel** : $\sqrt{2}$, $\pi$.']
ajouter('B3-cours-carte-ensembles-de-nombres', modele(
    'Cours : les ensembles de nombres ℕ, ℤ, 𝔻, ℚ, ℝ', N_NB, '2-243', 1,
    [carte_v(rf'Range $\mathbb{{N}}$, $\mathbb{{Z}}$, ${D}$, $\mathbb{{Q}}$ et $\mathbb{{R}}$ du'
             r' plus petit au plus grand, et dis ce qu\'est un décimal, un rationnel, un'
             r' irrationnel.', VERSO_B3,
             'Chaque ensemble contient le précédent. Pense à des écritures en fraction.'),
     carte_v('Qu\'est-ce qu\'un nombre décimal ? un rationnel ? un irrationnel ? Donne un exemple'
             ' de chacun.', VERSO_B3, 'Un décimal et un rationnel s\'écrivent comme des'
             ' quotients ; lesquels ?')],
    [], 'Carte de cours : inclusions des ensembles de nombres, décimal, rationnel, irrationnel',
    cours=True, carte=True))

# B4 — définitions, 2-247
ajouter('B4-cours-definitions-decimal-rationnel-irrationnel', modele(
    'Cours : définitions d\'un décimal, d\'un rationnel, d\'un irrationnel', N_NB, '2-247', 1,
    [choix('Un nombre est **décimal** quand il peut s\'écrire :',
           r'$\dfrac{a}{10^n}$, avec $a$ entier relatif et $n$ entier naturel',
           [r'$\dfrac{p}{q}$, avec $p$ et $q$ entiers relatifs, $q\neq0$',
            'avec une virgule',
            'comme le nombre affiché par la calculatrice'],
           [r'Décimal : quotient d\'un entier par une puissance de $10$, comme'
            r' $0{,}75=\dfrac{75}{100}$.',
            r'$\dfrac{p}{q}$ est la forme d\'un rationnel : $\dfrac{1}{3}$ s\'écrit ainsi mais'
            r' n\'est pas décimal. La calculatrice affiche $\sqrt{2}$ avec une virgule, et'
            r' $\sqrt{2}$ n\'est pas décimal.'],
           'Pense à $0{,}75$ : par quoi le divise-t-on pour retrouver un entier ?'),
     choix('Un nombre est **rationnel** quand il peut s\'écrire :',
           r'$\dfrac{p}{q}$, avec $p$ et $q$ entiers relatifs, $q\neq0$',
           [r'$\dfrac{a}{10^n}$, avec $a$ entier relatif et $n$ entier naturel',
            'avec un nombre fini de chiffres après la virgule',
            r'$\dfrac{p}{q}$, avec $p$ et $q$ réels, $q\neq0$'],
           [r'Rationnel : quotient de deux entiers, comme $\dfrac{1}{3}$ ou $\dfrac{-7}{4}$.',
            r'« Un nombre fini de chiffres après la virgule » et $\dfrac{a}{10^n}$ décrivent les'
            r' décimaux : $\dfrac{1}{3}=0{,}333\ldots$ est rationnel sans être décimal. Avec des'
            r' réels, $\sqrt{2}=\dfrac{\sqrt{2}}{1}$ serait rationnel.'],
           'Pense à $\\dfrac{1}{3}$ : il est rationnel. Quelle écriture le décrit ?'),
     choix('Un nombre réel est **irrationnel** quand :',
           'il ne peut pas s\'écrire comme le quotient de deux entiers',
           ['il a une infinité de chiffres après la virgule',
            'il s\'écrit avec une racine carrée',
            'il est négatif'],
           [r'Irrationnel : réel qui n\'est pas rationnel, comme $\sqrt{2}$ ou $\pi$.',
            r'$\dfrac{1}{3}=0{,}333\ldots$ a une infinité de chiffres et il est rationnel ;'
            r' $\sqrt{9}=3$ s\'écrit avec une racine et il est entier ; $-2$ est négatif et'
            r' entier.'],
           'Irrationnel veut dire « pas rationnel ». Qu\'est-ce qu\'un rationnel ?')],
    specs_choix(0, 'a sur 10 puissance n', ['p sur q', 'virgule', 'calculatrice'])
    + specs_choix(1, 'p sur q entiers', ['a sur 10 puissance n', 'nombre fini de chiffres',
                                         'p et q réels'])
    + specs_choix(2, 'pas un quotient d\'entiers', ['infinité de chiffres', 'racine carrée',
                                                    'négatif']),
    'Définitions : décimal (a/10ⁿ), rationnel (p/q), irrationnel (pas rationnel), avec leurs'
    ' pièges', cours=True, delay=45))

# B5 — vrai ou faux, 2-248
H_B5 = (f'Pense aux inclusions ℕ ⊂ ℤ ⊂ {D} ⊂ ℚ ⊂ ℝ, et cherche une écriture en fraction.')
ajouter('B5-cours-vrai-faux-ensembles-de-nombres', modele(
    'Cours : vrai ou faux sur les ensembles de nombres', N_NB, '2-248', 1,
    [vrai_faux('Tout entier relatif est un nombre décimal.', True,
               [r' : un entier $n$ s\'écrit $\dfrac{n}{10^0}$, et $\mathbb{Z}\subset ' + D + '$.'],
               H_B5),
     vrai_faux('Tout nombre décimal est un nombre rationnel.', True,
               [r' : un décimal $\dfrac{a}{10^n}$ est un quotient de deux entiers, et $' + D
                + r'\subset\mathbb{Q}$.'], H_B5),
     vrai_faux(r'$\dfrac{1}{3}$ est un nombre décimal.', False,
               [r' : $\dfrac{1}{3}$ est rationnel, mais il ne s\'écrit pas $\dfrac{a}{10^n}$ ;'
                r' son écriture décimale $0{,}333\ldots$ ne s\'arrête pas.'], H_B5),
     vrai_faux(r'$\pi$ est un nombre rationnel.', False,
               [r' : $\pi$ est irrationnel. $\dfrac{22}{7}$ et $3{,}14$ n\'en sont que des'
                r' valeurs approchées.'], H_B5),
     vrai_faux(r'$\sqrt{9}$ est un nombre irrationnel.', False,
               [r' : $\sqrt{9}=3$, un entier. Une racine carrée n\'est pas toujours'
                r' irrationnelle.'], H_B5)],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False)
    + specs_vf(4, False),
    'Vrai ou faux : entiers décimaux, décimaux rationnels, 1/3 non décimal, π irrationnel, √9'
    ' entier', cours=True, delay=30))


# =============================================================================================
# C. Intervalles · Cours
# =============================================================================================

# C6 — carte, 2-244
VERSO_C6 = [
    r'$a\leqslant x\leqslant b \iff x\in[a\,;b]$ ; $a<x<b \iff x\in\,]a\,;b[$ ;'
    r' $a\leqslant x<b \iff x\in[a\,;b[$.',
    r'$x\geqslant a \iff x\in[a\,;+\infty[$ ; $x<a \iff x\in\,]-\infty\,;a[$.',
    'Crochet tourné **vers** le nombre : la borne est comprise. Crochet tourné vers l\'extérieur :'
    ' elle est exclue.',
    r'Du côté de $+\infty$ ou de $-\infty$, le crochet est **toujours ouvert** : l\'infini n\'est'
    r' pas un nombre.']
ajouter('C6-cours-carte-intervalles', modele(
    'Cours : écrire un intervalle de ℝ', N_INT, '2-244', 1,
    [carte_v(r'Comment écrit-on avec des intervalles $a\leqslant x\leqslant b$, $a<x<b$,'
             r' $x\geqslant a$ et $x<a$ ?', VERSO_C6,
             'Le sens du crochet dit si la borne est comprise.'),
     carte_v('Quand met-on un crochet fermé, quand un crochet ouvert ? Et du côté de l\'infini ?',
             VERSO_C6, 'Une borne comprise ou exclue ; l\'infini est-il un nombre ?')],
    [], 'Carte de cours : notations des intervalles, crochets ouverts et fermés, infini',
    cours=True, carte=True))

# C7 — notation, 2-407
H_C7 = 'Inégalité large : la borne est comprise, crochet tourné vers elle. Stricte : exclue.'
ajouter('C7-cours-notation-des-intervalles', modele(
    'Cours : la bonne notation d\'un intervalle', N_INT, '2-407', 1,
    [choix(r'Quel intervalle est l\'ensemble des réels $x$ tels que'
           r' ${{a}}\leqslant x<{{b}}$ ?',
           r'$[{{a}}\,;{{b}}[$',
           [r'$]{{a}}\,;{{b}}]$', r'$[{{a}}\,;{{b}}]$', r'$]{{a}}\,;{{b}}[$'],
           [r'${{a}}\leqslant x$ : ${{a}}$ est compris, crochet fermé ; $x<{{b}}$ : ${{b}}$ est'
            r' exclu, crochet ouvert.',
            r'$x\in\textcolor{{{color:primary.0}}}{[{{a}}\,;{{b}}[}$.'], H_C7,
           [var('a', '-6..-1'), var('b', '1..7')]),
     choix(r'Quel intervalle est l\'ensemble des réels $x$ tels que $x>{{a}}$ ?',
           r'$]{{a}}\,;+\infty[$',
           [r'$[{{a}}\,;+\infty[$', r'$]{{a}}\,;+\infty]$', r'$]-\infty\,;{{a}}[$'],
           [r'$x>{{a}}$ : ${{a}}$ est exclu, crochet ouvert ; $x$ peut être aussi grand qu\'on'
            r' veut : jusqu\'à $+\infty$, toujours ouvert.',
            r'$x\in\textcolor{{{color:primary.0}}}{]{{a}}\,;+\infty[}$.'], H_C7,
           [var('a', '-5..5')]),
     choix('Laquelle de ces écritures est correcte ?',
           r'$[{{a}}\,;+\infty[$',
           [r'$[{{a}}\,;+\infty]$', r'$]+\infty\,;{{a}}]$', r'$[{{b}}\,;{{a}}]$'],
           [r'Du côté de $+\infty$, le crochet est toujours ouvert ; la plus petite borne s\'écrit'
            r' à gauche.',
            r'$\textcolor{{{color:primary.0}}}{[{{a}}\,;+\infty[}$ est l\'ensemble des réels'
            r' $x\geqslant{{a}}$.'],
           'L\'infini est-il un nombre qu\'on pourrait atteindre ? Dans quel ordre écrit-on les'
           ' bornes ?', [var('a', '-4..4'), var('b', '{{eval:a+3}}..{{eval:a+6}}')]),
     choix(r'Le nombre ${{a}}$ appartient à l\'intervalle :',
           r'$[{{a}}\,;{{b}}[$',
           [r'$]{{a}}\,;{{b}}]$', r'$]{{a}}\,;{{b}}[$', r'$]{{b}}\,;+\infty[$'],
           [r'Dans $[{{a}}\,;{{b}}[$, le crochet est tourné vers ${{a}}$ : ${{a}}$ est compris.',
            r'Dans $]{{a}}\,;{{b}}]$ et $]{{a}}\,;{{b}}[$, ${{a}}$ est exclu ; $]{{b}}\,;+\infty[$'
            r' ne contient que des réels plus grands que ${{b}}$.'],
           'Regarde le crochet du côté de ce nombre.', [var('a', '-5..2'), var('b', '{{eval:a+2}}..{{eval:a+5}}')])],
    specs_choix(0, '[a ; b[', ['crochets inversés', 'tout fermé', 'tout ouvert'],
                {'a': -2, 'b': 5})
    + specs_choix(1, ']a ; +∞[', ['a compris', '+∞ fermé', 'mauvais côté'], {'a': 3})
    + specs_choix(2, '[a ; +∞[', ['+∞ fermé', 'bornes inversées', 'b plus grand à gauche'],
                  {'a': 1, 'b': 5})
    + specs_choix(3, '[a ; b[', ['a exclu, b compris', 'a exclu', 'au-delà de b'],
                  {'a': -1, 'b': 3}),
    'Notation des intervalles : inégalité ↔ intervalle, crochet de l\'infini, borne comprise ou'
    ' exclue', cours=True, delay=45))


# =============================================================================================
# D. Valeur absolue et distance · Cours
# =============================================================================================

# D8 — carte, 2-245
VERSO_D8 = [
    r'$|a|$ est la **distance** entre $a$ et $0$ : $|a|=a$ si $a\geqslant0$, et $|a|=-a$ si'
    r' $a<0$. Par exemple, $|-3|=3$.',
    r'$|a-b|$ est la distance entre $a$ et $b$ : $|2-7|=5$.',
    r'$|x-a|\leqslant r$ : la distance entre $x$ et $a$ est au plus $r$, donc'
    r' $x\in[a-r\,;a+r]$, l\'intervalle de centre $a$ et de rayon $r$.']
ajouter('D8-cours-carte-valeur-absolue-distance', modele(
    'Cours : valeur absolue et distance', N_VAD, '2-245', 1,
    [carte_v(r'Que représente $|a|$ ? et $|a-b|$ ?', VERSO_D8,
             'Une valeur absolue est toujours une distance sur la droite graduée.'),
     carte_v(r'Que veut dire $|x-a|\leqslant r$ ? Quel intervalle décrit-il ?', VERSO_D8,
             'Lis $|x-a|$ comme une distance entre deux nombres.')],
    [], 'Carte de cours : |a| distance à 0, |a − b| distance, |x − a| ⩽ r intervalle centré',
    cours=True, carte=True))

# D9 — lire une distance, 2-420
H_D9 = '$|x-a|$ est la distance entre $x$ et $a$. Écris l\'expression sous cette forme.'
ajouter('D9-cours-lire-une-valeur-absolue-comme-une-distance', modele(
    'Cours : lire une valeur absolue comme une distance', N_VAD, '2-420', 1,
    [choix(r'$|x-{{a}}|$ est la distance entre $x$ et :',
           r'${{a}}$', [r'$-{{a}}$', r'$0$', r'${{eval:2*a}}$'],
           [r'$|x-a|$ est la distance entre $x$ et $a$.',
            r'Ici $a={{a}}$ : $|x-{{a}}|$ est la distance entre $x$ et'
            r' $\textcolor{{{color:primary.0}}}{ {{a}} }$.'], H_D9, [var('a', '2..9')]),
     choix(r'$|x+{{a}}|$ est la distance entre $x$ et :',
           r'$-{{a}}$', [r'${{a}}$', r'$0$', r'$x$'],
           [r'$x+{{a}}=x-(-{{a}})$, donc $|x+{{a}}|=|x-(-{{a}})|$.',
            r'C\'est la distance entre $x$ et $\textcolor{{{color:primary.0}}}{-{{a}}}$.'],
           'Écris $x+{{a}}$ comme une différence : $x$ moins quel nombre ?', [var('a', '2..9')]),
     choix(r'Pour deux réels $a$ et $b$, que vaut $|b-a|$ ?',
           r'$|a-b|$, car la distance de $b$ à $a$ est celle de $a$ à $b$',
           [r'$b-a$, toujours', r'$-|a-b|$', r'$a+b$'],
           [r'$|b-a|$ et $|a-b|$ sont la même distance, mesurée dans un sens ou dans l\'autre.',
            r'$b-a$ peut être négatif, une distance ne l\'est jamais.'],
           'Une distance dépend-elle du sens dans lequel on la mesure ?')],
    specs_choix(0, 'a', ['−a', '0', '2a'], {'a': 3})
    + specs_choix(1, '−a', ['a', '0', 'x'], {'a': 3})
    + specs_choix(2, '|a − b|', ['b − a', 'opposé', 'somme']),
    'Lire |x − a|, |x + a| et |b − a| comme des distances (piège du signe)', cours=True,
    delay=45))


# =============================================================================================
# E. Valeur absolue et distance · Méthodes
# =============================================================================================

# E10 — démarche pour |x − a| ⩽ r, 2-246
H_E10 = 'Traduis la valeur absolue par une distance, puis regarde la droite graduée autour du centre.'
ajouter('E10-methode-resoudre-par-la-distance', modele(
    'Méthode : résoudre une inéquation avec une valeur absolue par la distance', N_VAE,
    '2-246', 2,
    [choix(r'On veut résoudre $|x-{{a}}|\leqslant{{r}}$. Sans calculer, quelle démarche suivre ?',
           r'lire « la distance entre $x$ et ${{a}}$ est au plus ${{r}}$ », puis garder les réels'
           r' à distance au plus ${{r}}$ de ${{a}}$, des deux côtés',
           [r'résoudre seulement $x-{{a}}\leqslant{{r}}$',
            r'garder les réels à distance au plus ${{r}}$ de $-{{a}}$',
            r'garder les réels compris entre ${{a}}$ et ${{a}}+{{r}}$'],
           [r'$|x-{{a}}|$ est la distance entre $x$ et ${{a}}$ : on cherche les réels à distance'
            r' au plus ${{r}}$ de ${{a}}$, à gauche comme à droite.',
            r'Résoudre $x-{{a}}\leqslant{{r}}$ seul, ou partir de ${{a}}$ d\'un seul côté, oublie'
            r' la moitié des solutions.'], H_E10, [var('a', '1..6'), var('r', '1..4')]),
     choix(r'On veut résoudre $|x+{{a}}|<{{r}}$. Sans calculer, quelle démarche suivre ?',
           r'lire « la distance entre $x$ et $-{{a}}$ est strictement inférieure à ${{r}}$ »,'
           r' puis garder les réels assez proches de $-{{a}}$, des deux côtés',
           [r'garder les réels à distance strictement inférieure à ${{r}}$ de ${{a}}$',
            r'résoudre seulement $x+{{a}}<{{r}}$',
            r'garder les réels à distance strictement inférieure à ${{r}}$ de $0$'],
           [r'$|x+{{a}}|=|x-(-{{a}})|$ est la distance entre $x$ et $-{{a}}$.',
            r'On garde les réels à moins de ${{r}}$ de $-{{a}}$, à gauche comme à droite.'],
           H_E10, [var('a', '1..6'), var('r', '1..4')]),
     choix(r'On cherche les réels $x$ dont la distance à ${{a}}$ est au plus ${{r}}$. Par quelle'
           r' inéquation traduire cette phrase ?',
           r'$|x-{{a}}|\leqslant{{r}}$',
           [r'$|x+{{a}}|\leqslant{{r}}$', r'$|x|-{{a}}\leqslant{{r}}$',
            r'$|x-{{r}}|\leqslant{{a}}$'],
           [r'La distance entre $x$ et ${{a}}$ s\'écrit $|x-{{a}}|$.',
            r'« Au plus ${{r}}$ » : $\textcolor{{{color:primary.0}}}{|x-{{a}}|\leqslant{{r}}}$.'],
           'Comment écrit-on la distance entre deux nombres avec une valeur absolue ?',
           [var('a', '2..7'), var('r', '1..{{eval:a-1}}')])],
    specs_choix(0, 'distance des deux côtés', ['une seule inégalité', 'centre −a', 'un seul côté'],
                {'a': 3, 'r': 2})
    + specs_choix(1, 'distance à −a', ['centre a', 'une seule inégalité', 'centre 0'],
                  {'a': 3, 'r': 2})
    + specs_choix(2, '|x − a| ⩽ r', ['centre −a', '|x| − a', 'a et r échangés'],
                  {'a': 3, 'r': 2}),
    'Choisir la démarche sans calculer : |x − a| ⩽ r se lit comme une distance au centre a, des'
    ' deux côtés', delay=60))

# E11 — dedans ou dehors, 2-246
H_E11 = 'Au plus r : on reste près du centre. Au moins r : on s\'en éloigne.'
ajouter('E11-methode-dedans-ou-dehors', modele(
    'Méthode : les solutions sont-elles dans l\'intervalle centré, ou en dehors ?', N_VAE,
    '2-246', 2,
    [choix(r'Sans calculer : les solutions de $|x-{{a}}|\leqslant{{r}}$ sont…',
           r'les réels de l\'intervalle de centre ${{a}}$ et de rayon ${{r}}$',
           [r'les réels en dehors de l\'intervalle de centre ${{a}}$ et de rayon ${{r}}$',
            r'les réels de l\'intervalle de centre $-{{a}}$ et de rayon ${{r}}$',
            r'les réels supérieurs ou égaux à ${{a}}$'],
           [r'$|x-{{a}}|\leqslant{{r}}$ : $x$ est à distance **au plus** ${{r}}$ de ${{a}}$, il'
            r' reste près du centre.',
            r'Ce sont les réels de $[{{a}}-{{r}}\,;{{a}}+{{r}}]$.'], H_E11,
           [var('a', '1..6'), var('r', '1..4')]),
     choix(r'Sans calculer : les solutions de $|x-{{a}}|\geqslant{{r}}$ sont…',
           r'les réels en dehors de l\'intervalle ouvert de centre ${{a}}$ et de rayon ${{r}}$',
           [r'les réels de l\'intervalle de centre ${{a}}$ et de rayon ${{r}}$',
            r'les réels supérieurs ou égaux à ${{a}}+{{r}}$, et eux seuls',
            r'les réels en dehors de l\'intervalle de centre $-{{a}}$ et de rayon ${{r}}$'],
           [r'$|x-{{a}}|\geqslant{{r}}$ : $x$ est à distance **au moins** ${{r}}$ de ${{a}}$, il'
            r' s\'éloigne du centre, à gauche comme à droite.',
            r'Ce sont les réels de $]-\infty\,;{{a}}-{{r}}]\cup[{{a}}+{{r}}\,;+\infty[$.'], H_E11,
           [var('a', '1..6'), var('r', '1..4')])],
    specs_choix(0, 'dans l\'intervalle', ['en dehors', 'centre −a', 'à droite de a'],
                {'a': 3, 'r': 2})
    + specs_choix(1, 'en dehors', ['dedans', 'un seul côté', 'centre −a'], {'a': 3, 'r': 2}),
    'Choisir sans calculer : |x − a| ⩽ r dans l\'intervalle centré, |x − a| ⩾ r en dehors',
    delay=45))


# =============================================================================================
# F. Encadrements décimaux · Cours
# =============================================================================================

# F12 — carte, 2-421
VERSO_F12 = [
    r'L\'**amplitude** d\'un encadrement $m\leqslant x\leqslant M$ est $M-m$.',
    r'Un **encadrement décimal à $10^{-n}$ près** de $x$ : $a\leqslant x\leqslant a+10^{-n}$, où'
    r' $a$ est un décimal à $n$ chiffres après la virgule. Par exemple,'
    r' $1{,}41\leqslant\sqrt{2}\leqslant1{,}42$ est un encadrement de $\sqrt{2}$ à $10^{-2}$ près.',
    r'Pour un réel positif, la borne inférieure $a$ est la **troncature** de $x$ à $10^{-n}$ : on'
    r' garde $n$ chiffres après la virgule, sans arrondir.']
ajouter('F12-cours-carte-encadrement-decimal', modele(
    'Cours : encadrement décimal à 10⁻ⁿ près', N_ENC, '2-421', 1,
    [carte_v(r'Qu\'est-ce qu\'un encadrement décimal de $x$ à $10^{-n}$ près ? Que vaut son'
             r' amplitude ?', VERSO_F12, 'Deux décimaux, avec $n$ chiffres après la virgule.'),
     carte_v(r'Qu\'est-ce que l\'amplitude d\'un encadrement ? et la troncature d\'un nombre à'
             r' $10^{-n}$ ?', VERSO_F12, 'L\'amplitude est un écart entre deux bornes.')],
    [], 'Carte de cours : amplitude, encadrement décimal à 10⁻ⁿ près, troncature',
    cours=True, carte=True))

# F13 — amplitude, 2-253
H_F13 = 'L\'amplitude est l\'écart entre les deux bornes : la plus grande moins la plus petite.'
ajouter('F13-cours-amplitude-d-un-encadrement', modele(
    'Cours : reconnaître l\'amplitude d\'un encadrement', N_ENC, '2-253', 1,
    [choix(r'Quelle est l\'amplitude de l\'encadrement $1{,}41<\sqrt{2}<1{,}42$ ?',
           r'$0{,}01$', [r'$1{,}41$', r'$0{,}1$', r'$2{,}83$'],
           [r'Amplitude : $1{,}42-1{,}41=\textcolor{{{color:primary.0}}}{0{,}01}$, soit'
            r' $10^{-2}$.',
            r'C\'est un encadrement de $\sqrt{2}$ à $10^{-2}$ près.'], H_F13),
     choix(r'Lequel est un encadrement de $\pi$ à $10^{-2}$ près ?',
           r'$3{,}14<\pi<3{,}15$',
           [r'$3{,}1<\pi<3{,}2$', r'$3{,}141<\pi<3{,}142$', r'$3{,}13<\pi<3{,}15$'],
           [r'À $10^{-2}$ près : deux décimaux à deux chiffres après la virgule, d\'écart'
            r' $0{,}01$.',
            r'$3{,}1<\pi<3{,}2$ est à $10^{-1}$ près, $3{,}141<\pi<3{,}142$ à $10^{-3}$ près, et'
            r' $3{,}13<\pi<3{,}15$ a pour amplitude $0{,}02$.'], H_F13),
     choix(r'Lequel est un encadrement de $\sqrt{3}$ d\'amplitude $0{,}1$ ?',
           r'$1{,}7<\sqrt{3}<1{,}8$',
           [r'$1{,}73<\sqrt{3}<1{,}74$', r'$1<\sqrt{3}<2$', r'$1{,}6<\sqrt{3}<1{,}8$'],
           [r'$1{,}8-1{,}7=0{,}1$, et $1{,}7^2=2{,}89<3<3{,}24=1{,}8^2$.',
            r'Les autres ont pour amplitude $0{,}01$, $1$ et $0{,}2$.'], H_F13)],
    specs_choix(0, '0,01', ['borne', '0,1', 'somme'])
    + specs_choix(1, '3,14 ; 3,15', ['10⁻¹', '10⁻³', 'amplitude 0,02'])
    + specs_choix(2, '1,7 ; 1,8', ['0,01', '1', '0,2']),
    'Amplitude d\'un encadrement ; reconnaître un encadrement à 10⁻² près, d\'amplitude 0,1',
    cours=True, delay=45))


# =============================================================================================
# G. Arrondis et ordres de grandeur · Cours
# =============================================================================================

# G14 — carte, 2-254
VERSO_G14 = [
    r'Les **chiffres significatifs** d\'une valeur sont tous ses chiffres, sauf les zéros écrits'
    r' devant le premier chiffre non nul : $0{,}0340$ en a trois ($3$, $4$ et le $0$ final).',
    'Un résultat calculé à partir de mesures se donne avec **autant de chiffres significatifs que'
    ' la mesure la moins précise**.',
    r'La calculatrice donne le plus souvent une **valeur approchée** : $1\div3$ affiche'
    r' $0{,}3333333333$, qui n\'est pas égal à $\dfrac{1}{3}$.']
ajouter('G14-cours-carte-chiffres-significatifs', modele(
    'Cours : chiffres significatifs et valeurs approchées', N_ARR, '2-254', 1,
    [carte_v('Qu\'appelle-t-on les chiffres significatifs d\'une valeur ? Avec combien de chiffres'
             ' significatifs donne-t-on un résultat calculé à partir de mesures ?', VERSO_G14,
             'Les zéros de tête comptent-ils ? Un résultat peut-il être plus précis que ses'
             ' données ?'),
     carte_v('La calculatrice affiche $0{,}3333333333$ pour $1\\div3$. Est-ce la valeur exacte ?'
             ' Combien de chiffres garder dans un résultat ?', VERSO_G14,
             'La calculatrice n\'affiche qu\'un nombre limité de chiffres.')],
    [], 'Carte de cours : chiffres significatifs, précision d\'un résultat, valeurs de la'
    ' calculatrice', cours=True, carte=True))

# G15 — vrai ou faux, 2-254
H_G15 = ('Les zéros écrits devant le premier chiffre non nul ne comptent pas ; ceux écrits après'
         ' comptent, ils disent la précision.')
ajouter('G15-cours-vrai-faux-chiffres-significatifs', modele(
    'Cours : vrai ou faux sur les chiffres significatifs', N_ARR, '2-254', 1,
    [vrai_faux(r'$0{,}0340$ a trois chiffres significatifs.', True,
               [r' : les deux zéros de tête ne comptent pas ; $3$, $4$ et le $0$ final'
                r' comptent.'], H_G15),
     vrai_faux(r'Les mesures $12$ cm et $12{,}0$ cm sont aussi précises l\'une que l\'autre.',
               False,
               [r' : $12{,}0$ cm a trois chiffres significatifs, il est précis au millimètre ;'
                r' $12$ cm n\'en a que deux, il est précis au centimètre.'], H_G15),
     vrai_faux(r'Le nombre $0{,}3333333333$ affiché par la calculatrice pour $1\div3$ est égal'
               r' à $\dfrac{1}{3}$.', False,
               [r' : c\'est une valeur approchée. $\dfrac{1}{3}=0{,}333\ldots$ a une infinité de'
                r' chiffres, la calculatrice n\'en affiche que dix.'],
               'La calculatrice affiche-t-elle tous les chiffres d\'un nombre ?'),
     vrai_faux(r'La mesure $2{,}50$ m est plus précise que la mesure $2{,}5$ m.', True,
               [r' : $2{,}50$ m a trois chiffres significatifs (précise au centimètre), $2{,}5$ m'
                r' en a deux (précise au décimètre).'], H_G15)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : compter les chiffres significatifs, zéro final, valeur affichée par la'
    ' calculatrice', cours=True, delay=30))


# =============================================================================================
# H. Arrondis et ordres de grandeur · Méthodes
# =============================================================================================

# H16 — combien de chiffres significatifs garder, 2-254
DEUX = 'deux, comme la mesure la moins précise'
TROIS_PLUS = 'trois, comme la mesure la plus précise'
CINQ = 'cinq, la somme des chiffres significatifs des deux mesures'
TOUS = 'tous ceux qu\'affiche la calculatrice'
H_H16 = 'Un résultat peut-il être plus précis que la moins précise des mesures qui le donnent ?'
ajouter('H16-methode-chiffres-significatifs-a-garder', modele(
    'Méthode : choisir le nombre de chiffres significatifs d\'un résultat', N_ARR, '2-254', 2,
    [choix(r'Un terrain rectangulaire mesure $12{,}5$ m de long et $8{,}4$ m de large. Sans'
           r' calculer : avec combien de chiffres significatifs donner son aire ?',
           DEUX, [TROIS_PLUS, CINQ, TOUS],
           [r'$12{,}5$ a trois chiffres significatifs, $8{,}4$ en a deux.',
            'Le résultat garde le nombre de chiffres significatifs de la mesure la moins précise :'
            ' deux.'], H_H16),
     choix(r'Une voiture parcourt $152$ km en $1{,}5$ h. Sans calculer : avec combien de chiffres'
           r' significatifs donner sa vitesse moyenne ?',
           DEUX, [TROIS_PLUS, CINQ, TOUS],
           [r'$152$ a trois chiffres significatifs, $1{,}5$ en a deux.',
            'La vitesse se donne avec deux chiffres significatifs.'], H_H16),
     choix(r'Le côté d\'un carré mesure $4{,}20$ cm. Sans calculer : avec combien de chiffres'
           r' significatifs donner une valeur approchée de sa diagonale, $4{,}20\sqrt{2}$ cm ?',
           'trois, comme la mesure du côté',
           ['deux, car $\\sqrt{2}\\approx1{,}4$', 'un seul', TOUS],
           [r'La seule mesure est $4{,}20$ cm : trois chiffres significatifs.',
            r'$\sqrt{2}$ est un nombre exact, pas une mesure : on en prend une valeur approchée'
            r' assez précise, et le résultat garde trois chiffres significatifs.'],
           'Quelle est la seule mesure de l\'énoncé ? $\\sqrt{2}$ est-il une mesure ?')],
    specs_choix(0, 'deux', ['trois', 'cinq', 'calculatrice'])
    + specs_choix(1, 'deux', ['trois', 'cinq', 'calculatrice'])
    + specs_choix(2, 'trois', ['deux', 'un', 'calculatrice']),
    'Choisir sans calculer combien de chiffres significatifs garder : comme la mesure la moins'
    ' précise', delay=60))

# H17 — contrôler un résultat, 2-503
ODG = 'estimer un ordre de grandeur du résultat, de tête'
MEME = 'refaire le même calcul à la calculatrice'
ARR = 'arrondir le résultat à l\'unité'
H_H17 = 'Quelle vérification ne répète pas la même erreur et se fait de tête ?'
ajouter('H17-methode-controler-un-resultat', modele(
    'Méthode : contrôler un résultat de calculatrice', N_ARR, '2-503', 2,
    [choix(r'Pour calculer $4{,}8\times0{,}52$, Lina lit $24{,}96$ sur sa calculatrice. Sans'
           r' refaire le calcul exact, comment savoir si elle s\'est trompée ?',
           ODG, [MEME, ARR, 'vérifier que le résultat est positif'],
           [r'Ordre de grandeur : $5\times0{,}5=2{,}5$. Le résultat $24{,}96$ est dix fois trop'
            r' grand : une virgule a été mal tapée.',
            'Refaire le même calcul peut répéter la même faute de frappe.'], H_H17),
     choix(r'Un élève calcule l\'aire d\'un disque de rayon $3$ cm et trouve $282{,}7$ cm². Sans'
           r' refaire le calcul exact, comment savoir s\'il s\'est trompé ?',
           ODG, [MEME, ARR, 'vérifier que l\'unité est en cm²'],
           [r'Ordre de grandeur : $\pi\times3^2\approx3\times9=27$. Le résultat est dix fois trop'
            r' grand.',
            r'L\'aire exacte est $9\pi\approx28{,}27$ cm².'], H_H17),
     choix(r'Un élève calcule $-3{,}2\times4{,}5$ et annonce $14{,}4$. Quelle vérification'
           r' montre tout de suite que c\'est faux ?',
           'regarder le signe du résultat',
           ['estimer un ordre de grandeur : $3\\times5=15$', MEME, ARR],
           [r'Le produit d\'un nombre négatif par un nombre positif est négatif : le résultat est'
            r' $-14{,}4$.',
            r'L\'ordre de grandeur $15$ ne voit pas l\'erreur : $14{,}4$ est bien proche de'
            r' $15$, c\'est le signe qui est faux.'],
           'Ici, l\'ordre de grandeur du nombre annoncé est le bon. Que reste-t-il à vérifier ?')],
    specs_choix(0, 'ordre de grandeur', ['même calcul', 'arrondi', 'signe'])
    + specs_choix(1, 'ordre de grandeur', ['même calcul', 'arrondi', 'unité'])
    + specs_choix(2, 'signe', ['ordre de grandeur', 'même calcul', 'arrondi']),
    'Choisir la vérification : ordre de grandeur (virgule, facteur 10) ou signe', delay=60))


# =============================================================================================
# I. Arrondis et ordres de grandeur · Problèmes, 2-254
# =============================================================================================

def table(valeurs, n):
    return [cs(v, n) for v in valeurs]


# I18 — géométrie : mesures à deux chiffres significatifs
COTES = ['2.5', '3.6', '4.8', '6.2', '7.5']
DIAG = [float(c) * math.sqrt(2) for c in COTES]
HAUT = [float(c) * math.sqrt(3) / 2 for c in COTES]
DIAMS = ['15.2', '8.40', '21.6', '4.75', '9.65']
PERI = [float(d) * math.pi for d in DIAMS]
M_TROP2 = ('Trop de chiffres : la mesure n\'a que deux chiffres significatifs, le résultat n\'en'
           ' garde pas plus.')
M_TROP3 = ('Trop de chiffres : la mesure a trois chiffres significatifs, le résultat n\'en garde'
           ' pas plus.')
M_DOUBLE = 'La diagonale n\'est pas le double du côté : pense au théorème de Pythagore.'
M_MOITIE = 'Tu as pris la moitié du côté : la hauteur est plus longue que cela.'
M_RAYON = 'Le périmètre d\'un cercle est π fois le diamètre, pas π fois le rayon.'
MESURE_C = 'mesuré à la règle, vaut $' + chaine([fr(c) for c in COTES]) + '$ cm'
ajouter('I18-probleme-arrondir-en-geometrie', modele(
    'Problème : longueurs en géométrie, arrondies selon la précision de la mesure', N_ARR,
    '2-254', 2,
    [variation('Le côté d\'un carré, ' + MESURE_C + ' (deux chiffres significatifs).\n\nDonne la'
               ' longueur de sa diagonale en cm, arrondie au nombre de chiffres significatifs'
               ' adapté.\n\n$$d\\approx?\\text{ cm}$$',
               [case(chaine(table(DIAG, 2)),
                     [erreur(chaine(table(DIAG, 3)), M_TROP2, 'Trop précis'),
                      erreur(chaine([cs(2 * float(c), 2) for c in COTES]), M_DOUBLE,
                             'Double du côté')])],
               ['La diagonale d\'un carré de côté $c$ vaut $c\\sqrt{2}$ (théorème de Pythagore).',
                '$$d=' + chaine([fr(c) for c in COTES]) + '\\sqrt{2}\\approx'
                + chaine([fr(cs(v, 4)) for v in DIAG]) + '$$',
                'Le côté n\'a que **deux** chiffres significatifs : $d\\approx\\textcolor'
                '{{{color:primary.0}}}{ ' + chaine([fr(v) for v in table(DIAG, 2)]) + ' }$ cm.'],
               'Calcule d\'abord la diagonale, puis compte les chiffres significatifs de la'
               ' mesure.', [var('m', '0..4')]),
     variation('Le côté d\'un triangle équilatéral, ' + MESURE_C + ' (deux chiffres'
               ' significatifs).\n\nDonne la longueur de sa hauteur en cm, arrondie au nombre de'
               ' chiffres significatifs adapté.\n\n$$h\\approx?\\text{ cm}$$',
               [case(chaine(table(HAUT, 2)),
                     [erreur(chaine(table(HAUT, 3)), M_TROP2, 'Trop précis'),
                      erreur(chaine([cs(float(c) / 2, 2) for c in COTES]), M_MOITIE,
                             'Moitié du côté')])],
               ['La hauteur d\'un triangle équilatéral de côté $c$ vaut $\\dfrac{c\\sqrt{3}}{2}$.',
                '$$h=\\dfrac{ ' + chaine([fr(c) for c in COTES]) + '\\sqrt{3} }{2}\\approx'
                + chaine([fr(cs(v, 4)) for v in HAUT]) + '$$',
                'Le côté n\'a que **deux** chiffres significatifs : $h\\approx\\textcolor'
                '{{{color:primary.0}}}{ ' + chaine([fr(v) for v in table(HAUT, 2)]) + ' }$ cm.'],
               'Le pied de la hauteur coupe le côté en deux : Pythagore donne la hauteur.',
               [var('m', '0..4')]),
     variation('Le diamètre d\'un cercle, mesuré au pied à coulisse, vaut $'
               + chaine([fr(d) for d in DIAMS]) + '$ cm (trois chiffres significatifs).\n\nDonne'
               ' son périmètre en cm, arrondi au nombre de chiffres significatifs adapté.'
               '\n\n$$P\\approx?\\text{ cm}$$',
               [case(chaine(table(PERI, 3)),
                     [erreur(chaine(table(PERI, 5)), M_TROP3, 'Trop précis'),
                      erreur(chaine([cs(float(d) * math.pi / 2, 3) for d in DIAMS]), M_RAYON,
                             'π fois le rayon')])],
               ['Le périmètre d\'un cercle de diamètre $D$ vaut $\\pi D$.',
                '$$P=\\pi\\times' + chaine([fr(d) for d in DIAMS]) + '\\approx'
                + chaine([fr(cs(v, 5)) for v in PERI]) + '$$',
                'Le diamètre a **trois** chiffres significatifs : $P\\approx\\textcolor'
                '{{{color:primary.0}}}{ ' + chaine([fr(v) for v in table(PERI, 3)]) + ' }$ cm.'],
               'Le diamètre est une mesure, $\\pi$ un nombre exact : c\'est la mesure qui fixe la'
               ' précision.', [var('m', '0..4')])],
    [spec('v0 : c = 2,5 → 3,5', 0, '3.5', 'correct', {'m': 0}),
     spec('v0 : virgule', 0, '3,5', 'correct', {'m': 0}),
     spec('Erreur : trop précis', 0, cs(DIAG[0], 3), 'incorrect', {'m': 0}, M_TROP2),
     spec('Erreur : double du côté', 0, '5.0', 'incorrect', {'m': 0}, M_DOUBLE),
     spec('v0 : c = 7,5 → 11', 0, '11', 'correct', {'m': 4}),
     spec('v1 : c = 3,6 → 3,1', 1, '3.1', 'correct', {'m': 1}),
     spec('Erreur : trop précis', 1, cs(HAUT[1], 3), 'incorrect', {'m': 1}, M_TROP2),
     spec('Erreur : moitié du côté', 1, '1.8', 'incorrect', {'m': 1}, M_MOITIE),
     spec('v2 : D = 15,2 → 47,8', 2, '47.8', 'correct', {'m': 0}),
     spec('Erreur : trop précis', 2, cs(PERI[0], 5), 'incorrect', {'m': 0}, M_TROP3),
     spec('Erreur : π fois le rayon', 2, '23.9', 'incorrect', {'m': 0}, M_RAYON)],
    'Diagonale d\'un carré, hauteur d\'un triangle équilatéral, périmètre d\'un cercle, arrondis'
    ' au nombre de chiffres significatifs de la mesure', shared=DEC, delay=90))

# I19 — physique : deux mesures de précisions différentes
VIT = [('128', '2.5'), ('189', '2.2'), ('213', '3.4'), ('95.7', '1.3'), ('164', '2.8')]
RHO = [('31.6', '4.3'), ('52.4', '6.7'), ('19.4', '7.0'), ('45.2', '5.8'), ('11.3', '4.2')]
DEB = [('125', '8.5'), ('348', '6.2'), ('209', '4.5'), ('93.6', '3.2'), ('412', '7.4')]


def quot(paires):
    return [float(a) / float(b) for a, b in paires]


M_TROP_Q = ('Trop de chiffres : la mesure la moins précise n\'a que deux chiffres significatifs,'
            ' le résultat n\'en garde pas plus.')
M_INV = 'Quotient à l\'envers : regarde l\'unité demandée.'


def physique(enonce, paires, unite, unite_tex, formule, hint):
    q = quot(paires)
    inv = [float(b) / float(a) for a, b in paires]
    a = chaine([fr(x) for x, _ in paires])
    b = chaine([fr(y) for _, y in paires])
    return variation(
        enonce.format(a='$' + a + '$', b='$' + b + '$') + '\n\n$$?' + unite_tex + '$$',
        [case(chaine(table(q, 2)),
              [erreur(chaine(table(q, 3)), M_TROP_Q, 'Trop précis'),
               erreur(chaine(table(inv, 2)), M_INV, 'Quotient inversé')])],
        [formule.format(a=a, b=b) + '\\approx' + chaine([fr(cs(v, 4)) for v in q]) + '$',
         'La mesure la moins précise a **deux** chiffres significatifs : le résultat aussi,'
         ' $\\textcolor{{{color:primary.0}}}{ ' + chaine([fr(v) for v in table(q, 2)])
         + ' }$ ' + unite + '.'],
        hint, [var('m', '0..4')])


ajouter('I19-probleme-arrondir-en-physique', modele(
    'Problème : grandeurs physiques, arrondies selon la précision des mesures', N_ARR,
    '2-254', 2,
    [physique('Une voiture parcourt {a} km en {b} h (mesures à trois et deux chiffres'
              ' significatifs).\n\nDonne sa vitesse moyenne en km/h, arrondie au nombre de'
              ' chiffres significatifs adapté.', VIT, 'km/h', '\\text{ km/h}',
              '$v=\\dfrac{{ {a} }}{{ {b} }}', 'Vitesse = distance ÷ durée. Puis : combien de chiffres'
              ' significatifs a la mesure la moins précise ?'),
     physique('Un objet a une masse de {a} g et un volume de {b} cm³ (mesures à trois et deux'
              ' chiffres significatifs).\n\nDonne sa masse volumique en g/cm³, arrondie au nombre'
              ' de chiffres significatifs adapté.', RHO, 'g/cm³', '\\text{ g/cm}^3',
              '$\\rho=\\dfrac{{ {a} }}{{ {b} }}', 'Masse volumique = masse ÷ volume. Puis : combien de'
              ' chiffres significatifs a la mesure la moins précise ?'),
     physique('Un réservoir de {a} L se vide en {b} min (mesures à trois et deux chiffres'
              ' significatifs).\n\nDonne le débit en L/min, arrondi au nombre de chiffres'
              ' significatifs adapté.', DEB, 'L/min', '\\text{ L/min}',
              '$Q=\\dfrac{{ {a} }}{{ {b} }}', 'Débit = volume ÷ durée. Puis : combien de chiffres'
              ' significatifs a la mesure la moins précise ?')],
    [spec('v0 : 128 km en 2,5 h → 51', 0, '51', 'correct', {'m': 0}),
     spec('Erreur : trop précis', 0, cs(quot(VIT)[0], 3), 'incorrect', {'m': 0}, M_TROP_Q),
     spec('Erreur : quotient inversé', 0, cs(2.5 / 128, 2), 'incorrect', {'m': 0}, M_INV),
     spec('v1 : 31,6 g, 4,3 cm³ → 7,3', 1, '7.3', 'correct', {'m': 0}),
     spec('v1 : virgule', 1, '7,3', 'correct', {'m': 0}),
     spec('Erreur : trop précis', 1, cs(quot(RHO)[1], 3), 'incorrect', {'m': 1}, M_TROP_Q),
     spec('v2 : 125 L, 8,5 min → 15', 2, '15', 'correct', {'m': 0}),
     spec('Erreur : trop précis', 2, cs(quot(DEB)[0], 3), 'incorrect', {'m': 0}, M_TROP_Q)],
    'Vitesse, masse volumique, débit à partir de deux mesures de précisions différentes, arrondis'
    ' au nombre de chiffres significatifs de la moins précise', shared=DEC, delay=90))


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
