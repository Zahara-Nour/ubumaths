"""Écrit les 17 modèles neufs du chantier series-3e-fractions (3e, « Simplifier pour mieux
calculer : les fractions ») dans scripts/questions/3-series-fractions/.

Phase 0 validée par David le 2026-12-12 : docs/archive/wip/series-3e-fractions-progress.md, section
« Lot des modèles : phase 0 », groupes A à F.

Formes (comme le lot series-tspe-denombrement) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; case choix mélangée, la bonne
  proposition écrite en premier (index 0) ; vrai/faux en `melanger: non` (Vrai = 0, Faux = 1).
  Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche, jamais de calcul, ou étapes à ranger (```ranger,
  `signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Application (A1) : case, fraction irréductible exigée (`requiredForm: reducedFraction`).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-12) : 3-010 → « décomposition en facteurs
premiers », 3-001 → « simplification », 3-003 → notion « Fractions : calculs ».

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs`.

Usage : python3 docs/wip/questions/series-3e-fractions.py scripts/questions/3-series-fractions
"""
import json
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
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['3'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'conditions': conditions or [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M3': ['5', '4', '1', '0', '2', '3'],
    'M6': ['3', '0', '1', '2'],
}

N_DEC = 'Arithmétique > Nombres premiers > décomposition en facteurs premiers'
N_SIMP = 'Nombres et calculs > Fractions : sens et écritures > simplification'
N_CALC = 'Nombres et calculs > Fractions : calculs'
PRIM = r'\textcolor{{{color:primary.0}}}'


# =============================================================================================
# A. Nombres premiers et décomposition · Cours, 3-010
# =============================================================================================

# C1 — carte « nombre premier »
VERSO_C1 = [
    r'Un **nombre premier** est un entier naturel qui a **exactement deux diviseurs** : $1$ et'
    r' lui-même.',
    r'$1$ n\'est pas premier : il n\'a qu\'un diviseur. $2$ est le seul nombre premier pair.',
    r'Les nombres premiers inférieurs à $30$ : $2$, $3$, $5$, $7$, $11$, $13$, $17$, $19$, $23$,'
    r' $29$.']
ajouter('C1-cours-carte-nombre-premier', modele(
    'Cours : qu\'est-ce qu\'un nombre premier ?', N_DEC, '3-010', 1,
    [carte_v('Qu\'est-ce qu\'un nombre premier ? Cite les nombres premiers inférieurs à $30$.',
             VERSO_C1, 'Compte les diviseurs du nombre.'),
     carte_v('$1$ est-il un nombre premier ? Et $2$ ?', VERSO_C1,
             'Combien de diviseurs ont $1$ et $2$ ?')],
    [], 'Carte de cours : définition d\'un nombre premier, les nombres premiers jusqu\'à 30',
    cours=True, carte=True))

# C2 — carte « décomposition »
VERSO_C2 = [
    r'Tout entier supérieur ou égal à $2$ s\'écrit comme un **produit de nombres premiers**, et'
    r' cette écriture est **unique**, à l\'ordre des facteurs près.',
    r'On l\'appelle sa **décomposition en produit de facteurs premiers**. Les facteurs répétés'
    r' s\'écrivent avec des puissances : $60=2\times2\times3\times5=2^2\times3\times5$.',
    r'Pour l\'obtenir, on divise par le plus petit nombre premier possible, et on recommence avec'
    r' le quotient, jusqu\'à obtenir $1$.']
ajouter('C2-cours-carte-decomposition-facteurs-premiers', modele(
    'Cours : la décomposition en produit de facteurs premiers', N_DEC, '3-010', 1,
    [carte_v('Que dit-on de la décomposition d\'un entier en produit de facteurs premiers ?'
             ' Donne celle de $60$.', VERSO_C2, 'Existe-t-elle toujours ? Est-elle unique ?'),
     carte_v('Comment obtient-on la décomposition d\'un entier en produit de facteurs premiers ?',
             VERSO_C2, 'On divise, puis on recommence avec le quotient.')],
    [], 'Carte de cours : existence et unicité de la décomposition en facteurs premiers, exemple'
    ' de 60', cours=True, carte=True))

# C3 — vrai ou faux, nombre premier
H_C3 = 'Reviens à la définition : un nombre premier a exactement deux diviseurs.'
ajouter('C3-cours-vrai-faux-nombre-premier', modele(
    'Cours : vrai ou faux sur les nombres premiers', N_DEC, '3-010', 1,
    [vrai_faux('$1$ est un nombre premier.', False,
               [r'$1$ n\'a qu\'un seul diviseur, lui-même : il n\'est pas premier.',
                r'Un nombre premier a **exactement deux** diviseurs.'], H_C3),
     vrai_faux('Tout nombre impair est un nombre premier.', False,
               [r'$9$ est impair, mais $9=3\times3$ : il a trois diviseurs, $1$, $3$ et $9$. Il'
                r' n\'est pas premier.',
                r'Un seul contre-exemple suffit : $15=3\times5$, $21=3\times7$ sont aussi impairs'
                r' et non premiers.'], 'Cherche un nombre impair qui a plus de deux diviseurs.'),
     vrai_faux('$2$ est le seul nombre premier pair.', True,
               [r'$2$ a deux diviseurs, $1$ et $2$ : il est premier.',
                r'Tout autre nombre pair est divisible par $1$, par $2$ et par lui-même : il a au'
                r' moins trois diviseurs, il n\'est pas premier.'],
               'Un nombre pair plus grand que $2$ a au moins trois diviseurs : lesquels ?')],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : 1 n\'est pas premier, un nombre impair n\'est pas toujours premier, 2 est le'
    ' seul premier pair', cours=True, delay=20))

# C4 — est-ce une décomposition en facteurs premiers ?
H_C4 = 'Pour chaque facteur, demande-toi : est-il premier ? Puis vérifie le produit.'
ajouter('C4-cours-vrai-faux-decomposition', modele(
    'Cours : reconnaître une décomposition en facteurs premiers', N_DEC, '3-010', 1,
    [vrai_faux(r'$60=2^2\times15$ est la décomposition de $60$ en produit de facteurs premiers.',
               False,
               [r'Le produit vaut bien $60$, mais $15=3\times5$ n\'est pas premier.',
                r'La décomposition de $60$ est $2^2\times3\times5$.'], H_C4),
     vrai_faux(r'${{eval:2^a*9*p}}=2^{ {{a}} }\times3^2\times{{p}}$ est la décomposition de'
               r' ${{eval:2^a*9*p}}$ en produit de facteurs premiers.', True,
               [r'$2$, $3$ et ${{p}}$ sont premiers.',
                r'Et $2^{ {{a}} }\times3^2\times{{p}}={{eval:2^a}}\times9\times{{p}}'
                r'={{eval:2^a*9*p}}$ : c\'est bien sa décomposition.'], H_C4,
               [var('a', '2..3'), var('p', '5|7|11')])],
    specs_vf(0, False) + specs_vf(1, True, {'a': 3, 'p': 5}),
    'Reconnaître une décomposition en produit de facteurs premiers : un facteur qui n\'est pas'
    ' premier, une décomposition juste', cours=True, delay=30))


# =============================================================================================
# B. Nombres premiers et décomposition · Méthodes, 3-010
# =============================================================================================

# M1 — jusqu'où chercher un diviseur
H_M1 = ('Si $N=a\\times b$ avec $a\\leqslant b$, alors $a\\times a\\leqslant N$ : le plus petit des'
        ' deux facteurs ne peut pas être très grand.')
ajouter('M1-methode-jusqu-ou-chercher-un-diviseur', modele(
    'Méthode : jusqu\'où chercher un diviseur pour savoir si un nombre est premier', N_DEC,
    '3-010', 2,
    [choix(r'Pour savoir si $91$ est premier, on cherche un diviseur de $91$ autre que $1$ et'
           r' $91$. Jusqu\'où suffit-il de chercher ?',
           r'jusqu\'à $9$, car $10\times10=100$ dépasse $91$',
           [r'il faut essayer tous les nombres jusqu\'à $90$',
            r'il faut aller jusqu\'à $45$, la moitié de $91$',
            r'jusqu\'à $5$ : si $2$, $3$ et $5$ ne divisent pas $91$, il est premier'],
           [r'Si $91=a\times b$ avec $a\leqslant b$, alors $a\times a\leqslant91$, donc'
            r' $a\leqslant9$.',
            r'Il suffit d\'essayer les nombres premiers $2$, $3$, $5$ et $7$. Ici, $91=7\times13$ :'
            r' $91$ n\'est pas premier.'], H_M1),
     choix(r'Pour savoir si $97$ est premier, on cherche un diviseur de $97$ autre que $1$ et'
           r' $97$. Jusqu\'où suffit-il de chercher ?',
           r'jusqu\'à $9$, car $10\times10=100$ dépasse $97$',
           [r'il faut essayer tous les nombres jusqu\'à $96$',
            r'il faut aller jusqu\'à $48$, la moitié de $97$',
            r'jusqu\'à $5$ : si $2$, $3$ et $5$ ne divisent pas $97$, il est premier'],
           [r'Si $97=a\times b$ avec $a\leqslant b$, alors $a\times a\leqslant97$, donc'
            r' $a\leqslant9$.',
            r'Ni $2$, ni $3$, ni $5$, ni $7$ ne divise $97$ : $97$ est premier.'], H_M1),
     choix(r'Pour savoir si $143$ est premier, on cherche un diviseur de $143$ autre que $1$ et'
           r' $143$. Jusqu\'où suffit-il de chercher ?',
           r'jusqu\'à $11$, car $12\times12=144$ dépasse $143$',
           [r'il faut essayer tous les nombres jusqu\'à $142$',
            r'il faut aller jusqu\'à $71$, environ la moitié de $143$',
            r'jusqu\'à $7$ : si $2$, $3$, $5$ et $7$ ne divisent pas $143$, il est premier'],
           [r'Si $143=a\times b$ avec $a\leqslant b$, alors $a\times a\leqslant143$, donc'
            r' $a\leqslant11$.',
            r'$2$, $3$, $5$ et $7$ ne divisent pas $143$, mais $143=11\times13$ : $143$ n\'est'
            r' pas premier.'], H_M1)],
    specs_choix(0, 'jusqu\'à 9', ['jusqu\'à 90', 'moitié', '2, 3, 5'])
    + specs_choix(1, 'jusqu\'à 9', ['jusqu\'à 96', 'moitié', '2, 3, 5'])
    + specs_choix(2, 'jusqu\'à 11', ['jusqu\'à 142', 'moitié', 'jusqu\'à 7']),
    'Savoir si un nombre est premier : chercher un diviseur premier p tant que p × p ne dépasse pas'
    ' le nombre (91, 97, 143)', cours=True, delay=45))

# M2 — par quoi commencer une décomposition
H_M2 = 'Utilise les critères de divisibilité par $2$, $3$ et $5$.'
ajouter('M2-methode-commencer-une-decomposition', modele(
    'Méthode : par quoi commencer une décomposition en facteurs premiers', N_DEC, '3-010', 2,
    [choix(r'On veut décomposer $84$ en produit de facteurs premiers. Par quoi commencer ?',
           r'diviser $84$ par $2$, le plus petit nombre premier qui le divise : $84$ est pair',
           [r'écrire $84=4\times21$ et s\'arrêter là',
            r'diviser $84$ par $10$',
            r'chercher le plus grand diviseur de $84$'],
           [r'$84$ est pair : on le divise par $2$, puis on recommence avec le quotient $42$.',
            r'$84=2\times42=2\times2\times21=2\times2\times3\times7=2^2\times3\times7$. Dans'
            r' $4\times21$, ni $4$ ni $21$ ne sont premiers.'], H_M2),
     choix(r'On veut décomposer $135$ en produit de facteurs premiers. Par quoi commencer ?',
           r'diviser $135$ par $3$ : $135$ est impair, et $1+3+5=9$ est un multiple de $3$',
           [r'diviser $135$ par $2$',
            r'écrire $135=5\times27$ et s\'arrêter là',
            r'diviser $135$ par $9$, son plus petit diviseur'],
           [r'$135$ est impair : $2$ ne le divise pas. La somme de ses chiffres, $9$, est un'
            r' multiple de $3$ : $3$ le divise.',
            r'$135=3\times45=3\times3\times15=3\times3\times3\times5=3^3\times5$. $27$ et $9$ ne'
            r' sont pas premiers.'], H_M2)],
    specs_choix(0, 'diviser par 2', ['4 × 21', 'par 10', 'plus grand diviseur'])
    + specs_choix(1, 'diviser par 3', ['par 2', '5 × 27', 'par 9']),
    'Décomposer un entier : commencer par le plus petit nombre premier qui le divise, repéré par'
    ' un critère de divisibilité', cours=True, delay=45))

# M3 — étapes à ranger, 360
ETAPES_M3 = [r'$360=2\times180$', r'$180=2\times90$', r'$90=2\times45$', r'$45=3\times15$',
             r'$15=3\times5$, et $5$ est premier', r'donc $360=2^3\times3^2\times5$']
ajouter('M3-methode-ranger-decomposition-360', modele(
    'Méthode : décomposer 360 par divisions successives', N_DEC, '3-010', 2,
    [ranger(r'On décompose $360$ en produit de facteurs premiers, en divisant chaque fois par le'
            r' plus petit nombre premier possible. Remets les étapes dans l\'ordre.', ETAPES_M3,
            [r'On divise par $2$ tant que c\'est possible : $360$, $180$, $90$ sont pairs.',
             r'$45$ est impair : on divise par $3$, puis encore par $3$ ; il reste $5$, premier.',
             r'$360=2\times2\times2\times3\times3\times5=' + PRIM + r'{2^3\times3^2\times5}$.'],
            'Commence par diviser $360$ par le plus petit nombre premier qui le divise.')],
    specs_ranger(0, ORDRES['M3']) if ORDRES['M3'] else [],
    'Étapes à ranger : décomposer 360 en divisant par le plus petit nombre premier possible',
    cours=True, delay=60))


# =============================================================================================
# C. Fraction irréductible · Cours, 3-001
# =============================================================================================

# C5 — carte « fraction irréductible »
VERSO_C5 = [
    r'**Simplifier** une fraction, c\'est diviser son numérateur et son dénominateur par un même'
    r' diviseur commun : $\dfrac{12}{18}=\dfrac{12\div6}{18\div6}=\dfrac{2}{3}$.',
    r'Une fraction est **irréductible** quand son numérateur et son dénominateur n\'ont pas'
    r' d\'autre diviseur commun positif que $1$.',
    r'Avec les décompositions en facteurs premiers : on divise par tous les facteurs communs.'
    r' $\dfrac{84}{126}=\dfrac{2^2\times3\times7}{2\times3^2\times7}=\dfrac{2}{3}$.']
ajouter('C5-cours-carte-fraction-irreductible', modele(
    'Cours : simplifier une fraction, fraction irréductible', N_SIMP, '3-001', 1,
    [carte_v('Qu\'est-ce qu\'une fraction irréductible ? Comment simplifie-t-on une fraction ?',
             VERSO_C5, 'On divise le numérateur et le dénominateur par le même nombre.'),
     carte_v(r'Comment écrire $\dfrac{84}{126}$ sous forme irréductible à l\'aide des'
             r' décompositions en facteurs premiers ?', VERSO_C5,
             'Décompose le numérateur et le dénominateur.')],
    [], 'Carte de cours : simplifier une fraction, fraction irréductible, simplifier avec les'
    ' décompositions', cours=True, carte=True))

# C6 — vrai ou faux, irréductible
H_C6 = 'Cherche un diviseur commun au numérateur et au dénominateur, autre que $1$.'
ajouter('C6-cours-vrai-faux-fraction-irreductible', modele(
    'Cours : cette fraction est-elle irréductible ?', N_SIMP, '3-001', 1,
    [vrai_faux(r'La fraction $\dfrac{15}{28}$ est irréductible.', True,
               [r'$15=3\times5$ et $28=2^2\times7$ : aucun facteur premier commun.',
                r'Leur seul diviseur commun positif est $1$ : la fraction est irréductible.'], H_C6),
     vrai_faux(r'La fraction $\dfrac{21}{35}$ est irréductible.', False,
               [r'$21=3\times7$ et $35=5\times7$ : $7$ est un diviseur commun.',
                r'$\dfrac{21}{35}=\dfrac{3}{5}$ : elle n\'était pas irréductible.'], H_C6),
     vrai_faux(r'La fraction $\dfrac{91}{65}$ est irréductible.', False,
               [r'$91=7\times13$ et $65=5\times13$ : $13$ est un diviseur commun.',
                r'$\dfrac{91}{65}=\dfrac{7}{5}$ : elle n\'était pas irréductible.'],
               'Ni $2$, ni $3$ ne divisent ces nombres : décompose-les entièrement.')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False),
    'Vrai ou faux : une fraction est irréductible (15/28 oui ; 21/35 et 91/65 non)', cours=True,
    delay=30))

# C7 — comment simplifier
H_C7 = 'Une fraction ne change pas quand on multiplie ou divise ses deux termes par un même nombre.'
ajouter('C7-cours-comment-simplifier', modele(
    'Cours : la bonne façon de simplifier une fraction', N_SIMP, '3-001', 1,
    [choix(r'Pour simplifier $\dfrac{12}{18}$, on peut…',
           r'diviser $12$ et $18$ par $6$',
           [r'soustraire $6$ à $12$ et à $18$', r'diviser seulement $12$ par $6$',
            r'diviser $12$ et $18$ par $4$'],
           [r'$6$ divise $12$ et $18$ : $\dfrac{12}{18}=\dfrac{12\div6}{18\div6}=\dfrac{2}{3}$.',
            r'Soustraire change la fraction : $\dfrac{6}{12}\neq\dfrac{12}{18}$. Et $4$ ne divise'
            r' pas $18$.'], H_C7),
     choix(r'Pour simplifier $\dfrac{15}{25}$, on peut…',
           r'diviser $15$ et $25$ par $5$',
           [r'soustraire $5$ à $15$ et à $25$', r'diviser seulement $25$ par $5$',
            r'diviser $15$ et $25$ par $3$'],
           [r'$5$ divise $15$ et $25$ : $\dfrac{15}{25}=\dfrac{15\div5}{25\div5}=\dfrac{3}{5}$.',
            r'Soustraire change la fraction : $\dfrac{10}{20}\neq\dfrac{15}{25}$. Et $3$ ne divise'
            r' pas $25$.'], H_C7)],
    specs_choix(0, 'diviser par 6', ['soustraire', 'numérateur seul', 'par 4'])
    + specs_choix(1, 'diviser par 5', ['soustraire', 'dénominateur seul', 'par 3']),
    'Simplifier une fraction : diviser les deux termes par un diviseur commun (pièges : soustraire,'
    ' un seul terme, un nombre qui ne divise pas)', cours=True, delay=30))


# =============================================================================================
# D. Fraction irréductible · Méthodes, 3-001
# =============================================================================================

# M4 — avec les décompositions
H_M4 = 'Un facteur premier qui est en haut et en bas peut disparaître des deux.'
ajouter('M4-methode-irreductible-avec-les-decompositions', modele(
    'Méthode : rendre une fraction irréductible avec les décompositions', N_SIMP, '3-001', 2,
    [choix(r'On donne $A=84=2^2\times3\times7$ et $B=126=2\times3^2\times7$. Comment écrire'
           r' $\dfrac{A}{B}$ sous forme irréductible ?',
           r'diviser $A$ et $B$ par le produit des facteurs premiers communs : $2\times3\times7$',
           [r'barrer $2^2$ et $3^2$ en entier, puis $7$',
            r'soustraire les deux décompositions',
            r'diviser $A$ et $B$ par $2$ seulement'],
           [r'Les facteurs communs sont $2$ (une fois), $3$ (une fois) et $7$ : on divise par'
            r' $2\times3\times7=42$.',
            r'$\dfrac{A}{B}=\dfrac{2\times3\times7\times2}{2\times3\times7\times3}=\dfrac{2}{3}$.'],
           H_M4),
     choix(r'On donne $A=40=2^3\times5$ et $B=60=2^2\times3\times5$. Comment écrire'
           r' $\dfrac{A}{B}$ sous forme irréductible ?',
           r'diviser $A$ et $B$ par le produit des facteurs premiers communs : $2^2\times5$',
           [r'diviser $A$ et $B$ par $2^3\times5$',
            r'soustraire les deux décompositions',
            r'diviser $A$ et $B$ par $5$ seulement'],
           [r'$2$ est deux fois dans $B$ : on ne peut diviser que par $2^2$, et par $5$.',
            r'$\dfrac{A}{B}=\dfrac{2^2\times5\times2}{2^2\times5\times3}=\dfrac{2}{3}$.'], H_M4)],
    specs_choix(0, 'produit des facteurs communs', ['puissances entières', 'soustraire', 'par 2'])
    + specs_choix(1, 'produit des facteurs communs', ['2³ × 5', 'soustraire', 'par 5']),
    'Rendre une fraction irréductible quand on connaît les décompositions : diviser par le produit'
    ' des facteurs premiers communs', cours=True, delay=45))

# M5 — comment être sûr qu'elle est irréductible
H_M5 = 'Un diviseur commun peut être un nombre premier « caché », comme $7$, $11$ ou $13$.'
ajouter('M5-methode-verifier-qu-une-fraction-est-irreductible', modele(
    'Méthode : vérifier qu\'une fraction est irréductible', N_SIMP, '3-001', 2,
    [choix(r'Comment être sûr qu\'une fraction $\dfrac{A}{B}$ est irréductible ?',
           r'décomposer $A$ et $B$ en facteurs premiers et vérifier qu\'ils n\'ont aucun facteur'
           r' premier commun',
           [r'vérifier que $A$ et $B$ sont impairs',
            r'vérifier que ni $2$, ni $3$, ni $5$ ne divisent à la fois $A$ et $B$',
            r'vérifier que $A$ est plus petit que $B$'],
           [r'La fraction est irréductible quand $A$ et $B$ n\'ont pas d\'autre diviseur commun'
            r' positif que $1$, donc aucun facteur premier commun.',
            r'Les décompositions les montrent tous, même les « cachés » : $\dfrac{91}{65}$ a $13$'
            r' en commun.'], H_M5),
     choix(r'Léo dit : « $\dfrac{91}{65}$ est irréductible, car ni $2$, ni $3$, ni $5$ ne divisent'
           r' à la fois $91$ et $65$. » A-t-il raison ?',
           r'Non : $91=7\times13$ et $65=5\times13$ ont $13$ en commun',
           [r'Oui : il a essayé les nombres premiers les plus petits',
            r'Oui : $91$ et $65$ sont impairs',
            r'Non : $3$ divise $91$'],
           [r'Essayer $2$, $3$ et $5$ ne suffit pas : il faut chercher **tous** les facteurs'
            r' premiers communs.',
            r'$\dfrac{91}{65}=\dfrac{7\times13}{5\times13}=\dfrac{7}{5}$.'], H_M5)],
    specs_choix(0, 'aucun facteur premier commun', ['impairs', '2, 3, 5', 'A < B'])
    + specs_choix(1, 'non, 13', ['oui, petits premiers', 'oui, impairs', 'non, 3']),
    'Être sûr qu\'une fraction est irréductible : aucun facteur premier commun (piège : s\'arrêter'
    ' à 2, 3 et 5)', cours=True, delay=45))

# M6 — étapes à ranger, 84/126
ETAPES_M6 = [r'Décomposer : $84=2^2\times3\times7$ et $126=2\times3^2\times7$',
             r'Repérer les facteurs premiers communs : $2$, $3$ et $7$',
             r'Diviser le numérateur et le dénominateur par $2\times3\times7=42$ :'
             r' $\dfrac{84}{126}=\dfrac{2}{3}$',
             r'Vérifier : $2$ et $3$ n\'ont aucun facteur premier commun']
ajouter('M6-methode-ranger-rendre-84-126-irreductible', modele(
    'Méthode : rendre 84/126 irréductible, étape par étape', N_SIMP, '3-001', 2,
    [ranger(r'On veut écrire $\dfrac{84}{126}$ sous forme irréductible. Remets les étapes dans'
            r' l\'ordre.', ETAPES_M6,
            [r'On décompose d\'abord, pour voir tous les facteurs communs.',
             r'On divise par leur produit, puis on vérifie qu\'il ne reste aucun facteur commun :'
             r' $\dfrac{84}{126}=' + PRIM + r'{\dfrac{2}{3}}$.'],
            'Pour voir les facteurs communs, il faut d\'abord les écrire.')],
    specs_ranger(0, ORDRES['M6']) if ORDRES['M6'] else [],
    'Étapes à ranger : décomposer, repérer les facteurs communs, diviser, vérifier', cours=True,
    delay=60))


# =============================================================================================
# E. Fraction irréductible · Applications, 3-001
# =============================================================================================

# A1 — calculer puis rendre irréductible
M_A1_DEN = ('On n\'additionne pas les dénominateurs : mets d\'abord les fractions au même'
            ' dénominateur.')
M_A1_INV2 = ('Pour multiplier, on ne renverse pas la seconde fraction : on multiplie les'
             ' numérateurs entre eux et les dénominateurs entre eux.')
M_A1_MUL = ('Tu as multiplié : diviser par une fraction, c\'est multiplier par son inverse.')
M_A1_INV1 = 'C\'est la seconde fraction qu\'on inverse, pas la première.'
RED = 'reducedFraction'


def frac(num, den):
    return r'\dfrac{ {{eval:' + num + '}} }{ {{eval:' + den + '}} }'


def red(num, den):
    g = 'gcd(' + num + ',' + den + ')'
    return frac('(' + num + ')/' + g, '(' + den + ')/' + g)


S_SOM, D_SOM = 'a*d+c*b', 'b*d'
S_PRO, D_PRO = 'a*c', 'b*d'
S_QUO, D_QUO = 'a*d', 'b*c'
ajouter('A1-calculer-puis-rendre-irreductible', modele(
    'Calculer avec des fractions et donner un résultat irréductible', N_SIMP, '3-001', 3,
    [variation(r'Calcule et donne le résultat sous forme d\'une fraction irréductible.'
               '\n\n' r'$$\dfrac{ {{a}} }{ {{b}} }+\dfrac{ {{c}} }{ {{d}} }=?$$',
               [{'expectedAnswer': red(S_SOM, D_SOM), 'requiredForm': RED,
                 'expectedErrors': [erreur(frac('a+c', 'b+d'), M_A1_DEN, 'Dénominateurs additionnés')]}],
               [r'Au même dénominateur : $\dfrac{ {{a}} }{ {{b}} }+\dfrac{ {{c}} }{ {{d}} }'
                r'=\dfrac{ {{eval:a*d}} }{ {{eval:b*d}} }+\dfrac{ {{eval:c*b}} }{ {{eval:b*d}} }'
                r'=' + frac(S_SOM, D_SOM) + '$.',
                r'On simplifie par ${{eval:gcd(a*d+c*b,b*d)}}$ : $' + PRIM + '{' + red(S_SOM, D_SOM)
                + '}$.'],
               'Cherche un dénominateur commun, puis simplifie le résultat.',
               [var('b', '4|6|8|9|10|12'), var('d', '6|9|10|12|14|15'),
                var('a', '1..{{eval:b-1}}'), var('c', '1..{{eval:d-1}}')],
               ['b<d', 'mod(d,b)!=0', 'gcd(b,d)>1', 'gcd(a,b)==1', 'gcd(c,d)==1',
                'mod(a*d+c*b,b*d)!=0', 'gcd(a*d+c*b,b*d)>1']),
     variation(r'Calcule et donne le résultat sous forme d\'une fraction irréductible.'
               '\n\n' r'$$\dfrac{ {{a}} }{ {{b}} }\times\dfrac{ {{c}} }{ {{d}} }=?$$',
               [{'expectedAnswer': red(S_PRO, D_PRO), 'requiredForm': RED,
                 'expectedErrors': [erreur(red('a*d', 'b*c'), M_A1_INV2, 'Seconde fraction inversée')]}],
               [r'$\dfrac{ {{a}} }{ {{b}} }\times\dfrac{ {{c}} }{ {{d}} }'
                r'=\dfrac{ {{a}}\times{{c}} }{ {{b}}\times{{d}} }=' + frac(S_PRO, D_PRO) + '$.',
                r'On simplifie par ${{eval:gcd(a*c,b*d)}}$ : $' + PRIM + '{' + red(S_PRO, D_PRO)
                + '}$.'],
               'Avant de multiplier, cherche les facteurs communs à un numérateur et à un'
               ' dénominateur.',
               # Simplifications croisées construites : p divise a et d, q divise c et b
               [var('p', '2|3|5|7'), var('q', '2|3|5'), var('x', '1..4'), var('y', '1..4'),
                var('z', '1..5'), var('w', '1..4'), var('a', 'eval:p*x'), var('d', 'eval:p*y'),
                var('c', 'eval:q*z'), var('b', 'eval:q*w')],
               ['p!=q', 'gcd(a,b)==1', 'gcd(c,d)==1', 'c!=d', 'a!=b', 'mod(a*c,b*d)!=0',
                'mod(b*d,a*c)!=0']),
     variation(r'Calcule et donne le résultat sous forme d\'une fraction irréductible.'
               '\n\n' r'$$\dfrac{ {{a}} }{ {{b}} }\div\dfrac{ {{c}} }{ {{d}} }=?$$',
               [{'expectedAnswer': red(S_QUO, D_QUO), 'requiredForm': RED,
                 'expectedErrors': [erreur(red('a*c', 'b*d'), M_A1_MUL, 'Multiplié'),
                                    erreur(red('b*c', 'a*d'), M_A1_INV1, 'Première inversée')]}],
               [r'Diviser par $\dfrac{ {{c}} }{ {{d}} }$, c\'est multiplier par son inverse'
                r' $\dfrac{ {{d}} }{ {{c}} }$ : $\dfrac{ {{a}} }{ {{b}} }\times\dfrac{ {{d}} }{ {{c}} }'
                r'=' + frac(S_QUO, D_QUO) + '$.',
                r'On simplifie par ${{eval:gcd(a*d,b*c)}}$ : $' + PRIM + '{' + red(S_QUO, D_QUO)
                + '}$.'],
               'Par quoi remplace-t-on une division par une fraction ?',
               [var('a', '2..15'), var('b', '2..15'), var('c', '2..15'), var('d', '2..15')],
               ['gcd(a,b)==1', 'gcd(c,d)==1', 'c!=d', 'gcd(a*d,b*c)>1', 'mod(a*d,b*c)!=0',
                'mod(b*c,a*d)!=0'])],
    [spec('v0 : 5/6 + 7/15 = 13/10', 0, r'\frac{13}{10}', 'correct', {'a': 5, 'b': 6, 'c': 7, 'd': 15}),
     spec('Non simplifié : 117/90', 0, r'\frac{117}{90}', 'bad_form', {'a': 5, 'b': 6, 'c': 7, 'd': 15},
          violations=['form']),
     spec('Erreur : dénominateurs additionnés', 0, r'\frac{12}{21}', 'incorrect',
          {'a': 5, 'b': 6, 'c': 7, 'd': 15}, M_A1_DEN),
     spec('v1 : 14/15 × 25/21 = 10/9', 1, r'\frac{10}{9}', 'correct', {'p': 7, 'q': 5, 'x': 2, 'y': 3, 'z': 5, 'w': 3, 'a': 14, 'b': 15, 'c': 25, 'd': 21}),
     spec('Non simplifié : 350/315', 1, r'\frac{350}{315}', 'bad_form',
          {'p': 7, 'q': 5, 'x': 2, 'y': 3, 'z': 5, 'w': 3, 'a': 14, 'b': 15, 'c': 25, 'd': 21}, violations=['form']),
     spec('Erreur : seconde inversée', 1, r'\frac{98}{125}', 'incorrect',
          {'p': 7, 'q': 5, 'x': 2, 'y': 3, 'z': 5, 'w': 3, 'a': 14, 'b': 15, 'c': 25, 'd': 21}, M_A1_INV2),
     spec('v2 : 9/10 ÷ 3/4 = 6/5', 2, r'\frac{6}{5}', 'correct', {'a': 9, 'b': 10, 'c': 3, 'd': 4}),
     spec('Non simplifié : 36/30', 2, r'\frac{36}{30}', 'bad_form', {'a': 9, 'b': 10, 'c': 3, 'd': 4},
          violations=['form']),
     spec('Erreur : multiplié', 2, r'\frac{27}{40}', 'incorrect', {'a': 9, 'b': 10, 'c': 3, 'd': 4},
          M_A1_MUL),
     spec('Erreur : première inversée', 2, r'\frac{5}{6}', 'incorrect',
          {'a': 9, 'b': 10, 'c': 3, 'd': 4}, M_A1_INV1)],
    'Calculer une somme (dénominateurs quelconques), un produit, un quotient de fractions et donner'
    ' le résultat irréductible', delay=90))


# =============================================================================================
# F. Problèmes avec des fractions · Méthodes, 3-003
# =============================================================================================

# M7 — quelle opération
H_M7 = ('« Les … de » se traduit par une multiplication. Si c\'est le tout qu\'on cherche, il faut'
        ' revenir en arrière.')
ajouter('M7-methode-quelle-operation-avec-une-fraction', modele(
    'Méthode : quelle opération pour un problème de fractions', N_CALC, '3-003', 2,
    [choix(r'Un vélo coûte $360$ €. Sarah a déjà économisé les $\dfrac{2}{3}$ de ce prix. Quel'
           r' calcul donne la somme économisée ?',
           r'$360\times\dfrac{2}{3}$',
           [r'$360\div\dfrac{2}{3}$', r'$360+\dfrac{2}{3}$', r'$360-\dfrac{2}{3}$'],
           [r'« Les $\dfrac{2}{3}$ de $360$ » se calcule par $360\times\dfrac{2}{3}$.',
            r'$360\times\dfrac{2}{3}=240$ : Sarah a économisé $240$ €.'], H_M7),
     choix(r'Les $\dfrac{2}{5}$ d\'une ficelle mesurent $12$ m. Quel calcul donne la longueur de la'
           r' ficelle ?',
           r'$12\div\dfrac{2}{5}$',
           [r'$12\times\dfrac{2}{5}$', r'$12+\dfrac{2}{5}$', r'$12\times\dfrac{5}{5}$'],
           [r'Si $L$ est la longueur, $L\times\dfrac{2}{5}=12$ : on revient en arrière en'
            r' divisant par $\dfrac{2}{5}$.',
            r'$12\div\dfrac{2}{5}=12\times\dfrac{5}{2}=30$ : la ficelle mesure $30$ m.'], H_M7),
     choix(r'Une bouteille contient $\dfrac{3}{4}$ L de jus. On remplit des verres de'
           r' $\dfrac{1}{8}$ L. Quel calcul donne le nombre de verres ?',
           r'$\dfrac{3}{4}\div\dfrac{1}{8}$',
           [r'$\dfrac{3}{4}\times\dfrac{1}{8}$', r'$\dfrac{3}{4}-\dfrac{1}{8}$',
            r'$\dfrac{1}{8}\div\dfrac{3}{4}$'],
           [r'On cherche combien de fois $\dfrac{1}{8}$ L « tient » dans $\dfrac{3}{4}$ L :'
            r' c\'est une division.',
            r'$\dfrac{3}{4}\div\dfrac{1}{8}=\dfrac{3}{4}\times8=6$ : on remplit $6$ verres.'],
           'Combien de fois un petit verre « tient »-il dans la bouteille ?')],
    specs_choix(0, 'multiplier', ['diviser', 'ajouter', 'soustraire'])
    + specs_choix(1, 'diviser', ['multiplier', 'ajouter', 'fois 5/5'])
    + specs_choix(2, 'diviser', ['multiplier', 'soustraire', 'division inversée']),
    'Choisir l\'opération : fraction d\'une quantité (multiplier), retrouver le tout (diviser),'
    ' combien de parts (diviser)', cours=True, delay=45))

# M8 — une fraction du reste
H_M8 = 'La seconde fraction ne porte pas sur le tout, mais sur ce qui reste après la première.'
ajouter('M8-methode-une-fraction-du-reste', modele(
    'Méthode : prendre une fraction du reste', N_CALC, '3-003', 2,
    [choix(r'Tom dépense les $\dfrac{1}{4}$ de son argent, puis les $\dfrac{2}{3}$ de ce qui lui'
           r' reste. Pour trouver la fraction de son argent dépensée la seconde fois, par quoi'
           r' commencer ?',
           r'calculer la fraction qui reste : $1-\dfrac{1}{4}=\dfrac{3}{4}$, puis en prendre les'
           r' $\dfrac{2}{3}$',
           [r'calculer $\dfrac{1}{4}\times\dfrac{2}{3}$',
            r'calculer $\dfrac{2}{3}-\dfrac{1}{4}$',
            r'calculer $\dfrac{1}{4}+\dfrac{2}{3}$'],
           [r'Après la première dépense, il reste $1-\dfrac{1}{4}=\dfrac{3}{4}$ de l\'argent.',
            r'La seconde fois : $\dfrac{2}{3}$ de $\dfrac{3}{4}$, soit'
            r' $\dfrac{2}{3}\times\dfrac{3}{4}=\dfrac{1}{2}$ de l\'argent.'], H_M8),
     choix(r'Un fermier plante des tomates sur les $\dfrac{2}{5}$ de son champ, puis des salades'
           r' sur les $\dfrac{1}{2}$ du reste. Pour trouver la fraction du champ plantée de'
           r' salades, par quoi commencer ?',
           r'calculer la fraction qui reste : $1-\dfrac{2}{5}=\dfrac{3}{5}$, puis en prendre la'
           r' moitié',
           [r'calculer $\dfrac{2}{5}\times\dfrac{1}{2}$',
            r'calculer $\dfrac{1}{2}-\dfrac{2}{5}$',
            r'calculer $\dfrac{2}{5}+\dfrac{1}{2}$'],
           [r'Après les tomates, il reste $1-\dfrac{2}{5}=\dfrac{3}{5}$ du champ.',
            r'Les salades : $\dfrac{1}{2}\times\dfrac{3}{5}=\dfrac{3}{10}$ du champ.'], H_M8)],
    specs_choix(0, 'calculer le reste', ['produit des fractions', 'différence', 'somme'])
    + specs_choix(1, 'calculer le reste', ['produit des fractions', 'différence', 'somme']),
    'Une fraction du reste : calculer d\'abord la fraction qui reste (1 − a/b), puis en prendre la'
    ' fraction', cours=True, delay=45))

# M9 — les autres
H_M9 = 'Le tout, c\'est $1$ : toutes les parts réunies.'
ajouter('M9-methode-la-part-des-autres', modele(
    'Méthode : la fraction qui reste pour « les autres »', N_CALC, '3-003', 2,
    [choix(r'Dans un club, $\dfrac{1}{3}$ des membres font du tennis, $\dfrac{2}{5}$ du judo, et'
           r' les autres de la natation. Quel calcul donne la fraction des membres qui font de la'
           r' natation ?',
           r'$1-\left(\dfrac{1}{3}+\dfrac{2}{5}\right)$',
           [r'$\dfrac{1}{3}+\dfrac{2}{5}$', r'$\dfrac{1}{3}\times\dfrac{2}{5}$',
            r'$\dfrac{2}{5}-\dfrac{1}{3}$'],
           [r'Tous les membres, c\'est $1$. Les autres : $1$ moins les parts connues.',
            r'$1-\left(\dfrac{5}{15}+\dfrac{6}{15}\right)=1-\dfrac{11}{15}=\dfrac{4}{15}$.'], H_M9),
     choix(r'Un gâteau est partagé : Léa en mange $\dfrac{1}{4}$, Sam $\dfrac{1}{6}$, et le reste'
           r' est gardé pour demain. Quel calcul donne la fraction gardée ?',
           r'$1-\left(\dfrac{1}{4}+\dfrac{1}{6}\right)$',
           [r'$\dfrac{1}{4}+\dfrac{1}{6}$', r'$1-\dfrac{1}{4}\times\dfrac{1}{6}$',
            r'$\dfrac{1}{4}-\dfrac{1}{6}$'],
           [r'Le gâteau entier, c\'est $1$. On retire les parts mangées.',
            r'$1-\left(\dfrac{3}{12}+\dfrac{2}{12}\right)=1-\dfrac{5}{12}=\dfrac{7}{12}$.'], H_M9)],
    specs_choix(0, '1 moins la somme', ['somme', 'produit', 'différence'])
    + specs_choix(1, '1 moins la somme', ['somme', '1 moins le produit', 'différence']),
    'La part des autres : 1 moins la somme des fractions données', cours=True, delay=45))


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
