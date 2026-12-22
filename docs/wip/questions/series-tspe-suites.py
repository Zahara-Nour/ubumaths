"""Écrit les 24 modèles neufs du chantier series-tspe-suites (Terminale spécialité, « Prouver pas à
pas, prédire à l'infini : récurrence et limites de suites ») dans scripts/questions/tspe-series-suites/.

Phase 0 validée par David le 2026-12-12 : docs/archive/wip/series-tspe-suites-progress.md, section « Lot
des modèles : phase 0 », groupes A à K.

Formes (comme le lot series-tspe-continuite) :
- Cours (A, D, E, F, G, H) : marqueur « question de cours » (`options.courseQuestion`) ; case
  choix mélangée, la bonne proposition écrite en premier (index 0) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`, non
  évaluables, valent pour le modèle entier).
- Méthodes (B, J) : choix simple de la démarche, jamais de calcul, ou étapes à ranger (```ranger,
  `signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Applications (C, I), Problèmes (K) : cases, erreurs prévues (vraies erreurs d'élèves, pas de
  valeur inventée pour atteindre trois), spec `incorrect` qui nomme chaque message.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : nœuds relevés dans l'arbre (base locale, 2026-12-12) ; chaque point est sur le nœud
du modèle (TSPE-302 est sous Logique : D5 y est rangé).

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs`.

Usage : python3 docs/wip/questions/series-tspe-suites.py scripts/questions/tspe-series-suites
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_REC = "Suites > Raisonnement par récurrence > structure d'une récurrence"
N_DEF = 'Suites > Limites de suites > définition'
N_NEG = "Logique > Quantificateurs et négation > négation d'une proposition"
N_OPS = 'Suites > Limites de suites > opérations'
N_GEO = 'Suites > Limites de suites > suites géométriques'
N_COMP = 'Suites > Limites de suites > comparaison et encadrement'
N_MONO = 'Suites > Limites de suites > convergence monotone'
N_LIM = 'Suites > Limites de suites'
N_EVO = "Suites > Modèles d'évolution"

LIM = r'\displaystyle\lim_{n\to+\infty}'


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


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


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


# =============================================================================================
# A. Principe de récurrence · Cours
# =============================================================================================

# A1 — carte du principe de récurrence, TSPE-304
VERSO_REC = [
    r'Soit $P(n)$ une propriété qui dépend d\'un entier naturel $n$, et $n_0$ un entier naturel.'
    '\n\n'
    r'- **Initialisation** : $P(n_0)$ est vraie ;' '\n'
    r'- **Hérédité** : pour tout entier $k\geqslant n_0$, si $P(k)$ est vraie, alors $P(k+1)$'
    r' est vraie.' '\n\n'
    r'**Conclusion** : alors $P(n)$ est vraie pour tout entier $n\geqslant n_0$.']
ajouter('A1-cours-carte-principe-de-recurrence', modele(
    'Cours : énoncer le principe de récurrence', N_REC, 'TSPE-304', 1,
    [carte_v('Énonce le principe de récurrence.', VERSO_REC,
             'Il y a deux hypothèses à vérifier, puis une conclusion.'),
     carte_v('Quelles sont les étapes d\'une démonstration par récurrence ?', VERSO_REC,
             'Pense à une rangée de dominos : le premier tombe, et chacun fait tomber le suivant.')],
    [], 'Carte de cours : initialisation, hérédité, conclusion', cours=True, carte=True))

# A2 — initialiser au bon rang, TSPE-304
H_A2 = 'L\'initialisation porte sur le premier entier pour lequel la propriété est annoncée.'
INIT_AUTRES = [r'vérifier que $P(n)$ est vraie pour tout entier $n$',
               r'vérifier que $P(n+1)$ est vraie']
ajouter('A2-cours-initialiser-au-bon-rang', modele(
    'Cours : initialiser une récurrence au bon rang', N_REC, 'TSPE-304', 1,
    [choix(r'La suite $(u_n)$ est définie par $u_0=3$ et, pour tout entier naturel $n$,'
           r' $u_{n+1}=2u_n-1$. On veut démontrer par récurrence que, pour tout entier naturel $n$,'
           r' $P(n)$ : « $u_n\geqslant 1$ ». Que faut-il faire pour l\'initialisation ?',
           r'vérifier que $P(0)$ est vraie', [r'vérifier que $P(1)$ est vraie'] + INIT_AUTRES,
           [r'La propriété est annoncée pour tout entier naturel $n$ : on part de $n=0$.'
            r' $u_0=3\geqslant 1$, donc $P(0)$ est vraie.'], H_A2),
     choix(r'On veut démontrer par récurrence que, pour tout entier $n\geqslant 1$,'
           r' $P(n)$ : « $1+3+5+\cdots+(2n-1)=n^2$ ». Que faut-il faire pour l\'initialisation ?',
           r'vérifier que $P(1)$ est vraie', [r'vérifier que $P(0)$ est vraie'] + INIT_AUTRES,
           [r'La propriété est annoncée pour $n\geqslant 1$ : on part de $n=1$. La somme se'
            r' réduit à $1$, et $1^2=1$ : $P(1)$ est vraie.'], H_A2),
     choix(r'On veut démontrer par récurrence que, pour tout entier $n\geqslant 3$,'
           r' $P(n)$ : « $2^n\geqslant 2n+1$ ». Que faut-il faire pour l\'initialisation ?',
           r'vérifier que $P(3)$ est vraie', [r'vérifier que $P(0)$ est vraie'] + INIT_AUTRES,
           [r'La propriété est annoncée pour $n\geqslant 3$ : on part de $n=3$. $2^3=8$ et'
            r' $2\times3+1=7$ : $P(3)$ est vraie.',
            r'Partir de $n=0$ ne marcherait pas ici : $P(2)$ est fausse ($2^2=4<5$).'], H_A2)],
    specs_choix(0, 'P(0)', ['P(1)', 'pour tout n', 'P(n+1)'])
    + specs_choix(1, 'P(1)', ['P(0)', 'pour tout n', 'P(n+1)'])
    + specs_choix(2, 'P(3)', ['P(0)', 'pour tout n', 'P(n+1)']),
    'Question de cours : l\'initialisation se fait au premier rang annoncé (0, 1 ou 3)',
    cours=True))

# A3 — vrai ou faux sur le principe, TSPE-304
H_A3 = 'Une récurrence a besoin de ses deux étapes : l\'initialisation et l\'hérédité.'
ajouter('A3-cours-vrai-faux-principe-de-recurrence', modele(
    'Cours : vrai ou faux sur le principe de récurrence', N_REC, 'TSPE-304', 2,
    [vrai_faux(r'Pour démontrer par récurrence que $P(n)$ est vraie pour tout entier naturel $n$,'
               r' il suffit de démontrer l\'hérédité.', False,
               [r' : sans initialisation, rien ne démarre. Exemple : $P(n)$ : « $10^n+1$ est un'
                r' multiple de $9$ » est héréditaire, car $10^{k+1}+1=10(10^k+1)-9$, mais elle'
                r' n\'est vraie pour aucun $n$ ($10^0+1=2$).'], H_A3),
     vrai_faux(r'Si $P(0)$, $P(1)$ et $P(2)$ sont vraies, alors $P(n)$ est vraie pour tout'
               r' entier naturel $n$.', False,
               [r' : quelques cas vérifiés ne prouvent rien pour les suivants. Exemple : $P(n)$ :'
                r' « $n<3$ » est vraie pour $n=0$, $1$ et $2$, et fausse pour $n=3$.'], H_A3),
     vrai_faux(r'Dans l\'hérédité, on suppose que $P(n)$ est vraie pour tout entier naturel $n$,'
               r' puis on démontre $P(n+1)$.', False,
               [r' : supposer $P(n)$ vraie pour tout $n$, c\'est supposer ce que l\'on veut'
                r' démontrer. On fixe **un** entier $k$ tel que $P(k)$ est vraie, et on démontre'
                r' $P(k+1)$.'], H_A3),
     vrai_faux(r'Si $P(n_0)$ est vraie et si, pour tout entier $k\geqslant n_0$, $P(k)$ vraie'
               r' entraîne $P(k+1)$ vraie, alors $P(n)$ est vraie pour tout entier'
               r' $n\geqslant n_0$.', True,
               [r' : c\'est exactement le principe de récurrence (initialisation au rang $n_0$,'
                r' hérédité, conclusion).'], H_A3)],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Question de cours : l\'hérédité seule ne suffit pas, quelques cas non plus ; ce que l\'on'
    ' suppose dans l\'hérédité', cours=True))

# =============================================================================================
# B. Principe de récurrence · Méthodes
# =============================================================================================

# B1 — récurrence ou pas ?, TSPE-304
H_B1 = ('Demande-toi d\'abord : la propriété est-elle annoncée pour tout entier ? Et les termes'
        ' sont-ils donnés en fonction de $n$ ou à partir du terme précédent ?')
ajouter('B1-methode-recurrence-ou-pas', modele(
    'Méthode : récurrence ou calcul direct ?', N_REC, 'TSPE-304', 2,
    [choix(r'La suite $(u_n)$ est définie par $u_0=1$ et, pour tout entier naturel $n$,'
           r' $u_{n+1}=\sqrt{u_n+6}$. On veut montrer que, pour tout entier naturel $n$,'
           r' $0\leqslant u_n\leqslant 3$. Sans faire de calcul : quelle démarche est la plus'
           ' adaptée ?',
           'un raisonnement par récurrence',
           [r'un calcul direct de $u_n$ en fonction de $n$',
            r'calculer $u_0$, $u_1$ et $u_2$ et constater',
            r'donner un exemple d\'entier $n$ qui convient'],
           [r'Chaque terme se calcule à partir du précédent, et la propriété est annoncée pour'
            r' tout $n$ : on la fait passer d\'un rang au suivant, par récurrence.'], H_B1),
     choix(r'La suite $(u_n)$ est définie pour tout entier naturel $n$ par'
           r' $u_n=3-\dfrac{2}{n+1}$. On veut montrer que, pour tout entier naturel $n$, $u_n<3$.'
           ' Sans faire de calcul : quelle démarche est la plus adaptée ?',
           r'un calcul direct : étudier le signe de $\dfrac{2}{n+1}$',
           ['un raisonnement par récurrence',
            r'calculer $u_0$, $u_1$ et $u_2$ et constater',
            r'donner un exemple d\'entier $n$ qui convient'],
           [r'$u_n$ est donné en fonction de $n$ : on raisonne directement. Pour tout $n$,'
            r' $\dfrac{2}{n+1}>0$, donc $u_n<3$. Une récurrence serait possible, mais inutile.'],
           H_B1),
     choix(r'On veut montrer qu\'il existe un entier naturel $n$ tel que $2^n>1000$. Sans faire'
           ' de calcul : quelle démarche est la plus adaptée ?',
           'donner un entier qui convient',
           ['un raisonnement par récurrence',
            r'démontrer que $2^n>1000$ pour tout entier naturel $n$',
            r'vérifier que $2^0>1000$'],
           [r'« Il existe » : un seul exemple suffit. $2^{10}=1024>1000$.',
            r'Démontrer « pour tout $n$ » serait faux ici ($2^0=1$).'],
           'Une propriété « il existe » ne se démontre pas comme une propriété « pour tout ».')],
    specs_choix(0, 'récurrence', ['calcul direct', 'constater', 'exemple'])
    + specs_choix(1, 'calcul direct', ['récurrence', 'constater', 'exemple'])
    + specs_choix(2, 'un exemple', ['récurrence', 'pour tout n', 'rang 0']),
    'Choisir la démarche sans calculer : récurrence, calcul direct ou exemple', delay=60))

# B2 — ranger les étapes d'une récurrence, TSPE-304
# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts.
ORDRES = {'B2-0': ['3', '0', '1', '2'], 'B2-1': ['3', '0', '1', '2'],
          'J2-0': ['3', '0', '1', '2'], 'J2-1': ['3', '0', '1', '2']}
H_B2 = ('Avant de démontrer quoi que ce soit, il faut savoir ce que l\'on démontre. Puis : le'
        ' premier domino, le passage d\'un domino au suivant, la conclusion.')
ajouter('B2-methode-rediger-une-recurrence-etapes', modele(
    'Méthode : rédiger une récurrence (étapes)', N_REC, 'TSPE-304', 2,
    [ranger(r'La suite $(u_n)$ est définie par $u_0=3$ et, pour tout entier naturel $n$,'
            r' $u_{n+1}=2u_n-1$. On démontre par récurrence que $u_n\geqslant 1$ pour tout entier'
            ' naturel $n$. Remets les étapes de la rédaction dans l\'ordre.',
            [r'Pour tout entier naturel $n$, on note $P(n)$ : « $u_n\geqslant 1$ ».',
             r'Initialisation : $u_0=3\geqslant 1$, donc $P(0)$ est vraie.',
             r'Hérédité : soit $k$ un entier naturel tel que $u_k\geqslant 1$. Alors'
             r' $2u_k-1\geqslant 2\times1-1=1$, donc $u_{k+1}\geqslant 1$ : $P(k+1)$ est vraie.',
             r'Conclusion : $P(0)$ est vraie et la propriété est héréditaire, donc $P(n)$ est'
             r' vraie pour tout entier naturel $n$.'],
            ['On énonce la propriété, puis on l\'initialise au rang $0$.',
             'L\'hérédité fait passer de $P(k)$ à $P(k+1)$ ; la conclusion réunit les deux.'],
            H_B2),
     ranger(r'On démontre par récurrence que, pour tout entier $n\geqslant 1$,'
            r' $1+3+\cdots+(2n-1)=n^2$. Remets les étapes de la rédaction dans l\'ordre.',
            [r'Pour tout entier $n\geqslant 1$, on note $P(n)$ : « $1+3+\cdots+(2n-1)=n^2$ ».',
             r'Initialisation : pour $n=1$, la somme vaut $1$ et $1^2=1$, donc $P(1)$ est vraie.',
             r'Hérédité : soit $k\geqslant 1$ tel que $1+3+\cdots+(2k-1)=k^2$. Alors'
             r' $1+3+\cdots+(2k-1)+(2k+1)=k^2+2k+1=(k+1)^2$ : $P(k+1)$ est vraie.',
             r'Conclusion : $P(1)$ est vraie et la propriété est héréditaire, donc $P(n)$ est'
             r' vraie pour tout entier $n\geqslant 1$.'],
            ['On énonce la propriété, puis on l\'initialise au rang $1$, premier rang annoncé.',
             'L\'hérédité fait passer de $P(k)$ à $P(k+1)$ ; la conclusion réunit les deux.'],
            H_B2)],
    specs_ranger(0, ORDRES['B2-0']) + specs_ranger(1, ORDRES['B2-1']),
    'Remettre dans l\'ordre une démonstration par récurrence : propriété, initialisation,'
    ' hérédité, conclusion (rang 0, rang 1)', delay=90))

# B3 — hérédité d'une inégalité : par où commencer ?, TSPE-386
H_B3 = ('Dans l\'hérédité, on ne connaît que $P(k)$ : c\'est de là qu\'il faut partir, pour'
        ' arriver à $P(k+1)$.')
REMONTER = 'partir de l\'inégalité au rang $k+1$ et en déduire celle au rang $k$'
CONSTATER = r'calculer $u_1$, $u_2$ et $u_3$ et constater que l\'inégalité reste vraie'
ajouter('B3-methode-heredite-d-une-inegalite', modele(
    'Méthode : hérédité d\'une inégalité sur une suite récurrente', N_REC, 'TSPE-386', 2,
    [choix(r'La suite $(u_n)$ est définie par $u_0=1$ et $u_{n+1}=f(u_n)$, avec'
           r' $f(x)=\sqrt{x+2}$, croissante sur $[0\,;+\infty[$. On démontre par récurrence que'
           r' $0\leqslant u_n\leqslant 2$ pour tout $n$. Sans faire de calcul : comment mener'
           ' l\'hérédité ?',
           r'partir de $0\leqslant u_k\leqslant 2$ et appliquer $f$, croissante :'
           r' $f(0)\leqslant u_{k+1}\leqslant f(2)$, puis comparer $f(0)$ à $0$ et $f(2)$ à $2$',
           [REMONTER, CONSTATER,
            r'appliquer $f$ en changeant le sens des inégalités'],
           [r'On part de l\'hypothèse $0\leqslant u_k\leqslant 2$. Comme $f$ est croissante sur'
            r' $[0\,;+\infty[$, elle conserve l\'ordre : $f(0)\leqslant f(u_k)\leqslant f(2)$,'
            r' soit $\sqrt{2}\leqslant u_{k+1}\leqslant 2$, donc $0\leqslant u_{k+1}\leqslant 2$.'],
           H_B3),
     choix(r'La suite $(u_n)$ est définie par $u_0=0$ et $u_{n+1}=0{,}5u_n+1$. On démontre par'
           r' récurrence que $u_n\leqslant u_{n+1}$ pour tout $n$. Sans faire de calcul : comment'
           ' mener l\'hérédité ?',
           r'partir de $u_k\leqslant u_{k+1}$, multiplier par $0{,}5>0$ puis ajouter $1$ :'
           r' on obtient $u_{k+1}\leqslant u_{k+2}$',
           [REMONTER, CONSTATER,
            r'partir de $u_k\leqslant u_{k+1}$ et multiplier par $0{,}5$ en changeant le sens'
            ' de l\'inégalité'],
           [r'On part de $u_k\leqslant u_{k+1}$. Multiplier par $0{,}5$, qui est positif,'
            r' conserve l\'ordre ; ajouter $1$ aussi : $0{,}5u_k+1\leqslant 0{,}5u_{k+1}+1$,'
            r' soit $u_{k+1}\leqslant u_{k+2}$.'], H_B3),
     choix(r'La suite $(u_n)$ est définie par $u_0=1$ et $u_{n+1}=f(u_n)$, avec'
           r' $f(x)=\sqrt{2x+3}$, croissante sur $[0\,;+\infty[$. On démontre par récurrence que'
           r' $1\leqslant u_n\leqslant 3$ pour tout $n$. Sans faire de calcul : comment mener'
           ' l\'hérédité ?',
           r'partir de $1\leqslant u_k\leqslant 3$ et appliquer $f$, croissante :'
           r' $f(1)\leqslant u_{k+1}\leqslant f(3)$, puis comparer $f(1)$ à $1$ et $f(3)$ à $3$',
           [REMONTER, CONSTATER,
            r'montrer que $f(x)\leqslant 3$ pour tout réel $x$'],
           [r'On part de $1\leqslant u_k\leqslant 3$ ; $f$ croissante conserve l\'ordre :'
            r' $f(1)\leqslant u_{k+1}\leqslant f(3)$, soit $\sqrt{5}\leqslant u_{k+1}\leqslant 3$.'
            r' Comme $\sqrt{5}\geqslant 1$, on a $1\leqslant u_{k+1}\leqslant 3$.',
            r'$f(x)\leqslant 3$ est faux pour $x>3$ : seul l\'intervalle $[1\,;3]$ compte.'],
           H_B3)],
    specs_choix(0, 'appliquer f croissante', ['remonter', 'constater', 'changer le sens'])
    + specs_choix(1, 'multiplier par 0,5 puis ajouter 1', ['remonter', 'constater',
                                                           'changer le sens'])
    + specs_choix(2, 'appliquer f croissante', ['remonter', 'constater', 'majorer f partout']),
    'Choisir la démarche sans calculer : dans l\'hérédité, partir de P(k) et appliquer f'
    ' croissante (ou les règles des inégalités)', delay=60))

# =============================================================================================
# C. Récurrence et suites · Applications
# =============================================================================================

# C1 — divisibilité, TSPE-304
H_C1 = ('Développe ${{a}}\\left({{a}}^k-1\\right)$ et compare le résultat à ${{a}}^{k+1}-1$ :'
        ' il manque un nombre.')
M_C1_MOINS = 'Le développement donne ${{a}}^{k + 1} - {{a}}$, pas ${{a}}^{k + 1}$ : il faut encore ajouter quelque chose.'
M_C1_SIGNE = 'Vérifie le signe : on ajoute ce qu\'il faut pour passer de $-{{a}}$ à $-1$.'
M_C1_UN = 'Développe ${{a}}\\left({{a}}^k-1\\right)$ : le $-1$ est lui aussi multiplié par ${{a}}$.'
M_C1_Q = 'Le ${{eval:a-1}}$ ajouté se factorise aussi : ${{eval:a-1}}={{eval:a-1}}\\times 1$.'
M_C1_Q2 = 'Le facteur ${{a}}$ ne porte que sur ${{eval:a-1}} q$, pas sur le terme ajouté.'
M_C1_Q3 = 'Factorise tout par ${{eval:a-1}}$ : il ne doit plus rester de ${{eval:a-1}}$ à part.'
ENONCE_C1 = (r'On veut démontrer par récurrence que, pour tout entier naturel $n$, ${{a}}^n-1$ est'
             r' un multiple de ${{eval:a-1}}$. Pour l\'hérédité, on suppose que ${{a}}^k-1$ est un'
             r' multiple de ${{eval:a-1}}$ pour un entier naturel $k$.')
V_C1 = [var('a', '3..9')]
ajouter('C1-application-recurrence-divisibilite', modele(
    'Récurrence : hérédité d\'une divisibilité', N_REC, 'TSPE-304', 2,
    [variation(ENONCE_C1 + '\n\nComplète l\'égalité :\n\n${{a}}^{k+1}-1={{a}}\\left({{a}}^k-1\\right)+?$',
               [case('{{eval:a-1}}',
                     [erreur('{{a}}', M_C1_MOINS, 'Le −1 oublié'),
                      erreur('{{eval:1-a}}', M_C1_SIGNE, 'Erreur de signe'),
                      erreur('-1', M_C1_UN, 'Le −1 non multiplié')])],
               [r'${{a}}\left({{a}}^k-1\right)={{a}}^{k+1}-{{a}}$.',
                r'Pour obtenir ${{a}}^{k+1}-1$, il faut ajouter ${{a}}-1={{eval:a-1}}$ :'
                r' ${{a}}^{k+1}-1={{a}}\left({{a}}^k-1\right)+\textcolor{{{color:primary.0}}}{ {{eval:a-1}} }$.',
                r'Les deux termes sont des multiples de ${{eval:a-1}}$ : leur somme aussi.'],
               H_C1, V_C1),
     variation(ENONCE_C1 + ' On écrit ${{a}}^k-1={{eval:a-1}}q$, avec $q$ entier.\n\n'
               r'On a ${{a}}^{k+1}-1={{a}}\left({{a}}^k-1\right)+{{eval:a-1}}$. Complète :'
               '\n\n${{a}}^{k+1}-1={{eval:a-1}}\\left(?\\right)$',
               [case('{{a}}q+1',
                     [erreur('{{a}}q', M_C1_Q, 'Le terme ajouté oublié'),
                      erreur('q+1', M_C1_Q2, 'Le facteur a oublié'),
                      erreur('{{a}}q+{{eval:a-1}}', M_C1_Q3, 'Terme ajouté non factorisé')])],
               [r'${{a}}^{k+1}-1={{a}}\times{{eval:a-1}}q+{{eval:a-1}}'
                r'={{eval:a-1}}\left(\textcolor{{{color:primary.0}}}{ {{a}}q+1 }\right)$.',
                r'${{a}}q+1$ est un entier : ${{a}}^{k+1}-1$ est un multiple de ${{eval:a-1}}$,'
                r' la propriété est héréditaire.'],
               'Remplace ${{a}}^k-1$ par ${{eval:a-1}}q$, puis mets ${{eval:a-1}}$ en facteur.',
               V_C1)],
    [spec('v0 : a = 4 → 3', 0, '3', 'correct', {'a': 4}),
     spec('Erreur : le −1 oublié', 0, '4', 'incorrect', {'a': 4},
          'Le développement donne $4^{k + 1} - 4$, pas $4^{k + 1}$ : il faut encore ajouter quelque'
          ' chose.'),
     spec('Erreur : signe', 0, '-3', 'incorrect', {'a': 4},
          'Vérifie le signe : on ajoute ce qu\'il faut pour passer de $-4$ à $-1$.'),
     spec('Erreur : −1 non multiplié', 0, '-1', 'incorrect', {'a': 4},
          'Développe $4\\left(4^k-1\\right)$ : le $-1$ est lui aussi multiplié par $4$.'),
     spec('v0 : a = 7 → 6', 0, '6', 'correct', {'a': 7}),
     spec('v1 : a = 4 → 4q + 1', 1, '4q+1', 'correct', {'a': 4}),
     spec('v1 : 1 + 4q accepté', 1, '1+4q', 'correct', {'a': 4}),
     spec('Erreur : terme ajouté oublié', 1, '4q', 'incorrect', {'a': 4},
          'Le $3$ ajouté se factorise aussi : $3=3\\times 1$.'),
     spec('Erreur : facteur oublié', 1, 'q+1', 'incorrect', {'a': 4},
          'Le facteur $4$ ne porte que sur $3 q$, pas sur le terme ajouté.'),
     spec('Erreur : non factorisé', 1, '4q+3', 'incorrect', {'a': 4},
          'Factorise tout par $3$ : il ne doit plus rester de $3$ à part.')],
    'Hérédité de « aⁿ − 1 est un multiple de a − 1 » : terme ajouté, puis factorisation',
    delay=90))

# C2 — somme au rang k + 1, TSPE-304
M_C2_DERNIER = 'C\'est le dernier terme de la somme au rang $k$ : au rang $k + 1$, on ajoute le terme suivant.'
M_C2_CIBLE = 'Tu as écrit ce que l\'on veut obtenir : ici, on cherche seulement le terme ajouté.'
M_C2_PAIR = 'Le terme ajouté est un nombre impair : remplace $n$ par $k + 1$ dans $2 n - 1$.'
M_C2_SUIV = 'Le terme ajouté est celui de rang $k + 1$ : c\'est $k + 1$ lui-même.'
ajouter('C2-application-recurrence-somme', modele(
    'Récurrence : écrire la somme au rang k + 1', N_REC, 'TSPE-304', 2,
    [variation(r'On veut démontrer par récurrence que, pour tout entier $n\geqslant 1$,'
               r' $1+3+\cdots+(2n-1)=n^2$. Pour l\'hérédité, on suppose que'
               r' $1+3+\cdots+(2k-1)=k^2$ pour un entier $k\geqslant 1$.'
               '\n\nComplète :\n\n$1+3+\\cdots+(2k-1)+\\big(2(k+1)-1\\big)=k^2+?$',
               [case('2k+1',
                     [erreur('2k-1', M_C2_DERNIER, 'Dernier terme du rang k'),
                      erreur('(k+1)^2', M_C2_CIBLE, 'Le résultat visé'),
                      erreur('2k+2', M_C2_PAIR, 'Le −1 oublié')])],
               [r'On remplace la somme des $k$ premiers termes par $k^2$ (hypothèse de'
                r' récurrence) ; le terme ajouté est $2(k+1)-1=\textcolor{{{color:primary.0}}}{2k+1}$.',
                r'$k^2+2k+1=(k+1)^2$ : la propriété est vraie au rang $k+1$.'],
               'Écris le terme de rang $k+1$ de la somme : remplace $n$ par $k + 1$ dans $2 n - 1$.'),
     variation(r'On veut démontrer par récurrence que, pour tout entier $n\geqslant 1$,'
               r' $1+2+\cdots+n=\dfrac{n(n+1)}{2}$. Pour l\'hérédité, on suppose que'
               r' $1+2+\cdots+k=\dfrac{k(k+1)}{2}$ pour un entier $k\geqslant 1$.'
               '\n\nComplète :\n\n$1+2+\\cdots+k+(k+1)=\\dfrac{k(k+1)}{2}+?$',
               [case('k+1',
                     [erreur('k', M_C2_DERNIER, 'Dernier terme du rang k'),
                      erreur('\\frac{(k+1)(k+2)}{2}', M_C2_CIBLE, 'Le résultat visé'),
                      erreur('k+2', M_C2_SUIV, 'Un rang de trop')])],
               [r'La somme jusqu\'à $k$ vaut $\dfrac{k(k+1)}{2}$ (hypothèse de récurrence) ; on'
                r' ajoute le terme $\textcolor{{{color:primary.0}}}{k+1}$.',
                r'$\dfrac{k(k+1)}{2}+(k+1)=\dfrac{(k+1)(k+2)}{2}$ : la propriété est vraie au'
                r' rang $k+1$.'],
               'Regarde ce qui sépare la somme au rang $k$ de la somme au rang $k+1$.')],
    [spec('v0 : 2k + 1', 0, '2k+1', 'correct'),
     spec('v0 : 1 + 2k accepté', 0, '1+2k', 'correct'),
     spec('Erreur : dernier terme du rang k', 0, '2k-1', 'incorrect', None, M_C2_DERNIER),
     spec('Erreur : résultat visé', 0, '(k+1)^2', 'incorrect', None, M_C2_CIBLE),
     spec('Erreur : −1 oublié', 0, '2k+2', 'incorrect', None, M_C2_PAIR),
     spec('v1 : k + 1', 1, 'k+1', 'correct'),
     spec('Erreur : dernier terme du rang k', 1, 'k', 'incorrect', None, M_C2_DERNIER),
     spec('Erreur : résultat visé', 1, '\\frac{(k+1)(k+2)}{2}', 'incorrect', None, M_C2_CIBLE),
     spec('Erreur : un rang de trop', 1, 'k+2', 'incorrect', None, M_C2_SUIV)],
    'Hérédité d\'une formule de somme : le terme ajouté au rang k + 1 (impairs, entiers)',
    delay=90))

# =============================================================================================
# D. Définition d'une limite · Cours
# =============================================================================================

# D1 — carte : tend vers +∞ (et −∞), TSPE-378
VERSO_INF = [
    r'La suite $(u_n)$ **tend vers $+\infty$** si tout intervalle de la forme $[A\,;+\infty[$'
    r' contient tous les termes $u_n$ à partir d\'un certain rang. On note'
    r' $\lim\limits_{n\to+\infty}u_n=+\infty$.',
    r'Elle **tend vers $-\infty$** si tout intervalle de la forme $]-\infty\,;A]$ contient tous'
    r' les termes $u_n$ à partir d\'un certain rang.']
ajouter('D1-cours-carte-limite-infinie', modele(
    'Cours : énoncer la définition d\'une suite qui tend vers l\'infini', N_DEF, 'TSPE-378', 1,
    [carte_v(r'Énonce la définition de « la suite $(u_n)$ tend vers $+\infty$ ».', VERSO_INF,
             r'Pense à un intervalle $[A\,;+\infty[$, aussi loin que l\'on veut.'),
     carte_v(r'Énonce la définition de « la suite $(u_n)$ tend vers $-\infty$ ».', VERSO_INF,
             r'Pense à un intervalle $]-\infty\,;A]$, aussi loin que l\'on veut.')],
    [], 'Carte de cours : définition de la limite +∞ (et −∞) d\'une suite', cours=True,
    carte=True))

# D2 — carte : converge vers ℓ, TSPE-380
VERSO_CV = [
    r'La suite $(u_n)$ **converge vers le réel $\ell$** si tout intervalle ouvert contenant'
    r' $\ell$ contient tous les termes $u_n$ à partir d\'un certain rang. On note'
    r' $\lim\limits_{n\to+\infty}u_n=\ell$.',
    r'Cette limite est unique. Une suite qui ne converge pas est dite **divergente**.']
ajouter('D2-cours-carte-limite-finie', modele(
    'Cours : énoncer la définition d\'une suite convergente', N_DEF, 'TSPE-380', 1,
    [carte_v(r'Énonce la définition de « la suite $(u_n)$ converge vers le réel $\ell$ ».',
             VERSO_CV, r'Pense à un intervalle ouvert autour de $\ell$, aussi petit que l\'on veut.'),
     carte_v(r'Que signifie « la suite $(u_n)$ est divergente » ?', VERSO_CV,
             'Commence par la définition d\'une suite convergente.')],
    [], 'Carte de cours : définition d\'une suite convergente vers ℓ', cours=True, carte=True))

# D3 — reconnaître « tend vers ±∞ », TSPE-378
H_D3 = ('Deux mots comptent : « tout » intervalle, et « tous les termes à partir d\'un certain'
        ' rang ».')
ajouter('D3-cours-reconnaitre-limite-infinie', modele(
    'Cours : reconnaître la définition d\'une limite infinie', N_DEF, 'TSPE-378', 2,
    [choix(r'Laquelle de ces phrases est la définition de « la suite $(u_n)$ tend vers'
           r' $+\infty$ » ?',
           r'tout intervalle $[A\,;+\infty[$ contient tous les termes $u_n$ à partir d\'un'
           ' certain rang',
           [r'tout intervalle $[A\,;+\infty[$ contient au moins un terme $u_n$',
            r'tout intervalle $[A\,;+\infty[$ contient tous les termes $u_n$, dès $u_0$',
            r'il existe un intervalle $[A\,;+\infty[$ qui contient tous les termes $u_n$ à partir'
            ' d\'un certain rang'],
           [r'Aussi grand que soit $A$, les termes finissent par être tous au-dessus de $A$ :'
            r' **tout** intervalle $[A\,;+\infty[$, **tous** les termes, **à partir d\'un certain'
            r' rang** (qui dépend de $A$).',
            r'« Au moins un terme » ne suffit pas : $u_n=n$ pour $n$ pair et $u_n=0$ sinon'
            r' ne tend pas vers $+\infty$.'], H_D3),
     choix(r'Laquelle de ces phrases est la définition de « la suite $(u_n)$ tend vers'
           r' $-\infty$ » ?',
           r'tout intervalle $]-\infty\,;A]$ contient tous les termes $u_n$ à partir d\'un'
           ' certain rang',
           [r'tout intervalle $]-\infty\,;A]$ contient au moins un terme $u_n$',
            r'tout intervalle $]-\infty\,;A]$ contient tous les termes $u_n$, dès $u_0$',
            r'il existe un intervalle $]-\infty\,;A]$ qui contient tous les termes $u_n$ à partir'
            ' d\'un certain rang'],
           [r'Aussi petit que soit $A$, les termes finissent par être tous au-dessous de $A$ :'
            r' **tout** intervalle $]-\infty\,;A]$, **tous** les termes, **à partir d\'un'
            r' certain rang**.',
            r'« Il existe un intervalle » dit seulement que la suite est majorée à partir d\'un'
            ' certain rang.'], H_D3)],
    specs_choix(0, 'définition', ['au moins un terme', 'dès u₀', 'il existe un intervalle'])
    + specs_choix(1, 'définition', ['au moins un terme', 'dès u₀', 'il existe un intervalle']),
    'Question de cours : la définition de « tend vers +∞ » (ou −∞) parmi des pièges', cours=True))

# D4 — reconnaître « converge vers ℓ », TSPE-380
H_D4 = ('La définition parle de **tout** intervalle ouvert contenant la limite, aussi petit soit-il,'
        ' et de tous les termes à partir d\'un certain rang.')
ajouter('D4-cours-reconnaitre-limite-finie', modele(
    'Cours : reconnaître la définition d\'une suite convergente', N_DEF, 'TSPE-380', 2,
    [choix(r'Laquelle de ces phrases est la définition de « la suite $(u_n)$ converge vers le'
           r' réel $\ell$ » ?',
           r'tout intervalle ouvert contenant $\ell$ contient tous les termes $u_n$ à partir'
           ' d\'un certain rang',
           [r'l\'intervalle $[\ell-1\,;\ell+1]$ contient tous les termes $u_n$ à partir d\'un'
            ' certain rang',
            r'tout intervalle ouvert contenant $\ell$ contient au moins un terme $u_n$',
            r'tout intervalle ouvert contenant $\ell$ contient tous les termes $u_n$, dès $u_0$'],
           [r'Aussi petit que soit l\'intervalle ouvert autour de $\ell$, les termes finissent'
            r' par y être tous : **tout** intervalle, **tous** les termes, **à partir d\'un'
            r' certain rang**.',
            r'Un seul intervalle fixé comme $[\ell-1\,;\ell+1]$ ne suffit pas : la suite'
            r' constante $u_n=\ell+0{,}5$ y reste sans tendre vers $\ell$.'],
           H_D4),
     choix(r'Laquelle de ces phrases dit que la suite $(u_n)$ converge vers $2$ ?',
           r'pour tout réel $r>0$, l\'intervalle $]2-r\,;2+r[$ contient tous les termes $u_n$ à'
           ' partir d\'un certain rang',
           [r'l\'intervalle $]1\,;3[$ contient tous les termes $u_n$ à partir d\'un certain rang',
            r'pour tout réel $r>0$, l\'intervalle $]2-r\,;2+r[$ contient au moins un terme $u_n$',
            r'les termes $u_n$ se rapprochent de $2$ en restant tous inférieurs à $2$'],
           [r'Les intervalles $]2-r\,;2+r[$, pour tous les $r>0$, sont des intervalles ouverts'
            r' contenant $2$, aussi petits que l\'on veut : c\'est la définition.',
            r'$]1\,;3[$ seul ne suffit pas ($u_n=2{,}5$ y reste), et une suite convergente peut'
            ' avoir des termes au-dessus de sa limite.'], H_D4)],
    specs_choix(0, 'définition', ['intervalle fixé', 'au moins un terme', 'dès u₀'])
    + specs_choix(1, 'pour tout r', ['intervalle fixé', 'au moins un terme',
                                     'termes inférieurs']),
    'Question de cours : la définition de « converge vers ℓ » parmi des pièges', cours=True))

# D5 — négation, TSPE-302 (point de Logique : modèle rangé sous Logique)
H_D5 = ('Pour nier, on échange « tout » et « il existe », et on nie la fin de la phrase.')
ajouter('D5-cours-negation-definition-limite', modele(
    'Cours : nier la définition d\'une limite de suite', N_NEG, 'TSPE-302', 2,
    [choix(r'La suite $(u_n)$ tend vers $+\infty$ lorsque : pour tout réel $A$, il existe un rang'
           r' $N$ tel que, pour tout $n\geqslant N$, $u_n\geqslant A$. Que signifie « $(u_n)$ ne'
           r' tend pas vers $+\infty$ » ?',
           r'il existe un réel $A$ tel que, pour tout rang $N$, il y a un entier $n\geqslant N$'
           r' avec $u_n<A$',
           [r'pour tout réel $A$ et pour tout entier $n$, $u_n<A$',
            r'$(u_n)$ tend vers $-\infty$',
            r'il existe un réel $A$ tel que, pour tout entier $n$, $u_n<A$'],
           [r'On échange « pour tout » et « il existe », et on nie $u_n\geqslant A$ en'
            r' $u_n<A$ : il existe $A$ tel que, pour tout $N$, il existe $n\geqslant N$ avec'
            r' $u_n<A$.',
            r'« $u_n<A$ pour tout $n$ » (suite majorée) entraîne la négation, mais dit plus :'
            r' $u_n=n$ pour $n$ pair, $0$ sinon, ne tend pas vers $+\infty$ sans être majorée.'],
           H_D5),
     choix(r'La suite $(u_n)$ converge vers $\ell$ lorsque : tout intervalle ouvert $I$ contenant'
           r' $\ell$ contient tous les termes $u_n$ à partir d\'un certain rang. Que signifie'
           r' « $(u_n)$ ne converge pas vers $\ell$ » ?',
           r'il existe un intervalle ouvert $I$ contenant $\ell$ tel que, pour tout rang $N$, il'
           r' y a un entier $n\geqslant N$ avec $u_n$ hors de $I$',
           [r'aucun terme $u_n$ n\'appartient à un intervalle ouvert contenant $\ell$',
            r'$(u_n)$ tend vers $+\infty$',
            r'pour tout intervalle ouvert $I$ contenant $\ell$, aucun terme $u_n$ n\'est dans $I$'
            ' à partir d\'un certain rang'],
           [r'« Tout intervalle » devient « il existe un intervalle », et « tous les termes à'
            r' partir d\'un certain rang » devient « quel que soit le rang, un terme plus loin'
            r' sort de $I$ ».',
            r'Tendre vers $+\infty$ est une façon, parmi d\'autres, de ne pas converger vers'
            r' $\ell$.'], H_D5)],
    specs_choix(0, 'négation', ['aucun terme', '−∞', 'majorée'])
    + specs_choix(1, 'négation', ['aucun terme', '+∞', 'pour tout I']),
    'Question de cours : négation de « tend vers +∞ » et de « converge vers ℓ »', cours=True))

# =============================================================================================
# E. Opérations · Cours
# =============================================================================================

# E1 — carte : formes indéterminées, TSPE-382
VERSO_FI = [
    r'Les **formes indéterminées** sont les cas où les règles d\'opération ne permettent pas de'
    r' conclure directement :' '\n\n'
    r'$$\infty-\infty,\qquad 0\times\infty,\qquad \frac{\infty}{\infty},\qquad \frac{0}{0}.$$',
    r'Pour « lever l\'indétermination », on transforme l\'écriture : par exemple, factoriser'
    r' par le terme prépondérant.']
ajouter('E1-cours-carte-formes-indeterminees', modele(
    'Cours : énoncer les formes indéterminées', N_OPS, 'TSPE-382', 1,
    [carte_v('Quelles sont les quatre formes indéterminées ?', VERSO_FI,
             'Une pour la somme, une pour le produit, deux pour le quotient.'),
     carte_v(r'Qu\'appelle-t-on une forme indéterminée, pour une limite de suite ?', VERSO_FI,
             r'Pense à $n^2-n$ : chaque terme tend vers $+\infty$.')],
    [], 'Carte de cours : les quatre formes indéterminées', cours=True, carte=True))

# =============================================================================================
# F. Suites géométriques · Cours
# =============================================================================================

# F1 — carte : comportement de qⁿ, TSPE-383
VERSO_Q = [
    r'Soit $q$ un réel. Pour la suite $(q^n)$ :' '\n\n'
    r'- si $q>1$, $\lim\limits_{n\to+\infty}q^n=+\infty$ ;' '\n'
    r'- si $q=1$, la suite est constante, égale à $1$ ;' '\n'
    r'- si $-1<q<1$, $\lim\limits_{n\to+\infty}q^n=0$ ;' '\n'
    r'- si $q\leqslant -1$, la suite n\'a pas de limite.']
ajouter('F1-cours-carte-limite-de-q-puissance-n', modele(
    'Cours : énoncer la limite de qⁿ selon q', N_GEO, 'TSPE-383', 1,
    [carte_v(r'Énonce le comportement de la suite $(q^n)$ selon les valeurs du réel $q$.',
             VERSO_Q, 'Il y a quatre cas : au-delà de $1$, égal à $1$, entre $-1$ et $1$, et'
             ' au-dessous.'),
     carte_v(r'Pour quelles valeurs du réel $q$ la suite $(q^n)$ converge-t-elle, et vers quoi ?',
             VERSO_Q, r'Essaie $q=2$, $q=0{,}5$, $q=-0{,}5$ et $q=-2$.')],
    [], 'Carte de cours : limite de qⁿ selon le réel q', cours=True, carte=True))

# F2 — valeurs de q, TSPE-383
H_F2 = r'Teste quelques valeurs : $q=2$, $q=1$, $q=0{,}5$, $q=-0{,}5$, $q=-1$, $q=-2$.'
ajouter('F2-cours-valeurs-de-q', modele(
    'Cours : selon q, la suite qⁿ converge, tend vers 0 ou n\'a pas de limite', N_GEO, 'TSPE-383',
    2,
    [choix(r'Pour quelles valeurs du réel $q$ la suite $(q^n)$ converge-t-elle ?',
           r'$-1<q\leqslant 1$', [r'$-1<q<1$', r'$q<1$', r'$0<q\leqslant 1$'],
           [r'Si $-1<q<1$, $q^n$ tend vers $0$ ; si $q=1$, la suite est constante égale à $1$ :'
            r' elle converge aussi.',
            r'Si $q\leqslant -1$, elle n\'a pas de limite ; si $q>1$, elle tend vers $+\infty$.'],
           H_F2),
     choix(r'Pour quelles valeurs du réel $q$ la suite $(q^n)$ tend-elle vers $0$ ?',
           r'$-1<q<1$', [r'$0<q<1$', r'$q<1$', r'$-1\leqslant q\leqslant 1$'],
           [r'Pour $-1<q<1$, $q^n$ tend vers $0$, y compris pour $q$ négatif : les termes'
            r' changent de signe mais se rapprochent de $0$.',
            r'Pour $q=-1$, la suite vaut $1$, $-1$, $1$… et pour $q=1$, elle vaut $1$.'], H_F2),
     choix(r'Pour quelles valeurs du réel $q$ la suite $(q^n)$ n\'a-t-elle pas de limite ?',
           r'$q\leqslant -1$', [r'$q<-1$', r'$q<0$', r'$q>1$'],
           [r'Pour $q\leqslant -1$, les termes changent de signe sans se rapprocher de $0$ : pas'
            r' de limite. C\'est vrai aussi pour $q=-1$ ($1$, $-1$, $1$…).',
            r'Pour $q>1$, la suite a une limite : $+\infty$.'], H_F2)],
    specs_choix(0, '−1 < q ⩽ 1', ['q = 1 oublié', 'q < 1', 'q positif'])
    + specs_choix(1, '−1 < q < 1', ['q positif', 'q < 1', 'bornes comprises'])
    + specs_choix(2, 'q ⩽ −1', ['−1 oublié', 'q < 0', 'q > 1']),
    'Question de cours : valeurs de q pour lesquelles qⁿ converge, tend vers 0, n\'a pas de'
    ' limite (q négatif compris)', cours=True))

# =============================================================================================
# G. Comparaison et encadrement · Cours
# =============================================================================================

# G1 — carte : comparaison et gendarmes, TSPE-381
VERSO_COMP = [
    r'Soit $(u_n)$, $(v_n)$ et $(w_n)$ trois suites.' '\n\n'
    r'- Si $u_n\leqslant v_n$ à partir d\'un certain rang et si'
    r' $\lim\limits_{n\to+\infty}u_n=+\infty$, alors $\lim\limits_{n\to+\infty}v_n=+\infty$.' '\n'
    r'- Si $u_n\leqslant v_n$ à partir d\'un certain rang et si'
    r' $\lim\limits_{n\to+\infty}v_n=-\infty$, alors $\lim\limits_{n\to+\infty}u_n=-\infty$.',
    r'**Théorème des gendarmes** : si $v_n\leqslant u_n\leqslant w_n$ à partir d\'un certain'
    r' rang et si $(v_n)$ et $(w_n)$ convergent vers le même réel $\ell$, alors $(u_n)$ converge'
    r' vers $\ell$.']
ajouter('G1-cours-carte-comparaison-et-gendarmes', modele(
    'Cours : énoncer les théorèmes de comparaison et des gendarmes', N_COMP, 'TSPE-381', 1,
    [carte_v('Énonce les théorèmes de comparaison pour les limites infinies de suites.',
             VERSO_COMP, r'Une suite plus grande qu\'une suite qui tend vers $+\infty$…'),
     carte_v('Énonce le théorème des gendarmes pour les suites.', VERSO_COMP,
             'Deux suites qui encadrent la troisième et qui ont la même limite.')],
    [], 'Carte de cours : théorèmes de comparaison et théorème des gendarmes', cours=True,
    carte=True))

# =============================================================================================
# H. Convergence monotone · Cours
# =============================================================================================

# H1 — carte : convergence monotone, TSPE-384
VERSO_MONO = [
    r'**Théorème** (admis) : toute suite croissante et majorée converge ; toute suite'
    r' décroissante et minorée converge.',
    r'Une suite croissante **non majorée** tend vers $+\infty$ ; une suite décroissante non'
    r' minorée tend vers $-\infty$.',
    r'Si $(u_n)$ est croissante et majorée par $M$, sa limite $\ell$ vérifie'
    r' $\ell\leqslant M$ (pas forcément $\ell=M$).']
ajouter('H1-cours-carte-convergence-monotone', modele(
    'Cours : énoncer le théorème de convergence monotone', N_MONO, 'TSPE-384', 1,
    [carte_v('Énonce le théorème de convergence monotone.', VERSO_MONO,
             'Deux propriétés réunies : un sens de variation et une borne.'),
     carte_v('Que peut-on dire d\'une suite croissante qui n\'est pas majorée ?', VERSO_MONO,
             'Elle monte toujours, et ne reste sous aucun nombre.')],
    [], 'Carte de cours : convergence monotone, suite croissante non majorée', cours=True,
    carte=True))

# =============================================================================================
# I. Convergence monotone · Applications
# =============================================================================================

# I1 — encadrer la limite, TSPE-384
M_I1_MAJ = 'Cette borne vient de la majoration : elle va de l\'autre côté de $\\ell$.'
M_I1_MIN = 'Cette borne vient de la minoration : elle va de l\'autre côté de $\\ell$.'
M_I1_U0 = ('La suite part de $u_0$ et monte : sa limite est au-dessus de $u_0$, pas au-dessous.')
M_I1_U0D = ('La suite part de $u_0$ et descend : sa limite est au-dessous de $u_0$, pas'
            ' au-dessus.')
H_I1 = ('Une inégalité large vraie pour tous les termes reste vraie à la limite. Cherche ce que'
        ' le sens de variation dit de chaque terme par rapport à $u_0$.')
ajouter('I1-application-encadrer-la-limite', modele(
    'Convergence monotone : encadrer la limite', N_MONO, 'TSPE-384', 2,
    [variation(r'La suite $(u_n)$ est croissante, $u_0={{a}}$, et $u_n\leqslant {{m}}$ pour tout'
               r' entier naturel $n$. Elle converge donc vers un réel $\ell$.'
               '\n\nComplète l\'encadrement de $\\ell$ que l\'on peut en déduire :'
               '\n\n$?\\leqslant\\ell\\leqslant ?$',
               [case('{{a}}', [erreur('{{m}}', M_I1_MAJ, 'Bornes échangées')]),
                case('{{m}}', [erreur('{{a}}', M_I1_U0, 'Bornes échangées')])],
               [r'$(u_n)$ est croissante : $u_n\geqslant u_0={{a}}$ pour tout $n$. Elle est'
                r' majorée par ${{m}}$ : $u_n\leqslant {{m}}$.',
                r'Ces inégalités larges passent à la limite :'
                r' $\textcolor{{{color:primary.0}}}{ {{a}} }\leqslant\ell\leqslant'
                r'\textcolor{{{color:primary.0}}}{ {{m}} }$.'],
               H_I1, [var('a', '-5..5'), var('m', '6..15')]),
     variation(r'La suite $(u_n)$ est décroissante, $u_0={{a}}$, et $u_n\geqslant {{m}}$ pour tout'
               r' entier naturel $n$. Elle converge donc vers un réel $\ell$.'
               '\n\nComplète l\'encadrement de $\\ell$ que l\'on peut en déduire :'
               '\n\n$?\\leqslant\\ell\\leqslant ?$',
               [case('{{m}}', [erreur('{{a}}', M_I1_U0D, 'Bornes échangées')]),
                case('{{a}}', [erreur('{{m}}', M_I1_MIN, 'Bornes échangées')])],
               [r'$(u_n)$ est décroissante : $u_n\leqslant u_0={{a}}$ pour tout $n$. Elle est'
                r' minorée par ${{m}}$ : $u_n\geqslant {{m}}$.',
                r'Ces inégalités larges passent à la limite :'
                r' $\textcolor{{{color:primary.0}}}{ {{m}} }\leqslant\ell\leqslant'
                r'\textcolor{{{color:primary.0}}}{ {{a}} }$.'],
               H_I1, [var('a', '6..15'), var('m', '-5..5')]),
     variation(r'On a démontré par récurrence que, pour tout entier naturel $n$,'
               r' ${{m}}\leqslant u_n\leqslant u_{n+1}\leqslant {{a}}$.'
               '\n\nLa suite $(u_n)$ converge vers un réel $\\ell$. Complète l\'encadrement de'
               ' $\\ell$ que l\'on peut en déduire :\n\n$?\\leqslant\\ell\\leqslant ?$',
               [case('{{m}}', [erreur('{{a}}', M_I1_MAJ, 'Bornes échangées')]),
                case('{{a}}', [erreur('{{m}}', M_I1_MIN, 'Bornes échangées')])],
               [r'$u_n\leqslant u_{n+1}$ : la suite est croissante ; $u_n\leqslant {{a}}$ : elle'
                r' est majorée. Elle converge donc (convergence monotone).',
                r'${{m}}\leqslant u_n\leqslant {{a}}$ pour tout $n$ passe à la limite :'
                r' $\textcolor{{{color:primary.0}}}{ {{m}} }\leqslant\ell\leqslant'
                r'\textcolor{{{color:primary.0}}}{ {{a}} }$.'],
               'Une inégalité large vraie pour tous les termes reste vraie à la limite.',
               [var('m', '0..3'), var('a', '4..9')])],
    [spec('v0 : a = 2, m = 10', 0, ['2', '10'], 'correct', {'a': 2, 'm': 10}),
     spec('Erreur : bornes échangées', 0, ['10', '2'], 'incorrect', {'a': 2, 'm': 10}),
     spec('v1 : m = 1, a = 8', 1, ['1', '8'], 'correct', {'a': 8, 'm': 1}),
     spec('Erreur : bornes échangées', 1, ['8', '1'], 'incorrect', {'a': 8, 'm': 1}),
     spec('v2 : m = 2, a = 5', 2, ['2', '5'], 'correct', {'m': 2, 'a': 5}),
     spec('Erreur : bornes échangées', 2, ['5', '2'], 'incorrect', {'m': 2, 'a': 5})],
    'Encadrer la limite d\'une suite monotone et bornée : u₀ et la borne (croissante majorée,'
    ' décroissante minorée, encadrement par récurrence)', delay=90))

# =============================================================================================
# J. Choisir une méthode · Méthodes
# =============================================================================================

# J1 — quelle méthode pour cette limite ?, TSPE-385
M_OPS = 'les opérations sur les limites, directement'
M_FI = 'factoriser par le terme prépondérant (forme indéterminée)'
M_GEND = 'un encadrement et le théorème des gendarmes'
M_COMP = 'une minoration et un théorème de comparaison'
M_Q = r'la limite de $q^n$ (suite géométrique)'
M_MONO = 'montrer que la suite est monotone et bornée'
H_J1 = ('Regarde d\'abord la forme de $u_n$ : somme ou produit de limites connues ? forme'
        ' indéterminée ? terme qui oscille ? puissance $q^n$ ? suite définie par récurrence ?')
Q_J1 = ' Sans faire de calcul : quelle méthode est la plus adaptée pour étudier sa limite ?'
ajouter('J1-methode-quelle-methode-pour-une-limite', modele(
    'Méthode : choisir comment étudier la limite d\'une suite', N_LIM, 'TSPE-385', 2,
    [choix(r'La suite $(u_n)$ est définie par $u_n=n^2+\sqrt{n}$.' + Q_J1, M_OPS,
           [M_FI, M_GEND, M_MONO],
           [r'$n^2$ et $\sqrt{n}$ tendent tous les deux vers $+\infty$ : leur somme aussi. Pas de'
            ' forme indéterminée, les opérations suffisent.'], H_J1),
     choix(r'La suite $(u_n)$ est définie par $u_n=n^2-5n$.' + Q_J1, M_FI,
           [M_OPS, M_GEND, M_Q],
           [r'$n^2\to+\infty$ et $-5n\to-\infty$ : forme « $\infty-\infty$ ». On factorise par'
            r' $n^2$ : $u_n=n^2\left(1-\dfrac{5}{n}\right)$.'], H_J1),
     choix(r'La suite $(u_n)$ est définie pour $n\geqslant 1$ par'
           r' $u_n=\dfrac{(-1)^n}{n}$.' + Q_J1, M_GEND,
           [M_OPS, M_COMP, M_MONO],
           [r'$(-1)^n$ n\'a pas de limite, mais $-\dfrac{1}{n}\leqslant u_n\leqslant\dfrac{1}{n}$,'
            r' et les deux bornes tendent vers $0$ : on conclut par les gendarmes.'], H_J1),
     choix(r'La suite $(u_n)$ est définie par $u_n=n+\cos n$.' + Q_J1, M_COMP,
           [M_OPS, M_FI, M_MONO],
           [r'$\cos n$ n\'a pas de limite, mais $\cos n\geqslant -1$, donc $u_n\geqslant n-1$,'
            r' qui tend vers $+\infty$ : par comparaison, $u_n$ tend vers $+\infty$.'], H_J1),
     choix(r'La suite $(u_n)$ est définie par $u_n=5\times0{,}8^n+2$.' + Q_J1, M_Q,
           [M_FI, M_GEND, M_MONO],
           [r'$-1<0{,}8<1$, donc $0{,}8^n$ tend vers $0$, puis $u_n$ tend vers $2$ par'
            ' opérations.'], H_J1),
     choix(r'La suite $(u_n)$ est définie par $u_0=1$ et $u_{n+1}=\sqrt{u_n+2}$. On n\'a pas'
           r' d\'expression de $u_n$ en fonction de $n$.' + Q_J1, M_MONO,
           [M_OPS, M_FI, M_Q],
           [r'Sans forme explicite, on montre (par récurrence) que la suite est croissante et'
            ' majorée : elle converge par le théorème de convergence monotone.'], H_J1)],
    specs_choix(0, 'opérations', ['forme indéterminée', 'gendarmes', 'monotone'])
    + specs_choix(1, 'factoriser', ['opérations', 'gendarmes', 'qⁿ'])
    + specs_choix(2, 'gendarmes', ['opérations', 'comparaison', 'monotone'])
    + specs_choix(3, 'comparaison', ['opérations', 'forme indéterminée', 'monotone'])
    + specs_choix(4, 'qⁿ', ['forme indéterminée', 'gendarmes', 'monotone'])
    + specs_choix(5, 'monotone et bornée', ['opérations', 'forme indéterminée', 'qⁿ']),
    'Choisir la démarche sans calculer : opérations, terme prépondérant, gendarmes,'
    ' comparaison, qⁿ ou convergence monotone', delay=60))

# J2 — montrer qu'une suite récurrente converge : étapes, TSPE-385
H_J2 = ('Le théorème de convergence monotone a deux hypothèses : il faut les avoir établies avant'
        ' de l\'appliquer.')
ajouter('J2-methode-convergence-suite-recurrente-etapes', modele(
    'Méthode : montrer qu\'une suite récurrente converge (étapes)', N_LIM, 'TSPE-385', 2,
    [ranger(r'La suite $(u_n)$ est définie par $u_0=0$ et $u_{n+1}=\sqrt{u_n+2}$. On veut'
            ' montrer qu\'elle converge. Remets les étapes dans l\'ordre.',
            [r'Démontrer par récurrence que, pour tout $n$, $0\leqslant u_n\leqslant u_{n+1}'
             r'\leqslant 2$.',
             r'En déduire que $(u_n)$ est croissante et majorée par $2$.',
             'Appliquer le théorème de convergence monotone.',
             r'Conclure : $(u_n)$ converge vers un réel $\ell$ tel que $0\leqslant\ell\leqslant 2$.'],
            ['La récurrence établit en une fois la monotonie et la majoration.',
             'Ces deux propriétés sont les hypothèses du théorème, qui donne la convergence.'],
            H_J2),
     ranger(r'La suite $(u_n)$ est définie par $u_0=5$ et $u_{n+1}=0{,}5u_n+1$. On veut montrer'
            ' qu\'elle converge. Remets les étapes dans l\'ordre.',
            [r'Démontrer par récurrence que, pour tout $n$, $2\leqslant u_{n+1}\leqslant u_n'
             r'\leqslant 5$.',
             r'En déduire que $(u_n)$ est décroissante et minorée par $2$.',
             'Appliquer le théorème de convergence monotone.',
             r'Conclure : $(u_n)$ converge vers un réel $\ell$ tel que $2\leqslant\ell\leqslant 5$.'],
            ['La récurrence établit en une fois la monotonie et la minoration.',
             'Ces deux propriétés sont les hypothèses du théorème, qui donne la convergence.'],
            H_J2)],
    specs_ranger(0, ORDRES['J2-0']) + specs_ranger(1, ORDRES['J2-1']),
    'Remettre dans l\'ordre : récurrence (monotone et bornée), théorème de convergence monotone,'
    ' conclusion', delay=90))

# J3 — montrer qu'une suite tend vers +∞ : que chercher ?, TSPE-385
H_J3 = ('Pour une limite $+\\infty$, il faut une suite qui « pousse » $u_n$ vers le haut, ou un'
        ' théorème sur le sens de variation.')
ajouter('J3-methode-montrer-une-limite-infinie', modele(
    'Méthode : montrer qu\'une suite tend vers +∞', N_LIM, 'TSPE-385', 2,
    [choix(r'La suite $(u_n)$ est définie par $u_n=n^2+(-1)^n$. On veut montrer qu\'elle tend'
           r' vers $+\infty$. Sans faire de calcul : que faut-il chercher ?',
           r'une minoration de $u_n$ par une suite qui tend vers $+\infty$',
           [r'une majoration de $u_n$ par une suite qui tend vers $+\infty$',
            r'le sens de variation de $(-1)^n$',
            r'un encadrement de $u_n$ par deux suites qui convergent'],
           [r'$(-1)^n\geqslant -1$, donc $u_n\geqslant n^2-1$, qui tend vers $+\infty$ : par'
            ' comparaison, $u_n$ tend vers $+\\infty$.',
            r'Une majoration par une suite qui tend vers $+\infty$ ne permet pas de conclure.'],
           H_J3),
     choix(r'La suite $(u_n)$ est croissante. On veut montrer qu\'elle tend vers $+\infty$. Sans'
           ' faire de calcul : que faut-il montrer de plus ?',
           'qu\'elle n\'est pas majorée',
           [r'qu\'elle est minorée par $u_0$', 'qu\'elle est majorée',
            'rien : une suite croissante tend toujours vers $+\\infty$'],
           [r'Une suite croissante non majorée tend vers $+\infty$. Si elle était majorée, elle'
            ' convergerait.',
            r'Exemple : $u_n=1-\dfrac{1}{n+1}$ est croissante et converge vers $1$.'], H_J3),
     choix(r'La suite $(u_n)$ est définie par $u_n=3\times1{,}2^n$. On veut montrer qu\'elle tend'
           r' vers $+\infty$. Sans faire de calcul : que faut-il utiliser ?',
           r'la limite de $q^n$ avec $q=1{,}2>1$',
           [r'un encadrement de $u_n$ par deux suites qui convergent',
            r'une majoration de $u_n$',
            r'une factorisation par le terme prépondérant'],
           [r'$1{,}2>1$, donc $1{,}2^n$ tend vers $+\infty$ ; multiplié par $3>0$, $u_n$ aussi.'],
           H_J3)],
    specs_choix(0, 'minoration', ['majoration', 'variation de (−1)ⁿ', 'gendarmes'])
    + specs_choix(1, 'non majorée', ['minorée', 'majorée', 'rien'])
    + specs_choix(2, 'qⁿ avec q > 1', ['gendarmes', 'majoration', 'factoriser']),
    'Choisir la démarche sans calculer pour une limite +∞ : minoration, croissante non majorée,'
    ' qⁿ avec q > 1', delay=60))

# =============================================================================================
# K. Phénomènes d'évolution · Problèmes
# =============================================================================================

# K1 — interpréter une limite, TSPE-387
H_K1 = ('Écris la limite de la suite, puis traduis-la dans la situation : que devient la'
        ' population au bout d\'un très grand nombre d\'années ?')
M_K1_ZERO = ('Le terme ${{c}}\\times0{,}8^n$ tend vers $0$, mais le nombre ajouté, lui, reste.')
M_K1_U0 = ('C\'est la population de départ : à long terme, elle change.')
M_K1_INF = ('Une puissance d\'un nombre entre $0$ et $1$ tend vers $0$ : la population ne'
            ' grandit pas sans limite.')
ajouter('K1-probleme-interpreter-une-limite', modele(
    'Évolution d\'une population : interpréter une limite', N_EVO, 'TSPE-387', 2,
    [choix(r'Une population de poissons compte ${{p}}$ individus en 2025 et diminue de'
           r' ${{t}}~\%$ chaque année. On note $u_n$ le nombre de poissons en $2025+n$ :'
           r' $u_n={{p}}\times{{eval:1-t/100;d}}^n$. Que devient la population à long terme ?',
           'elle tend vers $0$ : l\'espèce disparaît',
           [r'elle se stabilise autour de ${{p}}$',
            'elle augmente sans limite',
            r'elle se stabilise autour de ${{eval:p*(1-t/100)}}$'],
           [r'$0<{{eval:1-t/100;d}}<1$, donc ${{eval:1-t/100;d}}^n$ tend vers $0$, et $u_n$ aussi.',
            'À long terme, la population s\'éteint (en pratique, dès qu\'elle passe sous'
            ' $1$).'], H_K1, [var('a', '4..18'), var('p', '{{eval:500*a}}'), var('t', '5|10|15|20|25|30')]),
     choix(r'Une population de bactéries compte ${{p}}$ individus et augmente de ${{t}}~\%$ par'
           r' heure. On note $u_n$ le nombre de bactéries au bout de $n$ heures :'
           r' $u_n={{p}}\times{{eval:1+t/100;d}}^n$. Que devient la population à long terme ?',
           r'elle augmente sans limite : $\displaystyle\lim_{n\to+\infty}u_n=+\infty$',
           [r'elle se stabilise autour de ${{p}}$',
            'elle tend vers $0$',
            r'elle se stabilise autour de ${{eval:p*(1+t/100)}}$'],
           [r'${{eval:1+t/100;d}}>1$, donc ${{eval:1+t/100;d}}^n$ tend vers $+\infty$ ; multiplié'
            r' par ${{p}}>0$, $u_n$ aussi.',
            'Le modèle ne vaut que tant que la place et la nourriture ne manquent pas.'], H_K1,
           [var('a', '1..9'), var('p', '{{eval:100*a}}'), var('t', '5|10|15|20|25|30')]),
     variation(r'Une réserve compte un troupeau. Chaque année, $20~\%$ des animaux'
               r' quittent la réserve et ${{b}}$ animaux y sont introduits. On montre que le'
               r' nombre d\'animaux au bout de $n$ années est'
               r' $u_n={{c}}\times0{,}8^n+{{eval:5*b}}$.'
               '\n\nVers quel nombre d\'animaux le troupeau tend-il à long terme ?\n\n$?$',
               [case('{{eval:5*b}}',
                     [erreur('0', M_K1_ZERO, 'Tout tend vers 0'),
                      erreur('{{eval:c+5*b}}', M_K1_U0, 'Population de départ'),
                      erreur('+\\infty', M_K1_INF, 'Croissance sans limite')])],
               [r'$-1<0{,}8<1$, donc $0{,}8^n$ tend vers $0$ et ${{c}}\times0{,}8^n$ aussi.',
                r'Donc $u_n$ tend vers $\textcolor{{{color:primary.0}}}{ {{eval:5*b}} }$ : le'
                r' troupeau se stabilise autour de ${{eval:5*b}}$ animaux.'],
               'Cherche la limite de $0{,}8^n$, puis celle de $u_n$.',
               [var('b', '10|20|30|40|50|60'), var('c', '-200|-100|-50|50|100|200|300|400')],
               ['c+5*b > 0'])],
    specs_choix(0, 'disparaît', ['stable à p', '+∞', 'stable à u₁'], {'a': 10, 'p': 5000, 't': 10})
    + specs_choix(1, '+∞', ['stable à p', '0', 'stable à u₁'], {'a': 3, 'p': 300, 't': 10})
    + [spec('v2 : 150', 2, '150', 'correct', {'b': 30, 'c': 100}),
       spec('Erreur : tout tend vers 0', 2, '0', 'incorrect', {'b': 30, 'c': 100},
            'Le terme $100\\times0{,}8^n$ tend vers $0$, mais le nombre ajouté, lui, reste.'),
       spec('Erreur : population de départ', 2, '250', 'incorrect', {'b': 30, 'c': 100},
            M_K1_U0),
       spec('Erreur : +∞', 2, '+\\infty', 'incorrect', {'b': 30, 'c': 100}, M_K1_INF)],
    'Interpréter la limite d\'une population : extinction, croissance sans limite,'
    ' stabilisation', delay=90))

# K2 — somme géométrique en situation, TSPE-387
H_K2 = ('Écris la somme des $n+1$ premiers termes d\'une suite géométrique, puis cherche la limite'
        ' de $q^{n+1}$.')
M_K2_PREM = 'C\'est seulement le premier terme : les suivants s\'y ajoutent.'
M_K2_Q = ('Dans $\\dfrac{1-q^{n+1}}{1-q}$, on divise par $1 - q$, pas par $q$.')
M_K2_INF = ('Une somme d\'une infinité de termes positifs peut rester finie : regarde la limite'
            ' de $q^{n + 1}$.')
ajouter('K2-probleme-limite-d-une-somme-geometrique', modele(
    'Somme géométrique en situation : limite de la somme', N_EVO, 'TSPE-387', 2,
    [variation(r'On lâche une balle d\'une hauteur de ${{h}}~\unit{m}$. Après chaque rebond, elle'
               r' remonte à ${{r}}~\%$ de la hauteur précédente. On note $S_n$ la somme des'
               r' longueurs des $n+1$ premières descentes :'
               r' $S_n={{h}}+{{h}}\times{{eval:r/100;d}}+\cdots+{{h}}\times{{eval:r/100;d}}^n$.'
               '\n\nQuelle est la limite de $S_n$ (en mètres) ?\n\n$?$',
               [case('{{eval:h/(1-r/100)}}',
                     [erreur('{{h}}', M_K2_PREM, 'Premier terme'),
                      erreur('{{eval:h/(r/100)}}', M_K2_Q, 'Division par q'),
                      erreur('+\\infty', M_K2_INF, 'Somme infinie')])],
               [r'$S_n={{h}}\times\dfrac{1-{{eval:r/100;d}}^{n+1}}{1-{{eval:r/100;d}}}$.',
                r'$0<{{eval:r/100;d}}<1$, donc ${{eval:r/100;d}}^{n+1}$ tend vers $0$ :'
                r' $S_n$ tend vers $\dfrac{ {{h}} }{ {{eval:1-r/100;d}} }'
                r'=\textcolor{{{color:primary.0}}}{ {{eval:h/(1-r/100)}} }$.'],
               H_K2, [var('h', '1..5'), var('r', '20|60|75|80')]),
     variation(r'Lina fait un premier versement de ${{v}}~\unit{€}$ sur un compte, puis chaque'
               r' mois un versement inférieur de ${{p}}~\%$ au précédent. On note $S_n$ le total'
               r' versé après $n+1$ versements :'
               r' $S_n={{v}}+{{v}}\times{{eval:1-p/100;d}}+\cdots+{{v}}\times{{eval:1-p/100;d}}^n$.'
               '\n\nVers quel montant total (en euros) $S_n$ tend-il ?\n\n$?$',
               [case('{{eval:v/(p/100)}}',
                     [erreur('{{v}}', M_K2_PREM, 'Premier terme'),
                      erreur('{{eval:v/(1-p/100)}}', M_K2_Q, 'Division par q'),
                      erreur('+\\infty', M_K2_INF, 'Somme infinie')])],
               [r'$S_n={{v}}\times\dfrac{1-{{eval:1-p/100;d}}^{n+1}}{1-{{eval:1-p/100;d}}}$.',
                r'$0<{{eval:1-p/100;d}}<1$, donc ${{eval:1-p/100;d}}^{n+1}$ tend vers $0$ :'
                r' $S_n$ tend vers $\dfrac{ {{v}} }{ {{eval:p/100;d}} }'
                r'=\textcolor{{{color:primary.0}}}{ {{eval:v/(p/100)}} }$.'],
               H_K2, [var('a', '1..9'), var('v', '{{eval:100*a}}'), var('p', '10|20|25')])],
    [spec('v0 : h = 2, r = 75 → 8', 0, '8', 'correct', {'h': 2, 'r': 75}),
     spec('Erreur : premier terme', 0, '2', 'incorrect', {'h': 2, 'r': 75}, M_K2_PREM),
     spec('Erreur : division par q (r = 75)', 0, '\\frac{8}{3}', 'incorrect', {'h': 2, 'r': 75},
          M_K2_Q),
     spec('v0 : h = 3, r = 60 → 7,5', 0, '7{,}5', 'correct', {'h': 3, 'r': 60}),
     spec('Erreur : division par q (r = 60)', 0, '5', 'incorrect', {'h': 3, 'r': 60}, M_K2_Q),
     spec('Erreur : +∞', 0, '+\\infty', 'incorrect', {'h': 3, 'r': 60}, M_K2_INF),
     spec('v1 : v = 200, p = 10 → 2000', 1, '2000', 'correct', {'a': 2, 'v': 200, 'p': 10}),
     spec('Erreur : premier terme', 1, '200', 'incorrect', {'a': 2, 'v': 200, 'p': 10}, M_K2_PREM),
     spec('Erreur : division par q', 1, '\\frac{2000}{9}', 'incorrect', {'a': 2, 'v': 200, 'p': 10},
          M_K2_Q),
     spec('Erreur : +∞', 1, '+\\infty', 'incorrect', {'a': 2, 'v': 200, 'p': 10}, M_K2_INF)],
    'Limite d\'une somme géométrique en situation : distance d\'une balle qui rebondit, total de'
    ' versements qui diminuent', shared={'blankDefaults': {'acceptDecimal': True}}, delay=90))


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
