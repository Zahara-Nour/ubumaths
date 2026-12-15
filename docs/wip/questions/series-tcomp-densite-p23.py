"""Écrit les modèles neufs W8 à W13 du chantier series-tcomp-densite (Terminale maths complémentaires,
chapitre Lois à densité, parties 2 et 3) dans scripts/questions/tcomp-series-densite/.

Phase 0 : docs/wip/series-tcomp-densite-progress.md, section « Lot des modèles : phase 0 », W8 à W13.
W1 à W7 sont écrits par series-tcomp-densite-p1.py, dans le même dossier : ce script ne touche qu'aux fichiers
w08-… à w13-….

Formes : Cours = carte (`courseCard`, modèle à part) ou choix simple ; Problèmes (W8, W11) = une case à écriture
par variation, trois erreurs prévues par case ; Algorithmes (W12, W13) = programmes Python, cases à écriture
(trois erreurs prévues) et choix. Les choix n'ont pas d'erreur prévue (le générateur le refuse) : le piège de
chaque option est dit dans la correction. Un coup de pouce par variation.

Erreurs prévues : chaque variation tirée est parcourue ici sur TOUS ses tirages (`parcourir`) : aucune erreur
n'égale la bonne réponse ni une autre erreur de la même case (valeurs arrondies comprises). Les coïncidences
sont écartées par les conditions de la variation.

Usage : python3 docs/wip/questions/series-tcomp-densite-p23.py scripts/questions/tcomp-series-densite
"""
import itertools
import json
import math
import os
import re
import sys

DOSSIER = sys.argv[1]

# ---------------------------------------------------------------------------------------------
# Briques (comme docs/wip/questions/series-tcomp-integration.py)
# ---------------------------------------------------------------------------------------------

# Messages d'erreur tels que la résolution les réécrit (sortie « obtenu » de question:specs) : les specs
# attendent cette forme.
REECRIT = {}


def resoudre(message, variables):
    """Message tel que le résout le générateur pour les variables de la spec ({{x}} et {{eval:…}} entiers)."""
    v = variables or {}

    def valeur(m):
        x = eval(m.group(1), {}, dict(v))
        return str(int(x)) if float(x).is_integer() else str(x)
    message = re.sub(r'\{\{eval:([^}]*)\}\}', valeur, message)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(v[m.group(1)]), message)


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        message = resoudre(message, variables)
        expected['expectedErrorMessage'] = REECRIT.get(message, message)
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, shared=None, delay=30, options=None):
    opts = dict(options or {})
    if cours:
        opts['courseQuestion'] = True
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, decimales=None):
    c = {'expectedAnswer': attendue}
    if decimales is not None:
        c['precision'] = {'type': 'decimal', 'digits': decimales}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def arrondi(x, n):
    """Arrondi au plus proche, moitié vers le haut (comme `round` de l'eval)."""
    return math.floor(x * 10 ** n + 0.5) / 10 ** n


def parcourir(nom, domaines, condition, juste, erreurs):
    """Garde : sur chaque tirage qui passe les conditions, aucune erreur prévue n'égale la bonne réponse, ni
    une autre erreur. `domaines` : {variable: valeurs} ; `juste`, `erreurs` : fonctions du tirage."""
    noms = list(domaines)
    n = 0
    for valeurs in itertools.product(*(domaines[k] for k in noms)):
        t = dict(zip(noms, valeurs))
        if not condition(t):
            continue
        n += 1
        vals = [juste(t)] + [f(t) for f in erreurs]
        for i, a in enumerate(vals):
            for b in vals[i + 1:]:
                assert abs(a - b) > 1e-9, f'{nom} : deux réponses égales ({a}) pour {t}'
    assert n > 0, f'{nom} : aucun tirage'
    return n


def fr(x):
    """Nombre écrit à la française pour une spec (virgule en {,})."""
    s = repr(x) if isinstance(x, float) else str(x)
    if s.endswith('.0'):
        s = s[:-2]
    return s.replace('.', '{,}')


N_UNIF = 'Probabilités > Autres lois > loi uniforme continue'
N_EXPO = 'Probabilités > Autres lois > loi exponentielle'

MODELES = []
TIRAGES = {}


def ajouter(nom, m):
    MODELES.append((nom, m))


P0 = r'\textcolor{{{color:primary.0}}}{'
UNIF = {'options': {'constraints': {'spaces': 'off'}}, 'shared': {'blankDefaults': {'acceptDecimal': True}}}

# =============================================================================================
# W8 — Problème : temps d'attente et loi uniforme
# =============================================================================================

# v0 : bus toutes les N minutes, P(X > s) = (N − s)/N
D8_0 = {'N': [10, 12, 15, 20, 30], 's': range(1, 30)}
C8_0 = lambda t: t['s'] <= t['N'] - 1 and 2 * t['s'] != t['N'] and t['N'] * (t['N'] - t['s']) != 60 * t['s']
TIRAGES['W8 v0'] = parcourir('W8 v0', D8_0, C8_0, lambda t: (t['N'] - t['s']) / t['N'],
                             [lambda t: t['s'] / t['N'], lambda t: t['N'] - t['s'],
                              lambda t: (t['N'] - t['s']) / 60])
# v1 : retard uniforme sur [0 ; 20], P(c ⩽ X ⩽ d) = (d − c)/20
D8_1 = {'c': range(2, 10), 'd': range(5, 19)}
C8_1 = lambda t: t['d'] >= t['c'] + 3 and t['d'] - t['c'] != 10 and t['c'] != 2 * t['d'] - 20
TIRAGES['W8 v1'] = parcourir('W8 v1', D8_1, C8_1, lambda t: (t['d'] - t['c']) / 20,
                             [lambda t: t['d'] / 20, lambda t: t['d'] - t['c'],
                              lambda t: 1 - (t['d'] - t['c']) / 20])
# v2 : arrivée entre 8 h et 8 h 30, P(X < k) = k/30
D8_2 = {'k': range(10, 29)}
C8_2 = lambda t: t['k'] not in (15, 20)
TIRAGES['W8 v2'] = parcourir('W8 v2', D8_2, C8_2, lambda t: t['k'] / 30,
                             [lambda t: (30 - t['k']) / 30, lambda t: t['k'] / 60, lambda t: t['k']])
# v3 : attente moyenne m → loi uniforme sur [0 ; 2m], P(X > t) = (2m − t)/(2m)
D8_3 = {'m': range(3, 13), 't': range(1, 12)}
C8_3 = lambda t: t['t'] <= t['m'] - 1 and 3 * t['t'] != 2 * t['m']
TIRAGES['W8 v3'] = parcourir('W8 v3', D8_3, C8_3, lambda t: (2 * t['m'] - t['t']) / (2 * t['m']),
                             [lambda t: (t['m'] - t['t']) / t['m'], lambda t: t['t'] / (2 * t['m']),
                              lambda t: 2 * t['m'] - t['t']])

M8_0C = (r"Tu as calculé la probabilité d'attendre **moins** de ${{s}}$ minutes. Attendre plus de ${{s}}$ minutes,"
         r" c'est l'intervalle qui va de ${{s}}$ à ${{N}}$.")
M8_0L = (r"Tu as donné la longueur de l'intervalle, pas une probabilité : divise-la par la longueur totale,"
         r" ${{N}}$ minutes.")
M8_0H = (r"Tu as divisé par $60$, comme si l'attente durait au plus une heure. Le bus passe toutes les ${{N}}$"
         r" minutes : l'attente est entre $0$ et ${{N}}$ minutes.")
M8_1D = (r"Tu as divisé ${{d}}$ par $20$, comme si l'intervalle partait de $0$. On divise la longueur de"
         r" l'intervalle, de ${{c}}$ à ${{d}}$, par $20$.")
M8_1L = r"Tu as donné la longueur de l'intervalle, pas une probabilité : divise-la par la longueur totale, $20$."
M8_1C = (r"Tu as calculé la probabilité que le retard ne soit **pas** entre ${{c}}$ et ${{d}}$ minutes : c'est"
         r" l'événement contraire.")
M8_2C = (r"Tu as calculé la probabilité d'arriver **après** 8 h {{k}}. Arriver avant 8 h {{k}}, c'est arriver dans"
         r" les ${{k}}$ premières minutes.")
M8_2H = (r"Tu as divisé par $60$, comme si Nora arrivait entre 8 h et 9 h. Elle arrive dans une demi-heure :"
         r" divise par $30$.")
M8_2L = (r"Tu as donné une durée, ${{k}}$ minutes, pas une probabilité : divise-la par la longueur de"
         r" l'intervalle, $30$ minutes.")
M8_3M = (r"Tu as pris la loi uniforme sur $[0\,;{{m}}]$. Le temps moyen est le **milieu** de l'intervalle : l'attente"
         r" va de $0$ à ${{eval:2*m}}$ minutes.")
M8_3C = (r"Tu as calculé la probabilité d'attendre **moins** de ${{t}}$ minutes : c'est l'événement contraire.")
M8_3L = (r"Tu as donné la longueur de l'intervalle, pas une probabilité : divise-la par la longueur totale,"
         r" ${{eval:2*m}}$ minutes.")

H8_UNIF = "Le temps prend n'importe quelle valeur d'un intervalle, aucune n'étant privilégiée : quelle loi ? Une probabilité est alors un rapport de longueurs."

v_w8 = [
    variation(r"Un bus passe à un arrêt toutes les ${{N}}$ minutes, à intervalles réguliers. Léo arrive à l'arrêt à"
              r" un instant pris au hasard, sans connaître les horaires. On note $X$ son temps d'attente, en"
              r" minutes.\n\nQuelle est la probabilité que Léo attende plus de ${{s}}$ minutes ?\n\n"
              r"$P(X>{{s}})=?$",
              [case('{{eval:(N-s)/N}}', [erreur('{{eval:s/N}}', M8_0C, 'Événement contraire'),
                                         erreur('{{eval:N-s}}', M8_0L, 'Longueur sans division'),
                                         erreur('{{eval:(N-s)/60}}', M8_0H, 'Divisé par 60 (heure)')])],
              [r"Léo arrive au hasard : son attente $X$ prend n'importe quelle valeur entre $0$ et ${{N}}$ minutes,"
               r" aucune n'étant privilégiée. $X$ suit la **loi uniforme** sur $[0\,;{{N}}]$.",
               r"Attendre plus de ${{s}}$ minutes, c'est l'intervalle $]{{s}}\,;{{N}}]$, de longueur ${{eval:N-s}}$ :"
               r" $P(X>{{s}})=\dfrac{ {{N}}-{{s}} }{ {{N}}-0 }=" + P0 + r"{{eval:(N-s)/N}}}$."],
              H8_UNIF,
              [var('N', '10|12|15|20|30'), var('s', '1..{{eval:N-1}}')],
              ['2*s != N', 'N*(N-s) != 60*s']),
    variation(r"Le retard d'un train, en minutes, peut prendre n'importe quelle valeur entre $0$ et $20$, sans"
              r" qu'aucune ne soit privilégiée. On note $X$ ce retard.\n\nQuelle est la probabilité que le retard"
              r" soit compris entre ${{c}}$ et ${{d}}$ minutes ?\n\n$P({{c}}\leqslant X\leqslant {{d}})=?$",
              [case('{{eval:(d-c)/20}}', [erreur('{{eval:d/20}}', M8_1D, 'd/b au lieu de (d − c)/(b − a)'),
                                          erreur('{{eval:d-c}}', M8_1L, 'Longueur sans division'),
                                          erreur('{{eval:1-(d-c)/20}}', M8_1C, 'Événement contraire')])],
              [r"$X$ suit la **loi uniforme** sur $[0\,;20]$.",
               r"$P({{c}}\leqslant X\leqslant {{d}})=\dfrac{ {{d}}-{{c}} }{ 20-0 }=" + P0
               + r"{{eval:(d-c)/20}}}$ : la longueur de l'intervalle sur la longueur totale."],
              H8_UNIF,
              [var('c', '2..9'), var('d', '{{eval:c+3}}..18')],
              ['d - c != 10', 'c != 2*d - 20']),
    variation(r"Nora arrive à la gare à un instant pris au hasard entre 8 h et 8 h 30. On note $X$ le nombre de"
              r" minutes écoulées depuis 8 h à son arrivée.\n\nQuelle est la probabilité que Nora arrive avant"
              r" 8 h {{k}} ?\n\n$P(X<{{k}})=?$",
              [case('{{eval:k/30}}', [erreur('{{eval:(30-k)/30}}', M8_2C, 'Événement contraire'),
                                      erreur('{{eval:k/60}}', M8_2H, 'Minutes et heures mélangées'),
                                      erreur('{{k}}', M8_2L, 'Longueur sans division')])],
              [r"Entre 8 h et 8 h 30, il s'écoule $30$ minutes : $X$ suit la **loi uniforme** sur $[0\,;30]$.",
               r"Arriver avant 8 h {{k}}, c'est $X<{{k}}$, l'intervalle $[0\,;{{k}}[$ :"
               r" $P(X<{{k}})=\dfrac{ {{k}}-0 }{ 30-0 }=" + P0 + r"{{eval:k/30}}}$."],
              "Compte les minutes depuis 8 h : sur quel intervalle X prend-il ses valeurs ?",
              [var('k', '10..28')],
              ['k != 15', 'k != 20']),
    variation(r"À un guichet, le temps d'attente $X$, en minutes, suit une loi uniforme sur un intervalle"
              r" $[0\,;b]$. Le temps d'attente moyen est de ${{m}}$ minutes.\n\nQuelle est la probabilité"
              r" d'attendre plus de ${{t}}$ minutes ?\n\n$P(X>{{t}})=?$",
              [case('{{eval:(2*m-t)/(2*m)}}', [erreur('{{eval:(m-t)/m}}', M8_3M, 'Loi sur [0 ; moyenne]'),
                                               erreur('{{eval:t/(2*m)}}', M8_3C, 'Événement contraire'),
                                               erreur('{{eval:2*m-t}}', M8_3L, 'Longueur sans division')])],
              [r"Pour la loi uniforme sur $[0\,;b]$, $E(X)=\dfrac{0+b}{2}$ : le temps moyen est le milieu de"
               r" l'intervalle. Donc $\dfrac{b}{2}={{m}}$, $b={{eval:2*m}}$.",
               r"$P(X>{{t}})=\dfrac{ {{eval:2*m}}-{{t}} }{ {{eval:2*m}} }=" + P0 + r"{{eval:(2*m-t)/(2*m)}}}$.",
               r"Remarque : attendre plus que le temps moyen, c'est la moitié droite de l'intervalle :"
               r" $P(X>{{m}})=\dfrac{1}{2}$, quel que soit l'intervalle."],
              "Le temps moyen d'une loi uniforme est le milieu de l'intervalle : trouve d'abord b.",
              [var('m', '3..12'), var('t', '1..{{eval:m-1}}')],
              ['3*t != 2*m']),
]
s_w8 = [
    spec('Bus toutes les 15 min, plus de 10 min', 0, r'\frac{1}{3}', 'correct', {'N': 15, 's': 10}),
    spec('Événement contraire', 0, r'\frac{2}{3}', 'incorrect', {'N': 15, 's': 10}, M8_0C),
    spec('Longueur sans division', 0, '5', 'incorrect', {'N': 15, 's': 10}, M8_0L),
    spec('Divisé par 60', 0, r'\frac{1}{12}', 'incorrect', {'N': 15, 's': 10}, M8_0H),
    spec('Retard entre 5 et 10 min', 1, '0{,}25', 'correct', {'c': 5, 'd': 10}),
    spec('Retard : fraction', 1, r'\frac{1}{4}', 'correct', {'c': 5, 'd': 10}),
    spec('d/b', 1, '0{,}5', 'incorrect', {'c': 5, 'd': 10}, M8_1D),
    spec('Longueur sans division', 1, '5', 'incorrect', {'c': 5, 'd': 10}, M8_1L),
    spec('Événement contraire', 1, '0{,}75', 'incorrect', {'c': 5, 'd': 10}, M8_1C),
    spec('Avant 8 h 10', 2, r'\frac{1}{3}', 'correct', {'k': 10}),
    spec('Événement contraire', 2, r'\frac{2}{3}', 'incorrect', {'k': 10}, M8_2C),
    spec('Divisé par 60', 2, r'\frac{1}{6}', 'incorrect', {'k': 10}, M8_2H),
    spec('Longueur sans division', 2, '10', 'incorrect', {'k': 10}, M8_2L),
    spec('Moyenne 5 min, plus de 2 min', 3, r'\frac{4}{5}', 'correct', {'m': 5, 't': 2}),
    spec('Moyenne 5 min : 0,8', 3, '0{,}8', 'correct', {'m': 5, 't': 2}),
    spec('Loi sur [0 ; moyenne]', 3, r'\frac{3}{5}', 'incorrect', {'m': 5, 't': 2}, M8_3M),
    spec('Événement contraire', 3, r'\frac{1}{5}', 'incorrect', {'m': 5, 't': 2}, M8_3C),
    spec('Longueur sans division', 3, '8', 'incorrect', {'m': 5, 't': 2}, M8_3L),
]
ajouter('w08-probleme-temps-d-attente-et-loi-uniforme', modele(
    "Problème : temps d'attente et loi uniforme", N_UNIF, 'TCOMP-315', 3, v_w8, s_w8,
    "Modéliser une attente par une loi uniforme : bus toutes les N min, P(attendre plus de s min) ; retard uniforme"
    " sur [0 ; 20], P(c ⩽ X ⩽ d) ; arrivée entre 8 h et 8 h 30, P(avant 8 h k) ; attente moyenne → intervalle →"
    " probabilité", delay=150, **UNIF))

# =============================================================================================
# W9 — Carte : la loi exponentielle
# =============================================================================================

COURBE_EXPO = ("```courbe\nx: -1 ; 8\ny: -0,25 ; 0,75\ngrille: 1 ; 0,25\n"
               "f(x) = 0.5*exp(-0.5*x) sur [0 ; 8]   bleu   nom=C_f\n"
               "axes: x = x ; y = densité\ntaille: petite\n"
               "description: Densité de la loi exponentielle de paramètre 0,5 : courbe décroissante sur [0 ; 8],"
               " qui part du point (0 ; 0,5) et se rapproche de l'axe des abscisses.\n```")
VERSO_W9 = [
    r"$X$ suit la **loi exponentielle** de paramètre $\lambda>0$ : sa densité est $f(x)=\lambda e^{-\lambda x}$"
    r" sur $[0\,;+\infty[$. La courbe part du point $(0\,;\lambda)$ et décroît vers $0$ ; l'aire totale sous"
    r" la courbe vaut $1$." '\n\n' + COURBE_EXPO,
    r"Fonction de répartition : $P(X\leqslant x)=\displaystyle\int_0^x\lambda e^{-\lambda t}\,\mathrm{d}t"
    r"=1-e^{-\lambda x}$ pour $x\geqslant0$.",
    r"Probabilité de dépasser $t$ : $P(X>t)=1-P(X\leqslant t)=e^{-\lambda t}$ (c'est l'exponentielle **seule**).",
    r"Espérance : $E(X)=\dfrac{1}{\lambda}$. Plus $\lambda$ est grand, plus les durées sont courtes en moyenne.",
    r"**Absence de mémoire** : pour tous $s,t\geqslant0$, $P_{(X>s)}(X>s+t)=P(X>t)$. Un appareil qui a déjà"
    r" fonctionné $s$ ans a la même probabilité de durer encore $t$ ans qu'un appareil neuf.",
    r"Exemple : $\lambda=0{,}5$. $P(X\leqslant2)=1-e^{-1}$, $P(X>2)=e^{-1}$, $E(X)=2$ ; et"
    r" $P_{(X>3)}(X>5)=P(X>2)=e^{-1}$."]
ajouter('w09-cours-carte-la-loi-exponentielle', modele(
    'Cours : la loi exponentielle (carte)', N_EXPO, 'TCOMP-312', 1,
    [carte_v(r"$X$ suit la loi exponentielle de paramètre $\lambda>0$. Quelle est sa densité ? Que valent"
             r" $P(X\leqslant x)$, $P(X>t)$ et $E(X)$ ? Qu'appelle-t-on l'absence de mémoire ?", VERSO_W9,
             "Pars de la densité, puis intègre-la de 0 à x."),
     carte_v(r"La durée de vie $X$ d'un appareil, en années, suit la loi exponentielle de paramètre"
             r" $\lambda=0{,}5$. Que valent $P(X\leqslant2)$, $P(X>2)$ et $E(X)$ ? L'appareil a déjà $3$ ans :"
             r" quelle est la probabilité qu'il dure encore $2$ ans ?", VERSO_W9,
             "Pour la dernière question, pense à l'absence de mémoire.")],
    [], "Carte de cours : densité λe^(−λx) sur [0 ; +∞[ (courbe décroissante) ; P(X ⩽ x) = 1 − e^(−λx) ;"
    " P(X > t) = e^(−λt) ; E(X) = 1/λ ; absence de mémoire ; exemple λ = 0,5", cours=True, carte=True))

# =============================================================================================
# W10 — Cours : la loi exponentielle (choix)
# =============================================================================================

EXP_X = r"$X$ suit la loi exponentielle de paramètre $\lambda>0$."
ajouter('w10-cours-la-loi-exponentielle-choix', modele(
    'Cours : la loi exponentielle (choix)', N_EXPO, 'TCOMP-376', 1,
    [choix(EXP_X + r" Son espérance $E(X)$ vaut :",
           r"$\dfrac{1}{\lambda}$",
           [r"$\lambda$", r"$\dfrac{1}{\lambda^2}$", r"$e^{-\lambda}$"],
           [r"Pour la loi exponentielle de paramètre $\lambda$, $E(X)=\displaystyle\lim_{x\to+\infty}"
            r"\int_0^x t\,\lambda e^{-\lambda t}\,\mathrm{d}t=\dfrac{1}{\lambda}$.",
            r"Le piège : $E(X)=\lambda$. Un paramètre $\lambda=0{,}5$ par an donne une durée moyenne de $2$ ans,"
            r" pas $0{,}5$ an ; $\dfrac{1}{\lambda^2}$ est la variance, pas l'espérance."],
           r"Avec $\lambda=0{,}5$ panne par an en moyenne, combien d'années dure un appareil en moyenne ?"),
     choix(EXP_X + r" La propriété d'**absence de mémoire** dit que, pour tous réels $s\geqslant0$ et"
           r" $t\geqslant0$ :",
           r"$P_{(X>s)}(X>s+t)=P(X>t)$",
           [r"$P_{(X>s)}(X>s+t)=P(X>s+t)$",
            r"$P(X>s+t)=P(X>s)+P(X>t)$",
            r"$P_{(X>s)}(X>s+t)=P(X>s)\times P(X>t)$"],
           [r"Sachant qu'il a déjà duré $s$, la probabilité de durer encore $t$ est celle d'un neuf :"
            r" $P_{(X>s)}(X>s+t)=P(X>t)$. L'âge déjà atteint ne compte pas.",
            r"Le piège : oublier la condition, $P(X>s+t)$ ; c'est un produit qui relie les trois :"
            r" $P(X>s+t)=P(X>s)\times P(X>t)$, la probabilité **conditionnelle**, elle, vaut $P(X>t)$."],
           r"Un appareil a déjà fonctionné $s$ ans : dure-t-il encore $t$ ans aussi souvent qu'un neuf ?"),
     choix(r"Deux composants ont des durées de vie, en années, qui suivent des lois exponentielles : de paramètre"
           r" $\lambda_1=0{,}2$ pour le composant A, de paramètre $\lambda_2=0{,}5$ pour le composant B. Lequel"
           r" dure le plus longtemps en moyenne ?",
           r"le composant A : il dure $5$ ans en moyenne, contre $2$ ans pour B",
           [r"le composant B, car son paramètre est plus grand",
            r"ils durent autant en moyenne, car ils suivent tous deux une loi exponentielle",
            r"on ne peut pas savoir sans connaître une durée $t$"],
           [r"$E(X)=\dfrac{1}{\lambda}$ : $\dfrac{1}{0{,}2}=5$ ans pour A et $\dfrac{1}{0{,}5}=2$ ans pour B.",
            r"Le piège : croire qu'un plus grand $\lambda$ donne une plus longue durée. $\lambda$ est un taux de"
            r" panne : plus il est grand, plus les durées sont **courtes** en moyenne."],
           r"Calcule la durée moyenne de chaque composant avec $E(X)=\dfrac{1}{\lambda}$."),
     choix(EXP_X + r" Pour tout réel $t\geqslant0$, $P(X>t)$ vaut :",
           r"$e^{-\lambda t}$",
           [r"$1-e^{-\lambda t}$", r"$\lambda e^{-\lambda t}$", r"$e^{\lambda t}$"],
           [r"$P(X\leqslant t)=1-e^{-\lambda t}$, donc $P(X>t)=1-P(X\leqslant t)=e^{-\lambda t}$.",
            r"Le piège : $1-e^{-\lambda t}$ est $P(X\leqslant t)$, la probabilité contraire ; $\lambda e^{-\lambda t}$"
            r" est la valeur de la densité, pas une probabilité ; $e^{\lambda t}$ dépasse $1$."],
           r"Commence par $P(X\leqslant t)$, puis passe à l'événement contraire.")],
    specs_choix(0, '1/λ', ['λ', '1/λ²', 'e^(−λ)'])
    + specs_choix(1, 'P(X > t)', ['P(X > s + t)', 'somme', 'produit'])
    + specs_choix(2, 'composant A', ['composant B', 'autant', 'on ne peut pas savoir'])
    + specs_choix(3, 'e^(−λt)', ['1 − e^(−λt)', 'λe^(−λt)', 'e^(λt)']),
    "Choix : E(X) = 1/λ (pas λ) ; absence de mémoire ; λ plus grand → durées plus courtes ; P(X > t) = e^(−λt)"
    " (pas 1 − e^(−λt))", cours=True, delay=30))

# =============================================================================================
# W11 — Problème : durée de vie et loi exponentielle
# =============================================================================================

LN2 = math.log(2)
# v0 : durée moyenne M → λ = 1/M
D11_0 = {'M': [200, 250, 400, 500, 800, 1000, 1250, 2000, 2500, 4000, 5000]}
TIRAGES['W11 v0'] = parcourir('W11 v0', D11_0, lambda t: True, lambda t: 1 / t['M'],
                              [lambda t: t['M'], lambda t: 10 / t['M'], lambda t: 1 / (10 * t['M'])])
# v1 : demi-vie, λ = 1/n → t = n ln 2
D11_1 = {'n': [2, 4, 5, 10, 20, 25, 50, 100]}
TIRAGES['W11 v1'] = parcourir('W11 v1', D11_1, lambda t: True, lambda t: t['n'] * LN2,
                              [lambda t: LN2 / t['n'], lambda t: -t['n'] * LN2, lambda t: t['n']])


# v2 : P(X > t) = p → λ = −ln(p)/t, arrondi au millième
def bien_arrondi(x, n):
    """Comme les conditions de la variation : pas trop près d'une moitié, dernier chiffre non nul."""
    y = x * 10 ** n
    return abs(y - math.floor(y) - 0.5) > 0.05 and math.floor(y + 0.5) % 10 != 0


D11_2 = {'pp': [55, 60, 65, 70, 75, 80, 85, 90, 95], 't': range(2, 7)}
C11_2 = lambda t: bien_arrondi(-math.log(t['pp'] / 100) / t['t'], 3)
TIRAGES['W11 v2'] = parcourir(
    'W11 v2', D11_2, C11_2, lambda t: arrondi(-math.log(t['pp'] / 100) / t['t'], 3),
    [lambda t: arrondi(math.log(t['pp'] / 100) / t['t'], 3),
     lambda t: arrondi(-math.log(1 - t['pp'] / 100) / t['t'], 3),
     lambda t: arrondi(-math.log(t['pp'] / 100) * t['t'], 3)])
# v3 : durée médiane d'un composant de durée moyenne M : M ln 2, arrondie à l'unité
D11_3 = {'M': [500, 800, 1000, 1200, 1500, 2000, 2500, 3000, 4000, 5000]}
C11_3 = lambda t: abs(t['M'] * LN2 - math.floor(t['M'] * LN2) - 0.5) > 0.05
TIRAGES['W11 v3'] = parcourir('W11 v3', D11_3, C11_3, lambda t: arrondi(t['M'] * LN2, 0),
                              [lambda t: t['M'], lambda t: t['M'] / 2, lambda t: -arrondi(t['M'] * LN2, 0)])
# v4 : durée moyenne m entre deux appels → P(X ⩽ 2) = 1 − exp(−2/m), arrondie au centième
D11_4 = {'m': range(3, 11)}
C11_4 = lambda t: bien_arrondi(1 - math.exp(-2 / t['m']), 2)
TIRAGES['W11 v4'] = parcourir(
    'W11 v4', D11_4, C11_4, lambda t: arrondi(1 - math.exp(-2 / t['m']), 2),
    [lambda t: arrondi(math.exp(-2 / t['m']), 2),
     lambda t: arrondi(1 - math.exp(-2 * t['m']), 2),
     lambda t: arrondi(math.exp(-2 / t['m']) / t['m'], 2)])

M11_0E = (r"Tu as pris $\lambda$ égal à la durée moyenne. Pour la loi exponentielle, la durée moyenne vaut"
          r" $\dfrac{1}{\lambda}$ : $\lambda$ est l'inverse de la durée moyenne.")
M11_0G = (r"La virgule est mal placée : ta valeur est $10$ fois trop grande. Vérifie que $\lambda$ multiplié par la"
          r" durée moyenne donne $1$.")
M11_0P = (r"La virgule est mal placée : ta valeur est $10$ fois trop petite. Vérifie que $\lambda$ multiplié par la"
          r" durée moyenne donne $1$.")
M11_1L = (r"Tu as multiplié $\lambda$ par $\ln(2)$. De $\lambda t=\ln(2)$, on tire $t$ en **divisant** $\ln(2)$ par"
          r" $\lambda$.")
M11_1S = (r"Ta durée est négative : le signe s'est perdu. $\ln\left(\dfrac{1}{2}\right)=-\ln(2)$, et les deux"
          r" signes moins se simplifient.")
M11_1M = (r"Tu as donné la durée moyenne $\dfrac{1}{\lambda}$. La demi-vie est la durée $t$ telle que"
          r" $P(X\leqslant t)=\dfrac{1}{2}$ : elle est plus courte que la moyenne.")
M11_2S = (r"Ta valeur de $\lambda$ est négative : il manque le signe moins. Comme $p < 1$, $\ln(p)$ est négatif, et"
          r" $\lambda=-\dfrac{\ln(p)}{t}$ est positif.")
M11_2C = (r"Tu as écrit que $1$ moins l'exponentielle de $-\lambda t$ vaut $p$ : c'est la probabilité de tomber en"
          r" panne **avant** $t$. Ici, la probabilité de fonctionner encore au bout de $t$ ans est l'exponentielle de $-\lambda t$ seule.")
M11_2T = (r"Tu as multiplié par la durée au lieu de diviser : de $-\lambda t=\ln(p)$, on tire $\lambda$ en divisant"
          r" par $t$.")
M11_3M = (r"Tu as donné la durée moyenne. La durée médiane est la durée $t$ telle que $P(X\leqslant t)=\dfrac{1}{2}$ :"
          r" pour la loi exponentielle, elle n'est pas égale à la moyenne.")
M11_3D = (r"Tu as pris la moitié de la durée moyenne, comme pour une loi uniforme sur $[0\,;b]$. Ici, résous"
          r" $P(X\leqslant t)=\dfrac{1}{2}$ avec la loi exponentielle.")
M11_3S = (r"Ta durée est négative : le signe s'est perdu. $\ln\left(\dfrac{1}{2}\right)=-\ln(2)$, et les deux"
          r" signes moins se simplifient.")
M11_4C = (r"Tu as calculé la probabilité que l'attente **dépasse** $2$ minutes, l'exponentielle seule. Ici,"
          r" $P(X\leqslant2)$ est $1$ moins cette exponentielle.")
M11_4E = (r"Tu as pris $\lambda$ égal à la durée moyenne. La durée moyenne vaut $\dfrac{1}{\lambda}$ :"
          r" $\lambda$ est l'inverse de la durée moyenne.")
M11_4D = (r"Tu as calculé la valeur de la densité en $2$, pas une probabilité. $P(X\leqslant2)$ est l'aire sous la"
          r" densité entre $0$ et $2$.")

H11_EXPO = r"Pour la loi exponentielle de paramètre $\lambda$ : $P(X\leqslant t)=1-e^{-\lambda t}$ et $E(X)=\dfrac{1}{\lambda}$."

v_w11 = [
    variation(r"La durée de vie $X$, en heures, d'une ampoule suit une loi exponentielle. Le fabricant annonce une"
              r" durée de vie moyenne de ${{M}}$ heures.\n\nQuel est le paramètre $\lambda$ de cette loi ?\n\n"
              r"$\lambda=?$",
              [case('{{eval:1/M}}', [erreur('{{M}}', M11_0E, 'λ = E(X)'),
                                     erreur('{{eval:10/M}}', M11_0G, 'Virgule décalée (× 10)'),
                                     erreur('{{eval:1/(10*M)}}', M11_0P, 'Virgule décalée (÷ 10)')])],
              [r"Pour la loi exponentielle de paramètre $\lambda$, $E(X)=\dfrac{1}{\lambda}$, donc"
               r" $\lambda=\dfrac{1}{E(X)}$.",
               r"$\lambda=\dfrac{1}{ {{M}} }=" + P0 + r"{{eval:1/M;d}}}$."],
              r"Relie la durée moyenne $E(X)$ au paramètre $\lambda$.",
              [var('M', '200|250|400|500|800|1000|1250|2000|2500|4000|5000')]),
    variation(r"La durée de vie $X$, en années, d'un atome radioactif suit la loi exponentielle de paramètre"
              r" $\lambda={{eval:1/n;d}}$. La **demi-vie** est la durée $t$ telle que $P(X\leqslant t)=\dfrac{1}{2}$"
              r" : au bout de cette durée, la moitié des atomes s'est désintégrée.\n\nDonne la valeur exacte de la"
              r" demi-vie, en années.\n\n$t=?$",
              [case(r'{{n}}\ln(2)', [erreur(r'\frac{\ln(2)}{{{n}}}', M11_1L, 'λ ln 2 au lieu de ln 2/λ'),
                                     erreur(r'-{{n}}\ln(2)', M11_1S, 'Signe perdu'),
                                     erreur('{{n}}', M11_1M, 'Durée moyenne 1/λ')])],
              [r"$P(X\leqslant t)=\dfrac{1}{2}$ s'écrit $1-e^{-\lambda t}=\dfrac{1}{2}$, soit"
               r" $e^{-\lambda t}=\dfrac{1}{2}$.",
               r"Donc $-\lambda t=\ln\left(\dfrac{1}{2}\right)=-\ln(2)$, et $t=\dfrac{\ln(2)}{\lambda}$.",
               r"$t=\dfrac{\ln(2)}{ {{eval:1/n;d}} }=" + P0 + r"{{n}}\ln(2)}$ ans, environ"
               r" ${{eval:round(10*n*ln(2))/10;d}}$ ans."],
              r"Écris $P(X\leqslant t)$ avec $\lambda$, puis résous l'équation avec le logarithme.",
              [var('n', '2|4|5|10|20|25|50|100')]),
    variation(r"La durée de vie $X$, en années, d'un composant électronique suit une loi exponentielle. Le"
              r" fabricant a constaté que la probabilité qu'un composant fonctionne encore au bout de ${{t}}$ ans est"
              r" ${{eval:pp/100;d}}$.\n\nQuel est le paramètre $\lambda$ de cette loi ? Donne la valeur arrondie au"
              r" millième.\n\n$\lambda\approx ?$",
              [case('{{eval:round(-1000*ln(pp/100)/t)/1000;a3}}',
                    [erreur('{{eval:round(1000*ln(pp/100)/t)/1000;a3}}', M11_2S, 'ln(p)/t sans le signe'),
                     erreur('{{eval:round(-1000*ln(1-pp/100)/t)/1000;a3}}', M11_2C, '1 − e^(−λt) au lieu de e^(−λt)'),
                     erreur('{{eval:round(-1000*ln(pp/100)*t)/1000;a3}}', M11_2T, 'Multiplié par t')], 3)],
              [r"« Fonctionner encore au bout de ${{t}}$ ans », c'est $X>{{t}}$ : $P(X>{{t}})=e^{-{{t}}\lambda}$.",
               r"$e^{-{{t}}\lambda}={{eval:pp/100;d}}$ donne $-{{t}}\lambda=\ln({{eval:pp/100;d}})$, donc"
               r" $\lambda=-\dfrac{\ln({{eval:pp/100;d}})}{ {{t}} }\approx" + P0
               + r"{{eval:round(-1000*ln(pp/100)/t)/1000;a3}}}$."],
              r"Traduis « fonctionne encore au bout de $t$ ans » par une probabilité, puis prends le logarithme.",
              [var('pp', '55|60|65|70|75|80|85|90|95'), var('t', '2..6')],
              ['abs(1000*(-ln(pp/100)/t)-floor(1000*(-ln(pp/100)/t))-0.5) > 0.05',
               'mod(round(1000*(-ln(pp/100)/t)),10) != 0']),
    variation(r"La durée de vie $X$, en heures, d'un composant suit une loi exponentielle, de durée moyenne ${{M}}$"
              r" heures. La **durée médiane** est la durée $t$ telle que $P(X\leqslant t)=\dfrac{1}{2}$ : la moitié"
              r" des composants tombe en panne avant.\n\nQuelle est la durée médiane, en heures, arrondie à"
              r" l'unité ?\n\n$t\approx ?$",
              [case('{{eval:round(M*ln(2))}}',
                    [erreur('{{M}}', M11_3M, 'Médiane = moyenne'),
                     erreur('{{eval:M/2}}', M11_3D, 'Moitié de la moyenne'),
                     erreur('{{eval:-round(M*ln(2))}}', M11_3S, 'Signe perdu')], 0)],
              [r"$E(X)=\dfrac{1}{\lambda}={{M}}$, donc $\lambda=\dfrac{1}{ {{M}} }$.",
               r"$P(X\leqslant t)=\dfrac{1}{2}$ donne $e^{-\lambda t}=\dfrac{1}{2}$, puis $t=\dfrac{\ln(2)}{\lambda}"
               r"={{M}}\ln(2)$.",
               r"$t={{M}}\ln(2)\approx" + P0 + r"{{eval:round(M*ln(2))}}}$ heures : la médiane est plus courte que la"
               r" moyenne."],
              r"Trouve $\lambda$ avec la durée moyenne, puis résous $P(X\leqslant t)=\dfrac{1}{2}$.",
              [var('M', '500|800|1000|1200|1500|2000|2500|3000|4000|5000')],
              ['abs(M*ln(2)-floor(M*ln(2))-0.5) > 0.05']),
    variation(r"Dans un standard téléphonique, la durée $X$, en minutes, qui sépare deux appels suit une loi"
              r" exponentielle. En moyenne, il s'écoule ${{m}}$ minutes entre deux appels.\n\nQuelle est la"
              r" probabilité que le prochain appel arrive dans moins de $2$ minutes ? Donne la valeur arrondie au"
              r" centième.\n\n$P(X\leqslant2)\approx ?$",
              [case('{{eval:round(100*(1-exp(-2/m)))/100;a2}}',
                    [erreur('{{eval:round(100*exp(-2/m))/100;a2}}', M11_4C, 'e^(−λt) au lieu de 1 − e^(−λt)'),
                     erreur('{{eval:round(100*(1-exp(-2*m)))/100;a2}}', M11_4E, 'λ = E(X)'),
                     erreur('{{eval:round(100*exp(-2/m)/m)/100;a2}}', M11_4D, 'Densité au lieu de probabilité')],
                    2)],
              [r"$E(X)=\dfrac{1}{\lambda}={{m}}$, donc $\lambda=\dfrac{1}{ {{m}} }$.",
               r"$P(X\leqslant2)=1-e^{-2\lambda}=1-e^{-\frac{2}{ {{m}} }}\approx" + P0
               + r"{{eval:round(100*(1-exp(-2/m)))/100;a2}}}$."],
              H11_EXPO,
              [var('m', '3..10')],
              ['abs(100*(1-exp(-2/m))-floor(100*(1-exp(-2/m)))-0.5) > 0.05',
               'mod(round(100*(1-exp(-2/m))),10) != 0']),
]
s_w11 = [
    spec('Moyenne 2 000 h → 0,0005', 0, '0{,}0005', 'correct', {'M': 2000}),
    spec('Fraction 1/2000', 0, r'\frac{1}{2000}', 'correct', {'M': 2000}),
    spec('λ = E', 0, '2000', 'incorrect', {'M': 2000}, M11_0E),
    spec('Virgule × 10', 0, '0{,}005', 'incorrect', {'M': 2000}, M11_0G),
    spec('Virgule ÷ 10', 0, '0{,}00005', 'incorrect', {'M': 2000}, M11_0P),
    spec('λ = 0,05 → 20 ln 2', 1, r'20\ln(2)', 'correct', {'n': 20}),
    spec('λ ln 2', 1, r'\frac{\ln(2)}{20}', 'incorrect', {'n': 20}, M11_1L),
    spec('Signe perdu', 1, r'-20\ln(2)', 'incorrect', {'n': 20}, M11_1S),
    spec('Moyenne', 1, '20', 'incorrect', {'n': 20}, M11_1M),
]
# v2 : p = 0,8, t = 3 → −ln(0,8)/3 = 0,07438 → 0,074
assert bien_arrondi(-math.log(0.8) / 3, 3)
J2 = arrondi(-math.log(0.8) / 3, 3)
E2 = [arrondi(math.log(0.8) / 3, 3), arrondi(-math.log(0.2) / 3, 3), arrondi(-math.log(0.8) * 3, 3)]
assert (J2, E2) == (0.074, [-0.074, 0.536, 0.669]), (J2, E2)
s_w11 += [
    spec('p = 0,8, t = 3 → 0,074', 2, '0{,}074', 'correct', {'pp': 80, 't': 3}),
    spec('Trop de décimales', 2, '0{,}0744', 'bad_form', {'pp': 80, 't': 3}, violations=['rounding']),
    spec('Sans le signe', 2, '-0{,}074', 'incorrect', {'pp': 80, 't': 3}, M11_2S),
    spec('1 − e au lieu de e', 2, '0{,}536', 'incorrect', {'pp': 80, 't': 3}, M11_2C),
    spec('Multiplié par t', 2, '0{,}669', 'incorrect', {'pp': 80, 't': 3}, M11_2T),
]
# v3 : M = 2000 → 1386,29 → 1386
assert arrondi(2000 * LN2, 0) == 1386
s_w11 += [
    spec('Moyenne 2 000 h → 1 386', 3, '1386', 'correct', {'M': 2000}),
    spec('Médiane = moyenne', 3, '2000', 'incorrect', {'M': 2000}, M11_3M),
    spec('Moitié de la moyenne', 3, '1000', 'incorrect', {'M': 2000}, M11_3D),
    spec('Signe perdu', 3, '-1386', 'incorrect', {'M': 2000}, M11_3S),
]
# v4 : m = 4 → 1 − e^(−0,5) = 0,3935 → 0,39 ; e^(−0,5) = 0,61 ; 1 − e^(−8) → 1 ; e^(−0,5)/4 = 0,15
assert bien_arrondi(1 - math.exp(-0.5), 2)
assert [arrondi(1 - math.exp(-0.5), 2), arrondi(math.exp(-0.5), 2), arrondi(1 - math.exp(-8), 2),
        arrondi(math.exp(-0.5) / 4, 2)] == [0.39, 0.61, 1.0, 0.15]
s_w11 += [
    spec('Moyenne 4 min → 0,39', 4, '0{,}39', 'correct', {'m': 4}),
    spec('Complémentaire', 4, '0{,}61', 'incorrect', {'m': 4}, M11_4C),
    spec('λ = E', 4, '1', 'incorrect', {'m': 4}, M11_4E),
    spec('Densité', 4, '0{,}15', 'incorrect', {'m': 4}, M11_4D),
]
ajouter('w11-probleme-duree-de-vie-et-loi-exponentielle', modele(
    'Problème : durée de vie et loi exponentielle', N_EXPO, 'TCOMP-315', 3, v_w11, s_w11,
    "Loi exponentielle en contexte : λ d'après la durée moyenne ; demi-vie d'un atome, ln 2/λ (valeur exacte) ;"
    " λ d'après P(X > t) = p, −ln(p)/t (au millième) ; durée médiane d'un composant (à l'unité) ; P(X ⩽ 2) entre"
    " deux appels (au centième)", delay=180, **UNIF))

# =============================================================================================
# W12 — Simuler un lancer de dé avec random()
# =============================================================================================

RANDOM = r"La fonction `random()` renvoie un nombre aléatoire de l'intervalle $[0\,;1[$. La fonction `int` renvoie la partie entière d'un nombre positif : `int(4.38)` vaut `4`."
PROG_DE = "```python\nfrom random import random\n\ndef de():\n    return int(6 * random()) + 1\n```"

# v0 : u = 0,uu → int(6u) + 1 ; arrondi distinct de la partie entière : partie décimale de 6u > 0,5
D12_0 = {'u': range(10, 100)}
C12_0 = lambda t: t['u'] % 10 != 0 and (6 * t['u']) % 100 > 50
TIRAGES['W12 v0'] = parcourir('W12 v0', D12_0, C12_0, lambda t: math.floor(6 * t['u'] / 100) + 1,
                              [lambda t: math.floor(6 * t['u'] / 100),
                               lambda t: arrondi(6 * t['u'] / 100, 0) + 1,
                               lambda t: 6 * t['u'] / 100 + 1])
# v2 : int(n * random()) + 1 ; erreurs n + 1, n − 1, 6 (le dé recopié)
D12_2 = {'n': range(4, 21)}
C12_2 = lambda t: t['n'] not in (5, 6, 7)
TIRAGES['W12 v2'] = parcourir('W12 v2', D12_2, C12_2, lambda t: t['n'],
                              [lambda t: t['n'] + 1, lambda t: t['n'] - 1, lambda t: 6])

M12_0P = (r"Tu as oublié le « + 1 » : `int(6 * random())` donne un entier de $0$ à $5$, et on ajoute $1$ pour obtenir"
          r" la face du dé.")
M12_0A = (r"Tu as arrondi à l'entier le plus proche. `int` prend la **partie entière** : elle garde le chiffre des"
          r" unités, sans arrondir.")
M12_0I = (r"Tu as oublié `int` : la fonction ne renvoie pas $6 u + 1$, mais la partie entière de $6 u$, plus $1$. Un dé"
          r" renvoie un entier.")
M12_2P = (r"Avec ce nombre, `int(… * random())` irait jusqu'à ${{n}}$, et la fonction renverrait ${{eval:n+1}}$ :"
          r" une valeur de trop.")
M12_2M = (r"Avec ce nombre, la fonction renverrait au plus ${{eval:n-1}}$ : la valeur ${{n}}$ ne sortirait jamais.")
M12_2D = (r"Tu as gardé le $6$ du dé. Ici, la variable prend ${{n}}$ valeurs : `int(… * random())` doit aller de"
          r" $0$ à ${{eval:n-1}}$.")

v_w12 = [
    variation(RANDOM + r" On considère la fonction Python suivante, qui simule un lancer de dé.\n\n" + PROG_DE
              + r"\n\nOn appelle `de()`, et `random()` renvoie $0{,}{{u}}$. Que renvoie la fonction ?\n\n$?$",
              [case('{{eval:floor(6*u/100)+1}}',
                    [erreur('{{eval:floor(6*u/100)}}', M12_0P, 'Oubli du + 1'),
                     erreur('{{eval:round(6*u/100)+1}}', M12_0A, 'Arrondi au lieu de partie entière'),
                     erreur('{{eval:6*u/100+1}}', M12_0I, '6u + 1 sans int')])],
              [r"$6\times0{,}{{u}}={{eval:6*u/100;d}}$, dont la partie entière est ${{eval:floor(6*u/100)}}$.",
               r"La fonction renvoie ${{eval:floor(6*u/100)}}+1=" + P0 + r"{{eval:floor(6*u/100)+1}}}$."],
              "Calcule 6 × random(), prends la partie entière, puis ajoute 1.",
              [var('u', '10..99')],
              ['mod(u,10) != 0', 'mod(6*u,100) > 50']),
    choix(RANDOM + r" On considère la fonction Python suivante, qui simule un lancer de dé.\n\n" + PROG_DE
          + r"\n\nQuelles valeurs la fonction `de()` peut-elle renvoyer ?",
          r"les entiers $1$, $2$, $3$, $4$, $5$ et $6$",
          [r"les entiers de $0$ à $5$", r"les entiers de $1$ à $7$",
           r"tous les nombres de l'intervalle $[1\,;7[$"],
          [r"`random()` est dans $[0\,;1[$, donc `6 * random()` est dans $[0\,;6[$ : sa partie entière est un entier"
           r" de $0$ à $5$. On ajoute $1$ : de $1$ à $6$, chacun avec la probabilité $\dfrac{1}{6}$.",
           r"Le piège : oublier le « + 1 » (de $0$ à $5$), croire que $6$ est atteint par `6 * random()` (de $1$ à $7$),"
           r" ou oublier `int`, qui rend un entier."],
          "Encadre 6 × random(), puis sa partie entière."),
    variation(RANDOM + r" On veut une fonction Python qui simule une variable aléatoire qui suit la loi uniforme"
              r" sur $\{1\,;2\,;\ldots\,;{{n}}\}$ : chaque entier de $1$ à ${{n}}$ a la même probabilité.\n\n"
              "```python\nfrom random import random\n\ndef tirage():\n    return int(... * random()) + 1\n```"
              r"\n\nQuel nombre faut-il écrire à la place des points de suspension ?\n\n$?$",
              [case('{{n}}', [erreur('{{eval:n+1}}', M12_2P, 'n + 1'),
                              erreur('{{eval:n-1}}', M12_2M, 'n − 1'),
                              erreur('6', M12_2D, 'Le 6 du dé recopié')])],
              [r"`int(a * random())` donne un entier de $0$ à $a-1$, chacun avec la probabilité $\dfrac{1}{a}$ ;"
               r" avec le « + 1 », de $1$ à $a$.",
               r"Pour aller de $1$ à ${{n}}$, il faut $a=" + P0 + r"{{n}}}$ : `int({{n}} * random()) + 1`."],
              r"Pour le dé, `int(6 * random()) + 1` donne les entiers de $1$ à $6$.",
              [var('n', '4..20')],
              ['n != 5', 'n != 6', 'n != 7']),
]
s_w12 = [
    spec('u = 0,42 → 3', 0, '3', 'correct', {'u': 42}),
    spec('Oubli du + 1', 0, '2', 'incorrect', {'u': 42}, M12_0P),
    spec('Arrondi', 0, '4', 'incorrect', {'u': 42}, M12_0A),
    spec('Sans int', 0, '3{,}52', 'incorrect', {'u': 42}, M12_0I),
] + specs_choix(1, '1 à 6', ['0 à 5', '1 à 7', 'intervalle [1 ; 7[']) + [
    spec('n = 10', 2, '10', 'correct', {'n': 10}),
    spec('n + 1', 2, '11', 'incorrect', {'n': 10}, M12_2P),
    spec('n − 1', 2, '9', 'incorrect', {'n': 10}, M12_2M),
    spec('6 recopié', 2, '6', 'incorrect', {'n': 10}, M12_2D),
]
ajouter('w12-simuler-un-lancer-de-de-avec-random', modele(
    'Simuler un lancer de dé avec random()', N_UNIF, 'TCOMP-317', 2, v_w12, s_w12,
    "Python : int(6*random()) + 1 simule un dé ; valeur renvoyée pour random() = 0,u ; valeurs possibles (choix) ;"
    " compléter int(? * random()) + 1 pour la loi uniforme sur {1, …, n}", delay=90, **UNIF))

# =============================================================================================
# W13 — Simuler une loi exponentielle avec random()
# =============================================================================================

RANDOM_LOG = (r"La fonction `random()` renvoie un nombre aléatoire de l'intervalle $[0\,;1[$ ; la fonction `log` du"
              r" module `math` est le logarithme népérien $\ln$.")
PROG_EXPO = ("```python\nfrom random import random\nfrom math import log\n\ndef X(lam):\n"
             "    return -log(1 - random()) / lam\n```")


def w13_vals(t):
    v = -math.log(1 - t['u'] / 100)
    return v, t['k'] / 10


D13_0 = {'u': range(11, 95), 'k': range(1, 10)}
C13_0 = lambda t: t['u'] % 10 != 0 and bien_arrondi(w13_vals(t)[0] / w13_vals(t)[1], 2)
TIRAGES['W13 v0'] = parcourir(
    'W13 v0', D13_0, C13_0, lambda t: arrondi(w13_vals(t)[0] / w13_vals(t)[1], 2),
    [lambda t: arrondi(-w13_vals(t)[0] / w13_vals(t)[1], 2),
     lambda t: arrondi(w13_vals(t)[0], 2),
     lambda t: arrondi(w13_vals(t)[0] * w13_vals(t)[1], 2)])

M13_S = (r"Ta valeur est négative : tu as oublié le signe moins. Comme $1 - u$ est entre $0$ et $1$, son logarithme est"
         r" négatif, et le signe moins rend la durée positive.")
M13_L = r"Tu as oublié de diviser par `lam`, c'est-à-dire par $\lambda$."
M13_M = r"Tu as multiplié par `lam` au lieu de diviser : la fonction renvoie le logarithme **divisé** par $\lambda$."

v_w13 = [
    variation(RANDOM_LOG + r" On considère la fonction Python suivante, qui simule une variable aléatoire de loi"
              r" exponentielle de paramètre `lam`.\n\n" + PROG_EXPO
              + r"\n\nOn appelle `X(0.{{k}})`, et `random()` renvoie $0{,}{{u}}$. Que renvoie la fonction ? Donne la"
              r" valeur arrondie au centième.\n\n$?$",
              [case('{{eval:round(-100*ln(1-u/100)/(k/10))/100;a2}}',
                    [erreur('{{eval:round(100*ln(1-u/100)/(k/10))/100;a2}}', M13_S, 'Signe moins oublié'),
                     erreur('{{eval:round(-100*ln(1-u/100))/100;a2}}', M13_L, 'Oubli de /lam'),
                     erreur('{{eval:round(-100*ln(1-u/100)*k/10)/100;a2}}', M13_M, '× lam au lieu de /lam')],
                    2)],
              [r"$1-0{,}{{u}}={{eval:1-u/100;d}}$ et $\ln({{eval:1-u/100;d}})\approx{{eval:round(10000*ln(1-u/100))/10000;d}}$.",
               r"La fonction renvoie $-\dfrac{\ln({{eval:1-u/100;d}})}{0{,}{{k}}}\approx" + P0
               + r"{{eval:round(-100*ln(1-u/100)/(k/10))/100;a2}}}$."],
              "Calcule 1 − random(), son logarithme, change le signe, puis divise par lam.",
              [var('u', '11..94'), var('k', '1..9')],
              ['mod(u,10) != 0',
               'abs(100*(-ln(1-u/100)/(k/10))-floor(100*(-ln(1-u/100)/(k/10)))-0.5) > 0.05',
               'mod(round(100*(-ln(1-u/100)/(k/10))),10) != 0']),
    choix(RANDOM_LOG + r" On considère la fonction Python suivante, qui simule une variable aléatoire de loi"
          r" exponentielle de paramètre `lam`.\n\n" + PROG_EXPO
          + r"\n\nPourquoi écrit-on `log(1 - random())` et non `log(random())` ?",
          r"`random()` peut valoir $0$, et $\ln(0)$ n'existe pas ; `1 - random()` est dans $]0\,;1]$",
          [r"`1 - random()` ne suit pas la même loi que `random()`, et c'est elle qui donne la loi exponentielle",
           r"pour que la valeur renvoyée soit négative",
           r"`log` n'accepte que des nombres supérieurs à $1$"],
          [r"`random()` est dans $[0\,;1[$ : il peut valoir $0$, et `log(0)` provoque une erreur. `1 - random()` est"
           r" dans $]0\,;1]$, où le logarithme existe toujours.",
           r"Le piège : croire que les deux lois diffèrent. `random()` et `1 - random()` suivent la même loi"
           r" uniforme ; on change seulement de borne exclue. Et $\ln$ est défini sur $]0\,;+\infty[$, pas seulement"
           r" au-delà de $1$."],
          r"Quelles valeurs `random()` peut-il prendre ? Le logarithme est-il défini pour chacune ?"),
    choix(RANDOM_LOG + r" On veut une fonction Python qui simule une variable aléatoire de loi exponentielle de"
          r" paramètre `lam`.\n\n"
          "```python\nfrom random import random\nfrom math import log\n\ndef X(lam):\n    ...\n```"
          r"\n\nQuelle ligne faut-il écrire à la place des points de suspension ?",
          r"`return -log(1 - random()) / lam`",
          [r"`return log(1 - random()) / lam`", r"`return -log(1 - random()) * lam`",
           r"`return -log(1 - random())`"],
          [r"Avec $U$ de loi uniforme sur $[0\,;1[$ et $X=-\dfrac{\ln(1-U)}{\lambda}$ : $X\leqslant x$ équivaut à"
           r" $1-U\geqslant e^{-\lambda x}$, de probabilité $1-e^{-\lambda x}$. C'est la fonction de répartition de"
           r" la loi exponentielle.",
           r"Le piège : sans le signe moins, la valeur est négative ; avec `* lam`, ou sans diviser, la moyenne"
           r" n'est plus $\dfrac{1}{\lambda}$."],
          r"Une durée est positive, et sa moyenne doit valoir $\dfrac{1}{\lambda}$."),
]
s_w13 = [
    spec('u = 0,42, λ = 0,5 → 1,09', 0, '1{,}09', 'correct', {'u': 42, 'k': 5}),
    spec('Signe moins oublié', 0, '-1{,}09', 'incorrect', {'u': 42, 'k': 5}, M13_S),
    spec('Oubli de /lam', 0, '0{,}54', 'incorrect', {'u': 42, 'k': 5}, M13_L),
    spec('× lam', 0, '0{,}27', 'incorrect', {'u': 42, 'k': 5}, M13_M),
] + specs_choix(1, 'log(0) impossible', ['autre loi', 'valeur négative', 'supérieurs à 1']) \
    + specs_choix(2, '-log(1 - random()) / lam', ['sans le signe', '* lam', 'sans diviser'])
assert arrondi(-math.log(0.58) / 0.5, 2) == 1.09 and bien_arrondi(-math.log(0.58) / 0.5, 2)
assert [arrondi(-math.log(0.58), 2), arrondi(-math.log(0.58) * 0.5, 2)] == [0.54, 0.27]
ajouter('w13-simuler-une-loi-exponentielle-avec-random', modele(
    'Simuler une loi exponentielle avec random()', N_EXPO, 'TCOMP-312', 2, v_w13, s_w13,
    "Python : -log(1 - random())/lam simule la loi exponentielle ; valeur renvoyée pour u et λ donnés (au"
    " centième) ; pourquoi 1 − random() (log de 0) ; compléter la ligne (choix)", delay=90, **UNIF))


# ---------------------------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------------------------

def nettoyer(x):
    """Chaînes brutes : « \\n\\n » littéral → saut de ligne ; « \\' » → apostrophe (l'élève verrait la barre)."""
    if isinstance(x, str):
        return x.replace('\\n\\n', '\n\n').replace("\\'", "'")
    if isinstance(x, list):
        return [nettoyer(v) for v in x]
    if isinstance(x, dict):
        return {k: nettoyer(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = nettoyer(m)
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
for k, n in TIRAGES.items():
    print(f'{k} : {n} tirages parcourus, erreurs distinctes')
print(len(MODELES), 'modèles écrits dans', DOSSIER)
