"""Écrit les 16 modèles neufs du chantier series-tspe-convexite (Terminale spécialité,
« Décrire la courbure d'une courbe : la convexité ») dans scripts/questions/tspe-series-convexite/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-tspe-convexite-progress.md, section
« Lot des modèles : phase 0 », groupes A à G.

Formes (comme les lots series-tspe-limites et series-tspe-vecteurs) :
- Cours (A1, A2, C1, C2, D1, E1, E2) : marqueur « question de cours » (`options.courseQuestion`) ; case
  choix mélangée, la bonne proposition écrite en premier (index 0) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes sont des modèles à part (`courseCard`).
- Méthodes (A3, A4, B1, D2, D3, F1, F2) : choix simple de la démarche, jamais de calcul ; étapes à
  ranger (`signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Problèmes (G1, G2) : cases (dérivée seconde, abscisse ou intervalle ; erreurs prévues) puis un choix.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Usage : python3 docs/wip/questions/series-tspe-convexite.py scripts/questions/tspe-series-convexite
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
PRIM = r'\textcolor{{{color:primary.0}}}'

N_DER = 'Fonctions > Dérivation'
N_COMP = N_DER + ' > fonctions composées'
N_VAR = N_DER + ' > variations et extremums'
N_CVX = 'Fonctions > Convexité'
N_DS = N_CVX + ' > dérivée seconde'
N_CAR = N_CVX + ' > caractérisations'
N_INF = N_CVX + " > point d'inflexion"
N_INEG = N_CVX + ' > inégalités de convexité'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-tspe-vecteurs)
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


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30, forme_libre=False):
    options = {}
    if forme_libre:
        options['constraints'] = {'form': 'off'}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_SPE'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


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


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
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


# Ordre affiché des étapes à ranger (scripts/questions/ranger-attendus.ts), relevé après écriture.
RANGER = {
    'A4': [['4', '0', '1', '2', '3'], ['4', '0', '1', '2', '3']],
    'D3': [['4', '0', '1', '2', '3'], ['4', '0', '1', '2', '3']],
    'F2': [['3', '0', '1', '2'], ['3', '0', '1', '2']],
}

# =============================================================================================
# A. Composée de deux fonctions (nœud « fonctions composées »)
# =============================================================================================

# A1 — carte, TSPE-408
VERSO_A1 = [
    r'La **composée** $v\circ u$ est la fonction $x\mapsto v\big(u(x)\big)$ : on applique $u$, puis $v$.'
    r' En général $v\circ u\neq u\circ v$.',
    r'Si $u$ est dérivable en $x$ et $v$ dérivable en $u(x)$ : $(v\circ u)\'=(v\'\circ u)\times u\'$,'
    r' c\'est-à-dire $(v\circ u)\'(x)=v\'\big(u(x)\big)\times u\'(x)$.',
    r'Cas usuels : $\big(g(ax+b)\big)\'=a\,g\'(ax+b)$ ; $\left(e^{u}\right)\'=u\'e^{u}$ ;'
    r' $\left(u^{n}\right)\'=n\,u\'u^{n-1}$ ; $\left(\sqrt{u}\right)\'=\dfrac{u\'}{2\sqrt{u}}$ ($u>0$).']
ajouter('A1-cours-carte-composee', modele(
    'Cours : composée de deux fonctions et sa dérivée', N_COMP, 'TSPE-408', 1,
    [carte_v('Qu\'est-ce que la composée $v\\circ u$ ? Quelle est sa dérivée ?', VERSO_A1,
             'On applique d\'abord $u$.'),
     carte_v('Donne les dérivées de $e^{u}$, de $u^{n}$ et de $\\sqrt{u}$.', VERSO_A1,
             'Chaque formule est un cas de $(v\\circ u)\'=(v\'\\circ u)\\times u\'$.')],
    [], 'Carte de cours : composée v∘u, dérivée (v′∘u) × u′, cas g(ax + b), eᵘ, uⁿ, √u',
    cours=True, carte=True))

# A2 — choix, TSPE-407
H_A2 = 'Cherche ce qu\'on calcule en premier quand on part de $x$ : c\'est $u$.'
ajouter('A2-cours-ecrire-une-composee', modele(
    'Cours : écrire une fonction comme une composée', N_COMP, 'TSPE-407', 1,
    [choix(r'La fonction $f$ est définie sur $\mathbb{R}$ par $f(x)=e^{x^{2}+1}$. On écrit $f=v\circ u$.'
           r' Quelles fonctions $u$ et $v$ ?', r'$u(x)=x^{2}+1$ et $v(x)=e^{x}$',
           [r'$u(x)=e^{x}$ et $v(x)=x^{2}+1$', r'$u(x)=x^{2}$ et $v(x)=e^{x}+1$',
            r'$u(x)=x^{2}+1$ et $v(x)=x\,e^{x}$'],
           [r'Pour calculer $f(x)$, on calcule d\'abord $x^{2}+1$, puis on prend l\'exponentielle.',
            r'Donc $' + PRIM + r'{u(x)=x^{2}+1}$ et $' + PRIM + r'{v(x)=e^{x}}$ : $f(x)=v\big(u(x)\big)$.'],
           H_A2),
     choix(r'On note $u(x)=3x-1$ et $v(x)=x^{4}$. La fonction $f:x\mapsto(3x-1)^{4}$ est égale à :',
           r'$v\circ u$', [r'$u\circ v$', r'$u\times v$', r'$v\times u\times u$'],
           [r'$v\big(u(x)\big)=\big(u(x)\big)^{4}=(3x-1)^{4}$, alors que $u\big(v(x)\big)=3x^{4}-1$.',
            r'Donc $f=' + PRIM + r'{v\circ u}$.'], H_A2),
     choix(r'La fonction $f$ est définie sur $\mathbb{R}$ par $f(x)=\sqrt{x^{2}+1}$. On écrit $f=v\circ u$.'
           r' Quelles fonctions $u$ et $v$ ?', r'$u(x)=x^{2}+1$ et $v(x)=\sqrt{x}$',
           [r'$u(x)=\sqrt{x}$ et $v(x)=x^{2}+1$', r'$u(x)=x^{2}$ et $v(x)=\sqrt{x}+1$',
            r'$u(x)=x+1$ et $v(x)=\sqrt{x^{2}}$'],
           [r'Pour calculer $f(x)$, on calcule d\'abord $x^{2}+1$, puis sa racine carrée.',
            r'Donc $' + PRIM + r'{u(x)=x^{2}+1}$ et $' + PRIM + r'{v(x)=\sqrt{x}}$.'], H_A2)],
    specs_choix(0, 'u = x² + 1, v = exp', ['u et v échangés', 'u = x²', 'produit'])
    + specs_choix(1, 'v∘u', ['u∘v', 'produit u × v', 'produit'])
    + specs_choix(2, 'u = x² + 1, v = racine', ['u et v échangés', 'u = x²', 'u = x + 1']),
    'Choix : décomposer e^(x² + 1), (3x − 1)⁴ et √(x² + 1) en v∘u', cours=True, delay=40))

# A3 — méthode, TSPE-413
H_A3 = 'Regarde la dernière opération qu\'on fait pour calculer $f(x)$.'
F_PROD, F_QUOT = r'produit : $(uv)\'=u\'v+uv\'$', r'quotient : $\left(\dfrac{u}{v}\right)\'=\dfrac{u\'v-uv\'}{v^{2}}$'
F_COMP = r'composée : $(v\circ u)\'=(v\'\circ u)\times u\'$'
F_SOMME = r'somme : $(u+v)\'=u\'+v\'$'
ajouter('A3-methode-quelle-formule-pour-deriver', modele(
    'Méthode : produit, quotient ou composée pour dériver ?', N_COMP, 'TSPE-413', 1,
    [choix(r'On veut dériver $f(x)=\left(x^{2}+1\right)e^{x}$. Quelle formule utiliser d\'abord ?',
           'La dérivée d\'un ' + F_PROD, ['La dérivée d\'une ' + F_COMP, 'La dérivée d\'un ' + F_QUOT,
                                         'La dérivée d\'une ' + F_SOMME],
           [r'$f(x)$ est le produit de $x^{2}+1$ par $e^{x}$ : la dernière opération est une multiplication.',
            r'On utilise la **dérivée d\'un produit**, puis celle de $e^{x}$ à l\'intérieur.'], H_A3),
     choix(r'On veut dériver $f(x)=e^{x^{2}+1}$. Quelle formule utiliser ?',
           'La dérivée d\'une ' + F_COMP, ['La dérivée d\'un ' + F_PROD, 'La dérivée d\'un ' + F_QUOT,
                                           'La dérivée d\'une ' + F_SOMME],
           [r'$f(x)$ est l\'exponentielle de $x^{2}+1$ : on applique $u:x\mapsto x^{2}+1$, puis'
            r' l\'exponentielle.', r'On utilise la **dérivée d\'une composée** : $f\'(x)=2x\,e^{x^{2}+1}$.'],
           H_A3),
     choix(r'On veut dériver $f(x)=\sqrt{3x-1}$ sur $\left]\dfrac{1}{3}\,;+\infty\right[$. Quelle formule'
           r' utiliser ?', r'La dérivée de $x\mapsto g(ax+b)$ : $a\,g\'(ax+b)$',
           ['La dérivée d\'un ' + F_PROD, 'La dérivée d\'un ' + F_QUOT,
            r'La dérivée de $\sqrt{x}$ seule : $\dfrac{1}{2\sqrt{x}}$'],
           [r'$f(x)=g(3x-1)$ avec $g=\sqrt{\phantom{x}}$ : c\'est une composée par une fonction affine.',
            r'Donc $f\'(x)=3\times\dfrac{1}{2\sqrt{3x-1}}$ : on n\'oublie pas le facteur $a=3$.'], H_A3),
     choix(r'On veut dériver $f(x)=\dfrac{x}{x^{2}+1}$. Quelle formule utiliser ?',
           'La dérivée d\'un ' + F_QUOT, ['La dérivée d\'une ' + F_COMP, 'La dérivée d\'un ' + F_PROD,
                                          'La dérivée d\'une ' + F_SOMME],
           [r'$f(x)$ est le quotient de $x$ par $x^{2}+1$ : la dernière opération est une division.',
            r'On utilise la **dérivée d\'un quotient**.'], H_A3)],
    specs_choix(0, 'produit', ['composée', 'quotient', 'somme'])
    + specs_choix(1, 'composée', ['produit', 'quotient', 'somme'])
    + specs_choix(2, 'g(ax + b)', ['produit', 'quotient', 'racine seule'])
    + specs_choix(3, 'quotient', ['composée', 'produit', 'somme']),
    'Choix de la formule de dérivation, sans calculer : produit, composée, g(ax + b), quotient', delay=40))

# A4 — étapes à ranger, TSPE-408
H_A4 = 'On commence toujours par reconnaître $u$ et $v$.'
ajouter('A4-methode-etapes-deriver-une-composee', modele(
    'Méthode : les étapes pour dériver une composée', N_COMP, 'TSPE-408', 1,
    [ranger(r'On veut dériver $f(x)=\sqrt{x^{2}+1}$ sur $\mathbb{R}$. Range les étapes dans l\'ordre.',
            [r'On écrit $f=v\circ u$ avec $u(x)=x^{2}+1$ et $v(x)=\sqrt{x}$.',
             r'On calcule $u\'(x)=2x$.',
             r'On calcule $v\'(x)=\dfrac{1}{2\sqrt{x}}$.',
             r'On compose : $v\'\big(u(x)\big)=\dfrac{1}{2\sqrt{x^{2}+1}}$.',
             r'On multiplie par $u\'(x)$ : $f\'(x)=\dfrac{2x}{2\sqrt{x^{2}+1}}=\dfrac{x}{\sqrt{x^{2}+1}}$.'],
            [r'On reconnaît $u$ et $v$, on dérive chacune, on compose $v\'$ avec $u$, puis on multiplie'
             r' par $u\'$ : $(v\circ u)\'=(v\'\circ u)\times u\'$.'], H_A4),
     ranger(r'On veut dériver $f(x)=e^{x^{2}-3x}$ sur $\mathbb{R}$. Range les étapes dans l\'ordre.',
            [r'On écrit $f=v\circ u$ avec $u(x)=x^{2}-3x$ et $v(x)=e^{x}$.',
             r'On calcule $u\'(x)=2x-3$.',
             r'On calcule $v\'(x)=e^{x}$.',
             r'On compose : $v\'\big(u(x)\big)=e^{x^{2}-3x}$.',
             r'On multiplie par $u\'(x)$ : $f\'(x)=(2x-3)\,e^{x^{2}-3x}$.'],
            [r'On reconnaît $u$ et $v$, on dérive chacune, on compose $v\'$ avec $u$, puis on multiplie'
             r' par $u\'$ : c\'est la formule $\left(e^{u}\right)\'=u\'e^{u}$.'], H_A4)],
    specs_ranger(0, RANGER['A4'][0]) + specs_ranger(1, RANGER['A4'][1]),
    'Étapes à ranger pour dériver √(x² + 1) et e^(x² − 3x) : u et v, u′, v′, v′∘u, produit par u′',
    delay=60))

# =============================================================================================
# B. Étude de fonctions · Méthodes (nœud « variations et extremums »)
# =============================================================================================

H_B1 = 'Écris $f\'$ avec la formule de la composée, puis regarde quels facteurs sont toujours positifs.'
ajouter('B1-methode-signe-de-la-derivee-d-une-composee', modele(
    'Méthode : de quoi dépend le signe de la dérivée d\'une composée ?', N_VAR, 'TSPE-416', 1,
    [choix(r'$u$ est une fonction dérivable sur $\mathbb{R}$ et $f(x)=e^{u(x)}$. Pour étudier les'
           r' variations de $f$, de quoi dépend le signe de $f\'(x)$ ?',
           r'Du signe de $u\'(x)$ seulement, car $e^{u(x)}>0$',
           [r'Du signe de $u(x)$', r'Du signe de $e^{u(x)}$', r'Du signe de $f(x)$'],
           [r'$f\'(x)=u\'(x)\,e^{u(x)}$ et $e^{u(x)}>0$ pour tout $x$.',
            r'Donc $f\'(x)$ a le signe de $' + PRIM + r'{u\'(x)}$ : $f$ et $u$ ont les mêmes variations.'],
           H_B1),
     choix(r'$u$ est une fonction dérivable sur $\mathbb{R}$ et $f(x)=\big(u(x)\big)^{3}$. Pour étudier'
           r' les variations de $f$, de quoi dépend le signe de $f\'(x)$ ?',
           r'Du signe de $u\'(x)$ seulement, car $\big(u(x)\big)^{2}\geqslant 0$',
           [r'Du signe de $u(x)$ seulement', r'Du signe de $\big(u(x)\big)^{3}$',
            r'Du signe de $3\,u(x)$'],
           [r'$f\'(x)=3\,u\'(x)\big(u(x)\big)^{2}$ et $\big(u(x)\big)^{2}\geqslant 0$.',
            r'Donc $f\'(x)$ a le signe de $' + PRIM + r'{u\'(x)}$ (et s\'annule aussi où $u$ s\'annule).'],
           H_B1),
     choix(r'$u$ est une fonction dérivable et strictement positive sur $I$, et $f(x)=\sqrt{u(x)}$.'
           r' Pour étudier les variations de $f$ sur $I$, de quoi dépend le signe de $f\'(x)$ ?',
           r'Du signe de $u\'(x)$ seulement, car $2\sqrt{u(x)}>0$',
           [r'Du signe de $u(x)$', r'Du signe de $\sqrt{u(x)}$',
            r'De rien : $f$ est toujours croissante'],
           [r'$f\'(x)=\dfrac{u\'(x)}{2\sqrt{u(x)}}$ et $2\sqrt{u(x)}>0$ sur $I$.',
            r'Donc $f\'(x)$ a le signe de $' + PRIM + r'{u\'(x)}$ : $f$ et $u$ ont les mêmes variations.'],
           H_B1)],
    specs_choix(0, 'signe de u′', ['signe de u', 'signe de eᵘ', 'signe de f'])
    + specs_choix(1, 'signe de u′', ['signe de u', 'signe de u³', 'signe de 3u'])
    + specs_choix(2, 'signe de u′', ['signe de u', 'signe de √u', 'toujours croissante']),
    'Choix, sans calculer : de quoi dépend le signe de f′ pour f = eᵘ, u³, √u', delay=40))

# =============================================================================================
# C. Dérivée seconde · Cours (nœud « dérivée seconde »)
# =============================================================================================

VERSO_C1 = [
    r'Si $f\'$ est elle-même dérivable sur $I$, sa dérivée est la **dérivée seconde** de $f$, notée'
    r' $f\'\'$ : $f\'\'=(f\')\'$. On dit que $f$ est **deux fois dérivable** sur $I$.',
    r'On dérive donc deux fois de suite : $f(x)=x^{3}$, $f\'(x)=3x^{2}$, $f\'\'(x)=6x$ ;'
    r' $f(x)=e^{kx}$, $f\'(x)=k\,e^{kx}$, $f\'\'(x)=k^{2}e^{kx}$ ; $f(x)=ax^{2}+bx+c$, $f\'\'(x)=2a$.']
ajouter('C1-cours-carte-derivee-seconde', modele(
    'Cours : la dérivée seconde', N_DS, 'TSPE-409', 1,
    [carte_v('Qu\'est-ce que la dérivée seconde $f\'\'$ d\'une fonction $f$ ?', VERSO_C1,
             'C\'est la dérivée d\'une dérivée.'),
     carte_v('Donne $f\'\'$ pour $f(x)=x^{3}$ et pour $f(x)=e^{kx}$.', VERSO_C1,
             'Dérive une première fois, puis une seconde.')],
    [], 'Carte de cours : dérivée seconde f″ = (f′)′, exemples x³, e^(kx), ax² + bx + c',
    cours=True, carte=True))

H_C2 = 'Calcule d\'abord $f\'$, puis dérive encore.'
ajouter('C2-cours-calculer-une-derivee-seconde', modele(
    'Cours : dérivée seconde de x³, de e^(kx), d\'un trinôme', N_DS, 'TSPE-409', 1,
    [choix(r'$f(x)=x^{3}$ sur $\mathbb{R}$. Que vaut $f\'\'(x)$ ?', r'$6x$',
           [r'$3x^{2}$', r'$9x^{4}$', r'$6$'],
           [r'$f\'(x)=3x^{2}$.', r'$f\'\'(x)=(f\')\'(x)=' + PRIM + r'{6x}$.'], H_C2),
     choix(r'$f(x)=e^{3x}$ sur $\mathbb{R}$. Que vaut $f\'\'(x)$ ?', r'$9e^{3x}$',
           [r'$3e^{3x}$', r'$6e^{3x}$', r'$e^{3x}$'],
           [r'$f\'(x)=3e^{3x}$.', r'$f\'\'(x)=3\times 3e^{3x}=' + PRIM + r'{9e^{3x}}$.'], H_C2),
     choix(r'$f(x)=2x^{2}-5x+1$ sur $\mathbb{R}$. Que vaut $f\'\'(x)$ ?', r'$4$',
           [r'$4x-5$', r'$4x$', r'$2$'],
           [r'$f\'(x)=4x-5$.', r'$f\'\'(x)=' + PRIM + r'{4}$ : la dérivée seconde d\'un trinôme est constante.'],
           H_C2)],
    specs_choix(0, '6x', ['f′', 'puissance montée', '6'])
    + specs_choix(1, '9e^(3x)', ['f′', '6e^(3x)', 'e^(3x)'])
    + specs_choix(2, '4', ['f′', '4x', '2']),
    'Choix : dérivée seconde de x³, de e^(3x), de 2x² − 5x + 1', cours=True, delay=40))

# =============================================================================================
# D. Définition et caractérisations (nœud « caractérisations »)
# =============================================================================================

VERSO_D1 = [
    r'$f$ est **convexe** sur $I$ si sa courbe est **en dessous de chacune de ses sécantes** entre les deux'
    r' points d\'intersection ; **concave** si elle est au-dessus.',
    r'Pour $f$ deux fois dérivable sur $I$ (équivalences admises) : $f$ convexe sur $I$ $\iff$ la courbe est'
    r' **au-dessus de ses tangentes** $\iff$ $f\'$ est **croissante** sur $I$ $\iff$ $f\'\'\geqslant 0$ sur $I$.',
    r'Pour $f$ concave : en dessous des tangentes, $f\'$ décroissante, $f\'\'\leqslant 0$.']
ajouter('D1-cours-carte-convexite', modele(
    'Cours : fonction convexe, fonction concave', N_CAR, 'TSPE-410', 1,
    [carte_v('Qu\'est-ce qu\'une fonction convexe sur un intervalle $I$ ? une fonction concave ?',
             VERSO_D1, 'Compare la courbe à ses sécantes.'),
     carte_v('$f$ est deux fois dérivable sur $I$. Donne trois façons de reconnaître que $f$ est convexe'
             ' sur $I$.', VERSO_D1, 'Pense aux tangentes, à $f\'$ et à $f\'\'$.')],
    [], 'Carte de cours : convexe, concave (sécantes), et les équivalences admises : tangentes, f′'
    ' croissante, f″ ≥ 0', cours=True, carte=True))

H_D2 = 'Choisis la caractérisation qui se lit directement sur ce qu\'on te donne.'
ajouter('D2-methode-que-regarder-pour-la-convexite', modele(
    'Méthode : que regarder pour étudier la convexité ?', N_CAR, 'TSPE-586', 1,
    [choix(r'On connaît l\'expression de $f(x)$, et $f$ est deux fois dérivable. Pour étudier la'
           r' convexité de $f$, on étudie :', r'le signe de $f\'\'(x)$',
           [r'le signe de $f\'(x)$', r'le sens de variation de $f$', r'le signe de $f(x)$'],
           [r'On calcule $f\'$, puis $f\'\'$.',
            r'$f$ est convexe là où $' + PRIM + r'{f\'\'\geqslant 0}$, concave là où $f\'\'\leqslant 0$.'],
           H_D2),
     choix(r'On connaît seulement la **courbe de $f\'$**. Pour lire la convexité de $f$, on regarde :',
           r'le sens de variation de $f\'$',
           [r'le signe de $f\'$', r'les points où la courbe de $f\'$ coupe l\'axe des abscisses',
            r'la position de la courbe de $f\'$ par rapport à ses tangentes'],
           [r'$f$ est convexe $\iff$ $f\'$ est croissante.',
            r'On lit donc les intervalles où $' + PRIM + r'{f\'\text{ croît}}$ (convexe) et où elle décroît'
            r' (concave). Le signe de $f\'$ donne les variations de $f$, pas sa convexité.'], H_D2),
     choix(r'On connaît seulement la **courbe de $f\'\'$**. Pour lire la convexité de $f$, on regarde :',
           r'le signe de $f\'\'$ (position de sa courbe par rapport à l\'axe des abscisses)',
           [r'le sens de variation de $f\'\'$', r'les extremums de $f\'\'$',
            r'la position de la courbe de $f\'\'$ par rapport à ses tangentes'],
           [r'$f$ est convexe $\iff$ $f\'\'\geqslant 0$.',
            r'On lit où la courbe de $f\'\'$ est ' + r'$' + PRIM + r'{\text{au-dessus de l\'axe}}$ (convexe) ou en'
            r' dessous (concave).'], H_D2),
     choix(r'On connaît le **tableau de variations de $f\'$**. Pour la convexité de $f$, on lit :',
           r'les intervalles où $f\'$ est croissante ou décroissante',
           [r'le signe de $f\'$', r'les valeurs extrêmes de $f\'$', r'les variations de $f$'],
           [r'$f$ est convexe là où $f\'$ est croissante, concave là où elle est décroissante.',
            r'Le tableau donne directement les $' + PRIM + r'{\text{variations de } f\'}$.'], H_D2)],
    specs_choix(0, 'signe de f″', ['signe de f′', 'variations de f', 'signe de f'])
    + specs_choix(1, 'variations de f′', ['signe de f′', 'zéros de f′', 'tangentes de f′'])
    + specs_choix(2, 'signe de f″', ['variations de f″', 'extremums de f″', 'tangentes de f″'])
    + specs_choix(3, 'variations de f′', ['signe de f′', 'extremums de f′', 'variations de f']),
    'Choix, sans calculer : que regarder pour la convexité selon ce qu\'on connaît (f, courbe de f′,'
    ' courbe de f″, tableau de f′)', delay=40))

H_D3 = 'Pour la convexité, il faut le signe de $f\'\'$ : il faut donc d\'abord $f\'$.'
ajouter('D3-methode-etapes-etudier-la-convexite', modele(
    'Méthode : les étapes pour étudier la convexité', N_CAR, 'TSPE-586', 1,
    [ranger(r'On veut étudier la convexité de $f(x)=x^{3}-6x^{2}+5$ sur $\mathbb{R}$. Range les étapes dans'
            r' l\'ordre.',
            [r'On calcule $f\'(x)=3x^{2}-12x$.',
             r'On calcule $f\'\'(x)=6x-12$.',
             r'On étudie le signe de $f\'\'(x)$ : négatif pour $x<2$, positif pour $x>2$.',
             r'On conclut : $f$ est concave sur $]-\infty\,;2]$ et convexe sur $[2\,;+\infty[$.',
             r'$f\'\'$ s\'annule en changeant de signe en $2$ : le point d\'abscisse $2$ est un point'
             r' d\'inflexion.'],
            [r'$f\'$, puis $f\'\'$, puis le signe de $f\'\'$ ; on conclut intervalle par intervalle ; un'
             r' changement de signe de $f\'\'$ donne un point d\'inflexion.'], H_D3),
     ranger(r'On veut étudier la convexité de $f(x)=(x+1)e^{x}$ sur $\mathbb{R}$. Range les étapes dans'
            r' l\'ordre.',
            [r'On calcule $f\'(x)=(x+2)e^{x}$.',
             r'On calcule $f\'\'(x)=(x+3)e^{x}$.',
             r'$e^{x}>0$, donc $f\'\'(x)$ a le signe de $x+3$.',
             r'On conclut : $f$ est concave sur $]-\infty\,;-3]$ et convexe sur $[-3\,;+\infty[$.',
             r'$f\'\'$ s\'annule en changeant de signe en $-3$ : le point d\'abscisse $-3$ est un point'
             r' d\'inflexion.'],
            [r'$f\'$, puis $f\'\'$, puis le signe de $f\'\'$ ; on conclut intervalle par intervalle ; un'
             r' changement de signe de $f\'\'$ donne un point d\'inflexion.'], H_D3)],
    specs_ranger(0, RANGER['D3'][0]) + specs_ranger(1, RANGER['D3'][1]),
    'Étapes à ranger pour étudier la convexité de x³ − 6x² + 5 et de (x + 1)eˣ : f′, f″, signe,'
    ' conclusion, point d\'inflexion', delay=60))

# =============================================================================================
# E. Point d'inflexion · Cours (nœud « point d'inflexion »)
# =============================================================================================

VERSO_E1 = [
    r'Un **point d\'inflexion** de la courbe de $f$ est un point où la courbe **traverse sa tangente** :'
    r' la convexité de $f$ change en ce point.',
    r'Pour $f$ deux fois dérivable : au point d\'abscisse $a$, **$f\'\'$ s\'annule en changeant de signe** ;'
    r' de façon équivalente, $f\'$ change de sens de variation (elle a un extremum en $a$).',
    r'Attention : $f\'\'(a)=0$ ne suffit pas. Pour $f(x)=x^{4}$, $f\'\'(0)=0$ mais $f\'\'\geqslant 0$ : pas'
    r' de point d\'inflexion.']
ajouter('E1-cours-carte-point-d-inflexion', modele(
    'Cours : point d\'inflexion', N_INF, 'TSPE-412', 1,
    [carte_v('Qu\'est-ce qu\'un point d\'inflexion ? Comment le repérer avec $f\'\'$ ?', VERSO_E1,
             'Que fait la courbe par rapport à sa tangente ?'),
     carte_v('$f\'\'(a)=0$ : la courbe a-t-elle forcément un point d\'inflexion d\'abscisse $a$ ?',
             VERSO_E1, 'Pense à $x\\mapsto x^{4}$.')],
    [], 'Carte de cours : point d\'inflexion (la courbe traverse sa tangente), f″ s\'annule en changeant'
    ' de signe, f′ change de sens de variation, contre-exemple x⁴', cours=True, carte=True))

H_E2 = 'Un point d\'inflexion, c\'est un changement de convexité.'
ajouter('E2-cours-vrai-faux-point-d-inflexion', modele(
    'Cours : vrai ou faux sur les points d\'inflexion', N_INF, 'TSPE-412', 1,
    [vrai_faux(r'$f$ est deux fois dérivable sur $\mathbb{R}$. Si $f\'\'(a)=0$, alors la courbe de $f$ a un'
               r' point d\'inflexion d\'abscisse $a$.', False,
               [r'Pour $f(x)=x^{4}$ : $f\'\'(x)=12x^{2}$, donc $f\'\'(0)=0$, mais $f\'\'\geqslant 0$ partout :'
                r' $f$ est convexe sur $\mathbb{R}$, sans point d\'inflexion.',
                r'Il faut que $f\'\'$ s\'annule **en changeant de signe**.'], H_E2),
     vrai_faux(r'En un point d\'inflexion, la courbe traverse sa tangente.', True,
               [r'D\'un côté la courbe est au-dessus de ses tangentes (convexe), de l\'autre en dessous'
                r' (concave) : elle traverse la tangente au point d\'inflexion.'], H_E2),
     vrai_faux(r'$f$ est deux fois dérivable sur $\mathbb{R}$. Si la courbe de $f$ a un point d\'inflexion'
               r' d\'abscisse $a$, alors $f\'$ admet un extremum en $a$.', True,
               [r'La convexité change en $a$ : $f\'$ passe de croissante à décroissante (ou l\'inverse).',
                r'Donc $f\'$ admet un extremum local en $a$.'], H_E2),
     vrai_faux(r'Un point d\'inflexion de la courbe de $f$ correspond toujours à un maximum ou un minimum'
               r' de $f$.', False,
               [r'Pour $f(x)=x^{3}$, l\'origine est un point d\'inflexion, mais $f$ est strictement'
                r' croissante : pas d\'extremum.', r'C\'est $f\'$, pas $f$, qui a un extremum.'], H_E2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : f″(a) = 0 suffit ? la courbe traverse sa tangente ; f′ a un extremum ; un point'
    ' d\'inflexion est un extremum de f ?', cours=True, delay=30))

# =============================================================================================
# F. Inégalités de convexité · Méthodes (nœud « inégalités de convexité »)
# =============================================================================================

H_F1 = 'Une fonction convexe est au-dessus de ses tangentes ; une concave, en dessous.'
ajouter('F1-methode-quelle-tangente-pour-une-inegalite', modele(
    'Méthode : quelle propriété pour démontrer une inégalité de convexité ?', N_INEG, 'TSPE-417', 1,
    [choix(r'On veut montrer que $e^{x}\geqslant x+1$ pour tout réel $x$. Quelle démarche ?',
           r'$\exp$ est convexe, et $y=x+1$ est sa tangente en $0$ : la courbe est au-dessus',
           [r'$\exp$ est convexe, et $y=x+1$ est sa tangente en $1$ : la courbe est au-dessus',
            r'$\exp$ est concave, et $y=x+1$ est sa tangente en $0$ : la courbe est en dessous',
            r'$\exp$ est convexe, et $y=x+1$ est une sécante : la courbe est en dessous'],
           [r'$\exp\'\'=\exp>0$ : $\exp$ est convexe, sa courbe est au-dessus de ses tangentes.',
            r'Sa tangente en $0$ : $y=e^{0}(x-0)+e^{0}=x+1$. Donc $e^{x}\geqslant x+1$.'], H_F1),
     choix(r'On veut montrer que $x^{2}\geqslant 4x-4$ pour tout réel $x$. Quelle démarche ?',
           r'$x\mapsto x^{2}$ est convexe, et $y=4x-4$ est sa tangente en $2$',
           [r'$x\mapsto x^{2}$ est convexe, et $y=4x-4$ est sa tangente en $4$',
            r'$x\mapsto x^{2}$ est concave, et $y=4x-4$ est sa tangente en $2$',
            r'On résout $x^{2}=4x-4$ : on trouve $x=2$, donc l\'inégalité est vraie'],
           [r'La fonction carré a pour dérivée seconde $2>0$ : elle est convexe.',
            r'Sa tangente en $2$ : $y=4(x-2)+4=4x-4$. La courbe est au-dessus : $x^{2}\geqslant 4x-4$.'], H_F1),
     choix(r'On veut montrer que $\sqrt{x}\leqslant\dfrac{x+1}{2}$ pour tout $x\geqslant 0$. Quelle démarche ?',
           r'$\sqrt{\phantom{x}}$ est concave, et $y=\dfrac{x+1}{2}$ est sa tangente en $1$ : la courbe est en'
           r' dessous',
           [r'$\sqrt{\phantom{x}}$ est convexe, et $y=\dfrac{x+1}{2}$ est sa tangente en $1$ : la courbe est'
            r' au-dessus',
            r'$\sqrt{\phantom{x}}$ est concave, et $y=\dfrac{x+1}{2}$ est sa tangente en $0$',
            r'$\sqrt{\phantom{x}}$ est croissante, donc $\sqrt{x}\leqslant x$'],
           [r'$\left(\sqrt{x}\right)\'\'=-\dfrac{1}{4x\sqrt{x}}<0$ : la racine carrée est concave, sa courbe est'
            r' en dessous de ses tangentes.',
            r'Sa tangente en $1$ : $y=\dfrac{1}{2}(x-1)+1=\dfrac{x+1}{2}$. Donc $\sqrt{x}\leqslant\dfrac{x+1}{2}$.'],
           H_F1)],
    specs_choix(0, 'convexe, tangente en 0', ['tangente en 1', 'concave', 'sécante'])
    + specs_choix(1, 'convexe, tangente en 2', ['tangente en 4', 'concave', 'résoudre l\'égalité'])
    + specs_choix(2, 'concave, tangente en 1', ['convexe', 'tangente en 0', 'croissante']),
    'Choix, sans calculer : quelle propriété et quelle tangente pour eˣ ≥ x + 1, x² ≥ 4x − 4,'
    ' √x ≤ (x + 1)/2', delay=45))

H_F2 = 'D\'abord la convexité, puis la tangente, puis la position de la courbe.'
ajouter('F2-methode-etapes-inegalite-de-convexite', modele(
    'Méthode : les étapes d\'une inégalité de convexité', N_INEG, 'TSPE-417', 1,
    [ranger(r'On démontre que $e^{x}\geqslant x+1$ pour tout réel $x$. Range les étapes dans l\'ordre.',
            [r'Pour tout réel $x$, $\exp\'\'(x)=e^{x}>0$ : $\exp$ est convexe sur $\mathbb{R}$.',
             r'Sa tangente au point d\'abscisse $0$ a pour équation $y=x+1$.',
             r'Une fonction convexe a sa courbe au-dessus de chacune de ses tangentes.',
             r'Donc, pour tout réel $x$, $e^{x}\geqslant x+1$.'],
            [r'Convexité (signe de la dérivée seconde), tangente, position de la courbe, conclusion.'], H_F2),
     ranger(r'On démontre que $x^{2}\geqslant 6x-9$ pour tout réel $x$. Range les étapes dans l\'ordre.',
            [r'La fonction carré a pour dérivée seconde $2>0$ : elle est convexe sur $\mathbb{R}$.',
             r'Sa tangente au point d\'abscisse $3$ a pour équation $y=6x-9$.',
             r'Une fonction convexe a sa courbe au-dessus de chacune de ses tangentes.',
             r'Donc, pour tout réel $x$, $x^{2}\geqslant 6x-9$.'],
            [r'Convexité (signe de la dérivée seconde), tangente, position de la courbe, conclusion.'], H_F2)],
    specs_ranger(0, RANGER['F2'][0]) + specs_ranger(1, RANGER['F2'][1]),
    'Étapes à ranger pour démontrer eˣ ≥ x + 1 et x² ≥ 6x − 9 par la convexité', delay=50))

# =============================================================================================
# G. Convexité en situation · Problèmes (nœud « Convexité »)
# =============================================================================================

M_G_DERIVEE = 'C\'est la dérivée première. La dérivée seconde s\'obtient en dérivant encore une fois.'
M_G_SIGNE = 'Attention au signe : la dérivée de $-t^3$ est $-3 t^2$, puis $-6 t$.'
M_G_OUBLI = 'Le terme en $t^2$ se dérive deux fois aussi : il donne une constante, qu\'il ne faut pas oublier.'
M_G_MAX = ('C\'est là que $N\'$ s\'annule, donc le maximum de $N$. Le point d\'inflexion est là où $N\'\'$'
           ' s\'annule en changeant de signe.')
M_G_ZERO = 'C\'est l\'autre zéro de $N\'$. Cherche où $N\'\'$ s\'annule.'
CHOIX_G1 = ('\n\nQue signifie ce point d\'inflexion ?\n\n```choix\n'
            '- {{bonne}}\n'
            '- {{f1}}\n'
            '- {{f2}}\n```')


def g1(contexte, nom, unite, bonne, f1, f2, steps3):
    vars_ = [{'name': 'p', 'expression': '4..8'}, {'name': 'c', 'expression': '20..90'}]
    enonce = (contexte + r' On modélise par $' + nom + r'(t)=-t^{3}+{{eval:3*p}}t^{2}+{{c}}$, pour'
              r' $t\in\left[0\,;{{eval:2*p}}\right]$ (' + unite + ').\n\n'
              r'Calcule $' + nom + r'\'\'(t)$, puis l\'abscisse $t_0$ du point d\'inflexion de la courbe de $'
              + nom + '$.\n\n$' + nom + r'\'\'(t)=?$' + '\n\n$t_0=?$')
    enonce += CHOIX_G1.replace('{{bonne}}', bonne).replace('{{f1}}', f1).replace('{{f2}}', f2)
    erreurs_d2 = [erreur('-3t^2+{{eval:6*p}}t', M_G_DERIVEE, 'Dérivée première'),
                  erreur('6t-{{eval:6*p}}', M_G_SIGNE, 'Signe'),
                  erreur('-6t', M_G_OUBLI, 'Constante oubliée')]
    erreurs_t0 = [erreur('{{eval:2*p}}', M_G_MAX, 'Maximum de N'),
                  erreur('0', M_G_ZERO, 'Zéro de N′')]
    return {'statement': enonce, 'variables': vars_, 'conditions': [],
            'blanks': [case('-6t+{{eval:6*p}}', erreurs_d2), case('{{p}}', erreurs_t0), case('0')],
            'correction': {'steps': [
                r'$' + nom + r'\'(t)=-3t^{2}+{{eval:6*p}}t$, puis $' + nom + r'\'\'(t)=' + PRIM
                + r'{-6t+{{eval:6*p}}}$.',
                r'$' + nom + r'\'\'(t)\geqslant 0$ pour $t\leqslant{{p}}$ et $\leqslant 0$ pour $t\geqslant{{p}}$ :'
                r' $' + nom + r'\'\'$ s\'annule en changeant de signe en $t_0=' + PRIM + r'{ {{p}} }$.',
                steps3]},
            'hint': 'Dérive deux fois, puis cherche où la dérivée seconde change de signe.'}


ajouter('G1-convexite-point-d-inflexion-en-situation', modele(
    'Convexité en situation : le point d\'inflexion d\'une propagation', N_CVX, 'TSPE-420', 2,
    [g1(r'Lors d\'une épidémie, on note $N(t)$ le nombre de personnes malades au jour $t$.', 'N', '$t$ en'
        ' jours', 'À partir du jour $t_0$, le nombre de nouveaux malades par jour diminue : la propagation'
        ' ralentit.', 'Au jour $t_0$, le nombre de malades est maximal.',
        'Au jour $t_0$, l\'épidémie s\'arrête.',
        r'$N\'(t)$ est la vitesse de propagation : elle croît avant $t_0$ ($N$ convexe) et décroît après'
        r' ($N$ concave). À partir de $t_0$, **la propagation ralentit**, même si $N$ augmente encore.'),
     g1(r'Une entreprise lance un produit. On note $V(t)$ le nombre total d\'exemplaires vendus (en'
        r' milliers) au bout de $t$ mois.', 'V', '$t$ en mois', 'À partir du mois $t_0$, les ventes de chaque'
        ' mois diminuent : le succès s\'essouffle.', 'Au mois $t_0$, le total des ventes est maximal.',
        'Au mois $t_0$, on ne vend plus aucun exemplaire.',
        r'$V\'(t)$ est le rythme des ventes : il croît avant $t_0$ ($V$ convexe) et décroît après ($V$'
        r' concave). À partir de $t_0$, **les ventes mensuelles diminuent**, même si le total augmente.')],
    [spec('v0 : juste', 0, ['-6t+30', '5', '0'], 'correct', {'p': 5, 'c': 40}),
     spec('Erreur : dérivée première', 0, ['-3t^2+30t', '5', '0'], 'incorrect', {'p': 5, 'c': 40}, M_G_DERIVEE),
     spec('Erreur : signe', 0, ['6t-30', '5', '0'], 'incorrect', {'p': 5, 'c': 40}, M_G_SIGNE),
     spec('Erreur : constante oubliée', 0, ['-6t', '5', '0'], 'incorrect', {'p': 5, 'c': 40}, M_G_OUBLI),
     spec('Erreur : maximum de N', 0, ['-6t+30', '10', '0'], 'incorrect', {'p': 5, 'c': 40}, M_G_MAX),
     spec('Erreur : zéro de N′', 0, ['-6t+30', '0', '0'], 'incorrect', {'p': 5, 'c': 40}, M_G_ZERO),
     spec('Erreur : maximum (choix)', 0, ['-6t+30', '5', '1'], 'incorrect', {'p': 5, 'c': 40}),
     spec('v1 : juste', 1, ['-6t+42', '7', '0'], 'correct', {'p': 7, 'c': 25}),
     spec('Erreur : dérivée première', 1, ['-3t^2+42t', '7', '0'], 'incorrect', {'p': 7, 'c': 25}, M_G_DERIVEE),
     spec('Erreur : ventes arrêtées (choix)', 1, ['-6t+42', '7', '2'], 'incorrect', {'p': 7, 'c': 25})],
    'Problème : N(t) = −t³ + 3pt² + c (malades, ventes cumulées) ; N″, point d\'inflexion, interprétation'
    ' (la propagation ralentit)', delay=150))

M_G2_DERIVEE = 'C\'est $C\'(q)$, le coût marginal. La convexité se lit sur la dérivée seconde $C\'\'(q)$.'
M_G2_COEF = 'Dérive $-{{eval:3*p}}q^{2}$ deux fois : $-{{eval:6*p}}q$, puis $-{{eval:6*p}}$.'
M_G2_OUBLI = 'Le terme en $q^2$ donne une constante dans $C\'\'(q)$ : ne l\'oublie pas.'
M_G2_ENVERS = 'C\'est l\'intervalle où $C\'\'\\leqslant 0$ : là, $C$ est concave.'
M_G2_ENVERS_CONC = 'C\'est l\'intervalle où $C\'\'\\geqslant 0$ : là, $C$ est convexe.'
M_G2_DOUBLE = 'C\'est l\'endroit où $C\'$ s\'annulerait si $r$ valait 0. Résous $C\'\'(q)=0$.'


def g2(convexe, bonne, f1, f2):
    vars_ = [{'name': 'p', 'expression': '2..6'}, {'name': 's', 'expression': '5..20'},
             {'name': 'c', 'expression': '50..200'}]
    mot = 'convexe' if convexe else 'concave'
    att = '[{{p}};+\\infty[' if convexe else '[0;{{p}}]'
    err_int = ([erreur('[0;{{p}}]', M_G2_ENVERS, 'Intervalle de concavité'),
                erreur('[{{eval:2*p}};+\\infty[', M_G2_DOUBLE, 'Racine de C′ sans r')]
               if convexe else
               [erreur('[{{p}};+\\infty[', M_G2_ENVERS_CONC, 'Intervalle de convexité'),
                erreur('[0;{{eval:2*p}}]', M_G2_DOUBLE, 'Racine de C′ sans r')])
    enonce = (r'Une usine fabrique $q$ tonnes d\'un produit par jour ($q\geqslant 0$). Le coût de'
              r' production, en centaines d\'euros, est $C(q)=q^{3}-{{eval:3*p}}q^{2}+{{eval:3*p^2+s}}q+{{c}}$.'
              '\n\nCalcule $C\'\'(q)$, puis donne le plus grand intervalle sur lequel $C$ est **' + mot + '**.'
              '\n\n$C\'\'(q)=?$\n\n$I=?$\n\nQue peut-on en conclure ?\n\n```choix\n- ' + bonne + '\n- ' + f1
              + '\n- ' + f2 + '\n```')
    return {'statement': enonce, 'variables': vars_, 'conditions': [],
            'blanks': [case('6q-{{eval:6*p}}', [erreur('3q^2-{{eval:6*p}}q+{{eval:3*p^2+s}}', M_G2_DERIVEE,
                                                      'Dérivée première'),
                                               erreur('6q-{{eval:3*p}}', M_G2_COEF, 'Coefficient'),
                                               erreur('6q', M_G2_OUBLI, 'Constante oubliée')]),
                       case(att, err_int), case('0')],
            'correction': {'steps': [
                r'$C\'(q)=3q^{2}-{{eval:6*p}}q+{{eval:3*p^2+s}}$, puis $C\'\'(q)=' + PRIM + r'{6q-{{eval:6*p}}}$.',
                r'$C\'\'(q)\geqslant 0$ pour $q\geqslant{{p}}$ : $C$ est convexe sur $[{{p}}\,;+\infty[$ et'
                r' concave sur $[0\,;{{p}}]$.',
                r'$C\'(q)$ est le **coût marginal** (coût d\'une tonne de plus) : il décroît jusqu\'à ${{p}}$'
                r' tonnes, puis croît.']},
            'hint': 'La convexité se lit sur le signe de $C\'\'$.'}


ajouter('G2-convexite-cout-de-production', modele(
    'Convexité en situation : coût de production et coût marginal', N_CVX, 'TSPE-420', 2,
    [g2(True, 'Au-delà de ${{p}}$ tonnes, le coût marginal $C\'$ est croissant : chaque tonne de plus coûte'
              ' de plus en plus cher.',
        'Au-delà de ${{p}}$ tonnes, le coût total $C$ diminue.',
        'Le coût marginal est le plus élevé pour ${{p}}$ tonnes.'),
     g2(False, 'Jusqu\'à ${{p}}$ tonnes, le coût marginal $C\'$ est décroissant : produire plus revient de'
               ' moins en moins cher par tonne.',
        'Jusqu\'à ${{p}}$ tonnes, le coût total $C$ diminue.',
        'Jusqu\'à ${{p}}$ tonnes, le coût marginal $C\'$ est croissant.')],
    [spec('v0 : juste', 0, ['6q-24', '[4;+\\infty[', '0'], 'correct', {'p': 4, 's': 10, 'c': 100}),
     spec('Erreur : dérivée première', 0, ['3q^2-24q+58', '[4;+\\infty[', '0'], 'incorrect',
          {'p': 4, 's': 10, 'c': 100}, M_G2_DERIVEE),
     spec('Erreur : coefficient', 0, ['6q-12', '[4;+\\infty[', '0'], 'incorrect', {'p': 4, 's': 10, 'c': 100}),
     spec('Erreur : constante oubliée', 0, ['6q', '[4;+\\infty[', '0'], 'incorrect',
          {'p': 4, 's': 10, 'c': 100}, M_G2_OUBLI),
     spec('Erreur : intervalle de concavité', 0, ['6q-24', '[0;4]', '0'], 'incorrect',
          {'p': 4, 's': 10, 'c': 100}, M_G2_ENVERS),
     spec('Erreur : coût total décroissant (choix)', 0, ['6q-24', '[4;+\\infty[', '1'], 'incorrect',
          {'p': 4, 's': 10, 'c': 100}),
     spec('v1 : juste', 1, ['6q-18', '[0;3]', '0'], 'correct', {'p': 3, 's': 7, 'c': 80}),
     spec('Erreur : intervalle de convexité', 1, ['6q-18', '[3;+\\infty[', '0'], 'incorrect',
          {'p': 3, 's': 7, 'c': 80}, M_G2_ENVERS_CONC),
     spec('Erreur : coût marginal croissant (choix)', 1, ['6q-18', '[0;3]', '2'], 'incorrect',
          {'p': 3, 's': 7, 'c': 80})],
    'Problème : coût C(q) = q³ − 3pq² + rq + c ; C″, intervalle de convexité ou de concavité,'
    ' interprétation par le coût marginal', delay=150, forme_libre=True))


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple (la page de relecture montrait la barre)."""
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
