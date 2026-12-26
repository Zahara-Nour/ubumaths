"""Écrit les 9 modèles neufs du chantier series-1gen-geometriques (1re générale, « Évoluer au même
taux : les suites géométriques ») dans scripts/questions/1gen-series-geometriques/.

Phase 0 : docs/wip/series-1gen-geometriques-progress.md, section « Lot des modèles : phase 0 » (M1 à M4,
C1, C2, A1, A2, P1), validée par David le 2026-12-17 ; contenu : la composition validée,
docs/wip/questions/series-1gen-geometriques-composition.py.

Programme de 1re G : suites géométriques à termes strictement positifs (premier terme et raison > 0),
notation u(n) ; seuil par les termes successifs (ni logarithme ni algorithme).

Formes : comme le lot series-1gen-second-degre (vrai/faux et oui/non `melanger: non` ; choix simple,
bonne proposition en premier ; étapes à ranger, places des specs relevées par
scripts/questions/ranger-attendus.ts). Intention (ADR 0057) : `intent` = course (Cours), method
(Méthodes) ; rien pour A1, A2, P1. A1 et P1 : erreurs prévues vérifiées sur tous les tirages par la
fonction `verifier` (aucune n'égale la bonne réponse, deux erreurs d'une case jamais égales).
Aucune variable `e` ni `i`. Données fictives.

Usage : python3 docs/wip/questions/series-1gen-geometriques.py scripts/questions/1gen-series-geometriques
"""
import itertools
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


# ---------------------------------------------------------------------------------------------
# Briques (comme series-1gen-ajustement.py)
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, delay=30, intent='course',
           options=None, shared=None):
    opts = {}
    if intent:
        opts['intent'] = intent
    if options:
        opts.update(options)
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['1_GEN'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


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
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def carte(statement, steps, hint):
    return {'statement': statement, 'variables': [], 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs, **extra):
    c = {'expectedAnswer': attendue}
    c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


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


def sauts(x):
    """Les chaînes brutes r"…" gardent « \\n\\n » littéral : on le change en saut de ligne."""
    if isinstance(x, str):
        return x.replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


def verifier(nom, domaines, conditions, juste, erreurs):
    """Parcourt tous les tirages : aucune erreur n'égale la bonne réponse, deux erreurs d'une case
    jamais égales."""
    noms = list(domaines)
    n = 0
    for valeurs in itertools.product(*(domaines[k] for k in noms)):
        v = {k: Fr(x) for k, x in zip(noms, valeurs)}
        if not all(c(v) for c in conditions):
            continue
        n += 1
        j = juste(v)
        vals = [f(v) for f in erreurs]
        if j in vals:
            raise SystemExit(f'{nom} : une erreur égale la bonne réponse pour {v}')
        if len(set(vals)) < len(vals):
            raise SystemExit(f'{nom} : deux erreurs égales pour {v} : {vals}')
    if n == 0:
        raise SystemExit(f'{nom} : aucun tirage')
    print(f'{nom} : {n} tirages vérifiés')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts
# (tirage fixe des specs).
ORDRES = json.loads('{"M4-0":["3","0","1","2"],"M4-1":["3","0","1","2"]}')


def ordre(cle, n):
    return ORDRES.get(cle, [str(k) for k in range(n)])


R = lambda a, b: list(range(a, b + 1))  # noqa: E731

N_DEF = 'Suites > Suites géométriques > définition'
N_TG = 'Suites > Suites géométriques > terme général'
N_REP = 'Suites > Généralités sur les suites > représentation graphique'
N_EXP = 'Fonctions > Fonction exponentielle > croissance et décroissance exponentielles'
N_SEUIL = "Suites > Modèles d'évolution > seuil"

OUI_NON = "\n\n```choix\nmelanger: non\n- Oui, elle est géométrique.\n- Non, elle n'est pas géométrique.\n```"


def oui_non(enonce, oui, steps, hint, variables=None, conditions=None):
    return {'statement': enonce + OUI_NON, 'variables': variables or [],
            'conditions': conditions or [],
            'blanks': [{'expectedAnswer': '0' if oui else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def specs_oui_non(vi, oui, variables=None):
    bonne, fausse = ('0', '1') if oui else ('1', '0')
    return [spec('Réponse ' + ('Oui' if oui else 'Non'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Non' if oui else 'Oui'), vi, fausse, 'incorrect', variables)]


# =============================================================================================
# Partie 1 : Suites géométriques
# =============================================================================================

# --- M1 : trouver la raison, quel calcul ? (1GEN-028) ------------------------------------------

H_M1 = "D'un terme au suivant, on multiplie toujours par la raison."
V_M1 = [
    choix(r"$u$ est une suite géométrique à termes strictement positifs. On connaît deux termes"
          r" consécutifs $u(n)$ et $u(n+1)$. Pour obtenir sa raison $q$, on calcule :",
          r"$\dfrac{u(n+1)}{u(n)}$",
          [r"$u(n+1)-u(n)$", r"$\dfrac{u(n)}{u(n+1)}$", r"$u(n)\times u(n+1)$"],
          [r"$u(n+1)=q\times u(n)$ : la raison est le quotient d'un terme par le précédent, "
           + p(r'q=\dfrac{u(n+1)}{u(n)}') + r".",
           r"La différence $u(n+1)-u(n)$ donne la raison d'une suite arithmétique, pas"
           r" géométrique ; le quotient inversé donne $\dfrac{1}{q}$."],
          H_M1),
    choix(r"Une grandeur augmente de $t\,\%$ chaque année ; ses valeurs annuelles forment une suite"
          r" géométrique. Sa raison est :",
          r"$1+\dfrac{t}{100}$",
          [r"$\dfrac{t}{100}$", r"$1+t$", r"$t$"],
          [r"Augmenter de $t\,\%$, c'est ajouter $\dfrac{t}{100}$ de la valeur, donc multiplier par "
           + p(r'1+\dfrac{t}{100}') + r" : c'est la raison.",
           r"$\dfrac{t}{100}$ est le taux d'évolution, pas le nombre par lequel on multiplie."],
          H_M1),
    choix(r"Une grandeur baisse de $t\,\%$ chaque année ; ses valeurs annuelles forment une suite"
          r" géométrique. Sa raison est :",
          r"$1-\dfrac{t}{100}$",
          [r"$\dfrac{t}{100}$", r"$1-t$", r"$-\dfrac{t}{100}$"],
          [r"Baisser de $t\,\%$, c'est enlever $\dfrac{t}{100}$ de la valeur, donc multiplier par "
           + p(r'1-\dfrac{t}{100}') + r" : c'est la raison, comprise entre $0$ et $1$.",
           r"Une raison négative donnerait des termes de signes alternés : ce n'est pas une"
           r" baisse."],
          H_M1),
    choix(r"La suite $u$ est définie par son premier terme $u(0)>0$ et, pour tout entier naturel"
          r" $n$, par $u(n+1)=k\times u(n)$, avec $k>0$. Sa raison est :",
          r"$k$",
          [r"$u(0)$", r"$k\times u(0)$", r"$u(1)-u(0)$"],
          [r"Chaque terme s'obtient en multipliant le précédent par $k$ : la raison est "
           + p('k') + r".",
           r"$u(0)$ est le premier terme ; $k\times u(0)$ est $u(1)$ ; $u(1)-u(0)$ est un écart,"
           r" pas un coefficient multiplicateur."],
          H_M1),
]
S_M1 = (specs_choix(0, 'Quotient', ['différence', 'quotient inversé', 'produit'])
        + specs_choix(1, '1 + t/100', ['t/100', '1 + t', 't'])
        + specs_choix(2, '1 − t/100', ['t/100', '1 − t', '−t/100'])
        + specs_choix(3, 'k', ['u(0)', 'k × u(0)', 'écart']))
ajouter('M1-methode-raison-d-une-suite-geometrique', modele(
    "Méthode : trouver la raison d'une suite géométrique, quel calcul ?", N_DEF, '1GEN-028', 1,
    V_M1, S_M1,
    'Choisir le calcul de la raison, sans le faire : quotient de deux termes consécutifs ;'
    ' 1 + t/100 pour une hausse, 1 − t/100 pour une baisse ; k dans u(n + 1) = k × u(n)'
    ' (pièges : différence, quotient inversé, taux seul)', intent='method', delay=45))

# --- A2 : reconnaître une suite géométrique à termes positifs (1GEN-028) -----------------------

H_A2 = ("Une suite est géométrique si l'on passe de chaque terme au suivant en multipliant"
        " toujours par le même nombre.")
E_A2 = r"La suite $u$ est définie par $u(0)={{a}}$ et, pour tout entier naturel $n$ :\n\n"
V_A2 = [
    oui_non(E_A2 + r"$$u(n+1)={{q}}\times u(n)$$\n\nCette suite est-elle géométrique ?", True,
            [r" On multiplie chaque terme par ${{q}}$ : la suite est géométrique de raison "
             + p('{{q}}') + r"."],
            H_A2, [var('a', '1..9'), var('q', '2..5')]),
    oui_non(E_A2 + r"$$u(n+1)=\dfrac{u(n)}{ {{k}} }$$\n\nCette suite est-elle géométrique ?",
            True,
            [r" Diviser par ${{k}}$, c'est multiplier par $\dfrac{1}{ {{k}} }$ : la suite est"
             r" géométrique de raison " + p(r'\dfrac{1}{ {{k}} }') + r"."],
            H_A2, [var('a', '10..90'), var('k', '2..5')]),
    oui_non(E_A2 + r"$$u(n+1)=u(n)+\dfrac{ {{t}} }{100}\,u(n)$$\n\nCette suite est-elle"
            r" géométrique ?", True,
            [r" $u(n)+\dfrac{ {{t}} }{100}\,u(n)=\left(1+\dfrac{ {{t}} }{100}\right)u(n)"
             r"={{eval:1+t/100;d}}\,u(n)$ : on multiplie toujours par ${{eval:1+t/100;d}}$. La suite"
             r" est géométrique de raison " + p('{{eval:1+t/100;d}}') + r"."],
            H_A2, [var('a', '100..900'), var('t', '2|3|5|10|20')]),
    oui_non(E_A2 + r"$$u(n+1)=u(n)+{{r}}$$\n\nCette suite est-elle géométrique ?", False,
            [r" On " + PRIM_T('ajoute') + r" ${{r}}$ à chaque terme : la suite est arithmétique.",
             r"$u(1)={{eval:a+r}}$ et $u(2)={{eval:a+2*r}}$ : $\dfrac{u(1)}{u(0)}$ et"
             r" $\dfrac{u(2)}{u(1)}$ ne sont pas égaux."],
            H_A2, [var('a', '1..9'), var('r', '2..9')]),
    oui_non(E_A2 + r"$$u(n+1)={{q}}\times u(n)+{{b}}$$\n\nCette suite est-elle géométrique ?",
            False,
            [r" On multiplie par ${{q}}$ " + PRIM_T('puis on ajoute') + r" ${{b}}$ : ce n'est pas"
             r" une multiplication seule.",
             r"$u(1)={{eval:q*a+b}}$ et $u(2)={{eval:q*(q*a+b)+b}}$ : les quotients"
             r" $\dfrac{u(1)}{u(0)}$ et $\dfrac{u(2)}{u(1)}$ sont différents."],
            H_A2, [var('a', '1..9'), var('q', '2..4'), var('b', '1..9')]),
    oui_non(r"Voici les cinq premiers termes d'une suite $u$, à partir de $u(0)$ :\n\n"
            r"$${{a}} \quad ; \quad {{eval:a*q}} \quad ; \quad {{eval:a*q^2}} \quad ; \quad"
            r" {{eval:a*q^3}} \quad ; \quad {{eval:a*q^4}}$$\n\nCette suite semble-t-elle"
            r" géométrique ?", True,
            [r" $\dfrac{ {{eval:a*q}} }{ {{a}} }=\dfrac{ {{eval:a*q^2}} }{ {{eval:a*q}} }=\ldots"
             r"={{q}}$ : on multiplie toujours par ${{q}}$, la suite semble géométrique de raison "
             + p('{{q}}') + r"."],
            H_A2, [var('a', '1..5'), var('q', '2|3')]),
    oui_non(r"Voici les cinq premiers termes d'une suite $u$, à partir de $u(0)$ :\n\n"
            r"$${{c}} \quad ; \quad {{eval:c+1}} \quad ; \quad {{eval:c+4}} \quad ; \quad"
            r" {{eval:c+9}} \quad ; \quad {{eval:c+16}}$$\n\nCette suite semble-t-elle"
            r" géométrique ?", False,
            [r" $\dfrac{ {{eval:c+1}} }{ {{c}} }$ et $\dfrac{ {{eval:c+4}} }{ {{eval:c+1}} }$ ne"
             r" sont pas égaux : on ne multiplie pas toujours par le même nombre.",
             r"Les écarts $1$, $3$, $5$, $7$ ne sont pas constants non plus : la suite n'est ni"
             r" géométrique ni arithmétique."],
            H_A2, [var('c', '1..9')]),
]
S_A2 = (specs_oui_non(0, True, {'a': 3, 'q': 2}) + specs_oui_non(1, True, {'a': 40, 'k': 2})
        + specs_oui_non(2, True, {'a': 500, 't': 5}) + specs_oui_non(3, False, {'a': 2, 'r': 5})
        + specs_oui_non(4, False, {'a': 2, 'q': 3, 'b': 1})
        + specs_oui_non(5, True, {'a': 2, 'q': 3}) + specs_oui_non(6, False, {'c': 2}))
ajouter('A2-reconnaitre-une-suite-geometrique-a-termes-positifs', modele(
    'Reconnaître une suite géométrique à termes positifs', N_DEF, '1GEN-028', 1, V_A2, S_A2,
    'Oui ou non, termes positifs : u(n + 1) = q × u(n), u(n) ÷ k, hausse de t % (oui) ;'
    ' u(n) + r, q × u(n) + b (non) ; cinq termes en progression géométrique (oui) ; écarts 1, 3,'
    ' 5, 7 (non)', intent=None))

# --- M2 : quel calcul pour un terme de rang donné ? (1GEN-029) ---------------------------------

H_M2 = "Compte combien de fois on multiplie par la raison entre le terme connu et le terme cherché."
V_M2 = [
    choix(r"$u$ est une suite géométrique : on connaît $u(0)$ et sa raison $q$. Pour obtenir"
          r" $u(20)$, on calcule :",
          r"$u(0)\times q^{20}$",
          [r"$u(0)\times 20q$", r"$u(0)+20q$", r"$\left(u(0)\times q\right)^{20}$"],
          [r"De $u(0)$ à $u(20)$, on multiplie $20$ fois par $q$ : " + p(r'u(20)=u(0)\times q^{20}')
           + r".",
           r"$20q$ et $u(0)+20q$ ajoutent au lieu de multiplier (c'est le calcul d'une suite"
           r" arithmétique) ; seule la raison est à la puissance $20$, pas $u(0)$."],
          H_M2),
    choix(r"$u$ est une suite géométrique : on connaît $u(1)$ et sa raison $q$. Pour obtenir"
          r" $u(20)$, on calcule :",
          r"$u(1)\times q^{19}$",
          [r"$u(1)\times q^{20}$", r"$u(1)\times 19q$", r"$u(1)+19q$"],
          [r"De $u(1)$ à $u(20)$, on multiplie $20-1=19$ fois par $q$ : "
           + p(r'u(20)=u(1)\times q^{19}') + r".",
           r"$u(1)\times q^{20}$ donne $u(21)$ : une multiplication de trop."],
          H_M2),
    choix(r"La suite $u$ est définie par $u(0)={{a}}$ et, pour tout entier naturel $n$, par"
          r" $u(n+1)={{q}}\times u(n)$. Pour obtenir $u(20)$, on calcule :",
          r"${{a}}\times{{q}}^{20}$",
          [r"${{a}}+20\times{{q}}$", r"${{a}}\times20\times{{q}}$",
           r"$\left({{a}}\times{{q}}\right)^{20}$"],
          [r"On multiplie chaque terme par ${{q}}$ : $u$ est géométrique de premier terme ${{a}}$ et"
           r" de raison ${{q}}$, donc $u(n)={{a}}\times{{q}}^n$ et " + p(r'u(20)={{a}}\times{{q}}^{20}')
           + r".",
           r"Pas besoin de calculer les vingt termes un par un : la forme explicite donne $u(20)$"
           r" directement."],
          H_M2, [var('a', '2..9'), var('q', '2..5')]),
]
S_M2 = (specs_choix(0, 'u(0) × q^20', ['u(0) × 20q', 'u(0) + 20q', '(u(0) × q)^20'])
        + specs_choix(1, 'u(1) × q^19', ['u(1) × q^20', 'u(1) × 19q', 'u(1) + 19q'])
        + specs_choix(2, 'a × q^20', ['a + 20q', 'a × 20 × q', '(a × q)^20'], {'a': 3, 'q': 2}))
ajouter('M2-methode-terme-de-rang-donne-suite-geometrique', modele(
    'Méthode : quel calcul pour un terme de rang donné (suite géométrique) ?', N_TG, '1GEN-029', 2,
    V_M2, S_M2,
    'Choisir le calcul, sans le faire : u(0) × q^20, u(1) × q^19, récurrence → forme explicite'
    ' (pièges : 20q, + 20q, (u(0) × q)^20, une puissance de trop)', intent='method', delay=45))

# --- C1 : représentation graphique d'une suite géométrique (1GEN-031) --------------------------

H_C1 = "D'un point au suivant, on multiplie l'ordonnée par la raison."
V_C1 = [
    vrai_faux(r"Les points $(n\,;u(n))$ d'une suite géométrique de premier terme $u(0)>0$ et de"
              r" raison $q>1$ sont alignés.", False,
              [r" D'un point au suivant, on multiplie par $q>1$ : les écarts grandissent, les points"
               r" montent " + PRIM_T('de plus en plus vite') + r". Ils ne sont pas alignés.",
               r"Seuls les points d'une suite arithmétique sont alignés : on ajoute toujours la"
               r" même quantité."], H_C1),
    choix(r"$u$ est une suite géométrique de premier terme $u(0)>0$ et de raison $q>1$. Dans un"
          r" repère, les points $(n\,;u(n))$ :",
          r"montent de plus en plus vite",
          [r"sont alignés sur une droite qui monte", r"montent de moins en moins vite",
           r"descendent"],
          [r"On multiplie par $q>1$ : chaque terme est plus grand que le précédent, et l'écart"
           r" entre deux termes est lui-même multiplié par $q$. Les points " + PRIM_T('montent de'
           r' plus en plus vite') + r".",
           r"Ils ne sont pas alignés : c'est le cas d'une suite arithmétique."], H_C1),
    choix(r"$u$ est une suite géométrique de premier terme $u(0)>0$ et de raison $q$ comprise"
          r" entre $0$ et $1$. Dans un repère, les points $(n\,;u(n))$ :",
          r"descendent en se rapprochant de l'axe des abscisses, sans l'atteindre",
          [r"sont alignés sur une droite qui descend",
           r"descendent jusqu'à atteindre l'axe des abscisses", r"montent de moins en moins vite"],
          [r"On multiplie par $q<1$ : chaque terme est plus petit que le précédent, mais reste"
           r" strictement positif. Les points " + PRIM_T('descendent vers l\'axe des abscisses')
           + r" sans jamais l'atteindre.",
           r"Les écarts diminuent : les points ne sont pas alignés."], H_C1),
    vrai_faux(r"La représentation graphique d'une suite est un nuage de points isolés : on ne"
              r" relie pas les points.", True,
              [r" Une suite n'est définie que pour les entiers $n$ : on place les points"
               r" $(n\,;u(n))$ " + PRIM_T('sans les relier') + r"."], H_C1),
]
S_C1 = (specs_vf(0, False) + specs_choix(1, 'De plus en plus vite',
                                         ['alignés', 'de moins en moins vite', 'descendent'])
        + specs_choix(2, "Vers l'axe sans l'atteindre",
                      ['alignés', "atteignent l'axe", 'montent'])
        + specs_vf(3, True))
ajouter('C1-cours-representation-graphique-suite-geometrique', modele(
    "Cours : représentation graphique d'une suite géométrique", N_REP, '1GEN-031', 1, V_C1, S_C1,
    'Points (n ; u(n)) non alignés ; q > 1 : ils montent de plus en plus vite ; 0 < q < 1 : ils'
    " descendent vers l'axe des abscisses sans l'atteindre ; nuage de points isolés"))

# =============================================================================================
# Partie 2 : Modéliser une croissance exponentielle
# =============================================================================================

# --- C2 : croissance exponentielle, vrai ou faux (1GEN-038) ------------------------------------

H_C2 = ("Croissance exponentielle : on multiplie par le même nombre à chaque étape. Croissance"
        " linéaire : on ajoute la même quantité.")
items_c2 = [
    (r"Une grandeur qu'on multiplie par le même nombre positif à chaque étape suit une croissance"
     r" ou une décroissance exponentielle.", True,
     [r" C'est la définition : même coefficient multiplicateur à pas constant. Elle se modélise"
      r" par une " + PRIM_T('suite géométrique') + r"."]),
    (r"Une grandeur qui augmente de $5\,\%$ par an pendant $10$ ans augmente en tout de"
     r" $50\,\%$.", False,
     [r" On multiplie $10$ fois par $1{,}05$ : $1{,}05^{10}\approx1{,}629$, soit une hausse"
      r" d'environ " + p(r'63\,\%') + r".",
      r"Les pourcentages ne s'ajoutent pas : chaque hausse porte sur une valeur déjà augmentée."]),
    (r"Une quantité qui baisse de $10\,\%$ chaque année finit par s'annuler.", False,
     [r" Chaque année, on multiplie par $0{,}9$ : la quantité diminue et se rapproche de $0$,"
      r" mais reste " + PRIM_T('strictement positive') + r"."]),
    (r"Une quantité divisée par $2$ toutes les heures suit une suite géométrique de raison"
     r" $0{,}5$.", True,
     [r" Diviser par $2$, c'est multiplier par " + p(r'0{,}5') + r" : suite géométrique de"
      r" raison $0{,}5$, décroissance exponentielle."]),
    (r"Une quantité qui augmente de $200$ chaque année suit une croissance exponentielle.", False,
     [r" On " + PRIM_T('ajoute') + r" la même quantité : c'est une croissance linéaire (suite"
      r" arithmétique de raison $200$), pas exponentielle."]),
    (r"Une croissance exponentielle (raison supérieure à $1$) finit toujours par dépasser une"
     r" croissance linéaire, même si elle part de plus bas.", True,
     [r" Les écarts d'une suite géométrique de raison $q>1$ sont multipliés par $q$ à chaque"
      r" étape : ils finissent par dépasser toute quantité ajoutée fixe, et la suite"
      r" géométrique " + PRIM_T('passe devant') + r"."]),
]
V_C2, S_C2 = [], []
for k, (aff, vrai, steps) in enumerate(items_c2):
    V_C2.append(vrai_faux(aff, vrai, steps, H_C2))
    S_C2 += specs_vf(k, vrai)
ajouter('C2-cours-croissance-exponentielle-vrai-ou-faux', modele(
    'Cours : croissance exponentielle, vrai ou faux', N_EXP, '1GEN-038', 1, V_C2, S_C2,
    'Vrai ou faux : même multiplication à chaque étape = croissance exponentielle ; + 5 % pendant'
    ' 10 ans ≠ + 50 % ; − 10 % par an ne s\'annule jamais ; ÷ 2 = raison 0,5 ; + 200 par an est'
    ' linéaire ; l\'exponentielle passe devant le linéaire'))

# --- M3 : arithmétique ou géométrique, quelle raison ? (1GEN-056) ------------------------------

H_M3 = "Ajoute-t-on la même quantité, ou multiplie-t-on par le même nombre ?"
V_M3 = [
    choix(r"Le loyer d'un appartement augmente de ${{t}}\,\%$ par an. On modélise le loyer de"
          r" l'année $n$ par une suite :",
          r"géométrique de raison ${{eval:1+t/100;d}}$",
          [r"arithmétique de raison ${{t}}$", r"géométrique de raison ${{t}}$",
           r"géométrique de raison ${{eval:t/100;d}}$"],
          [r"Augmenter de ${{t}}\,\%$, c'est multiplier par $1+\dfrac{ {{t}} }{100}$ : suite "
           + PRIM_T('géométrique') + r" de raison " + p('{{eval:1+t/100;d}}') + r".",
           r"${{eval:t/100;d}}$ est le taux, pas le coefficient multiplicateur."],
          H_M3, [var('t', '2..9')]),
    choix(r"La valeur d'une moto baisse de ${{t}}\,\%$ par an. On modélise sa valeur l'année $n$"
          r" par une suite :",
          r"géométrique de raison ${{eval:1-t/100;d}}$",
          [r"géométrique de raison ${{eval:t/100;d}}$", r"arithmétique de raison $-{{t}}$",
           r"géométrique de raison ${{eval:1+t/100;d}}$"],
          [r"Baisser de ${{t}}\,\%$, c'est multiplier par $1-\dfrac{ {{t}} }{100}$ : suite "
           + PRIM_T('géométrique') + r" de raison " + p('{{eval:1-t/100;d}}') + r".",
           r"Une raison supérieure à $1$ ferait augmenter la valeur."],
          H_M3, [var('t', '10|15|20|25|30')]),
    choix(r"Chaque mois, Léa verse ${{r}}$ € de plus sur son livret, sans intérêts. On modélise la"
          r" somme du mois $n$ par une suite :",
          r"arithmétique de raison ${{r}}$",
          [r"géométrique de raison ${{r}}$", r"géométrique de raison ${{eval:1+r/100;d}}$",
           r"arithmétique de raison ${{eval:r/100;d}}$"],
          [r"On " + PRIM_T('ajoute') + r" ${{r}}$ € chaque mois : suite arithmétique de raison "
           + p('{{r}}') + r".",
           r"Ce n'est pas un pourcentage : rien n'est multiplié."],
          H_M3, [var('r', '20|30|50|80')]),
    choix(r"Le nombre de bactéries d'une culture double toutes les heures. On modélise le nombre de"
          r" bactéries au bout de $n$ heures par une suite :",
          r"géométrique de raison $2$",
          [r"arithmétique de raison $2$", r"géométrique de raison $0{,}5$",
           r"géométrique de raison $1{,}02$"],
          [r"Doubler, c'est " + PRIM_T('multiplier par 2') + r" : suite géométrique de raison "
           + p('2') + r".",
           r"Ajouter $2$ ne double pas ; $1{,}02$ correspond à une hausse de $2\,\%$."],
          H_M3),
]
S_M3 = (specs_choix(0, 'Géométrique, 1 + t/100', ['arithmétique t', 'géométrique t',
                                                  'géométrique t/100'], {'t': 3})
        + specs_choix(1, 'Géométrique, 1 − t/100', ['géométrique t/100', 'arithmétique −t',
                                                    'géométrique 1 + t/100'], {'t': 20})
        + specs_choix(2, 'Arithmétique, r', ['géométrique r', 'géométrique 1 + r/100',
                                             'arithmétique r/100'], {'r': 50})
        + specs_choix(3, 'Géométrique, 2', ['arithmétique 2', 'géométrique 0,5',
                                            'géométrique 1,02']))
ajouter('M3-methode-arithmetique-ou-geometrique-quelle-raison', modele(
    'Méthode : suite arithmétique ou suite géométrique, quelle raison ?', N_EXP, '1GEN-056', 2,
    V_M3, S_M3,
    'Une situation → le modèle et sa raison : + t % (géométrique 1 + t/100), − t %'
    ' (géométrique 1 − t/100), + r € par mois (arithmétique r), double (géométrique 2)',
    intent='method', delay=45))

# --- P1 : motifs, rumeur et épidémie (1GEN-056) -----------------------------------------------

M_P1_MOINS = ("Une multiplication de moins : de l'étape 0 à l'étape {{n}}, on multiplie {{n}}"
              " fois.")
M_P1_PLUS = ("Une multiplication de trop : de l'étape 0 à l'étape {{n}}, on multiplie {{n}}"
             " fois, pas {{eval:n+1}}.")
M_P1_PROD = ("On multiplie {{n}} fois de suite par le même nombre : c'est une puissance, pas un"
             " produit par {{n}}.")
M_P1_RETIRE = ("C'est l'aire retirée qu'on a gardée : à chaque étape, l'aire noire est multipliée"
               " par 0,75, pas par 0,25.")
M_P1_LIN = ("On retire le quart de l'aire qui reste, pas le quart de l'aire de départ : l'aire est"
            " multipliée par 0,75 à chaque étape.")

DOM_P1A = {'n': R(4, 6)}
verifier('P1 v1', DOM_P1A, [], lambda v: 3 ** v['n'],
         [lambda v: 3 ** (v['n'] - 1), lambda v: 3 ** (v['n'] + 1), lambda v: 3 * v['n']])
DOM_P1B = {'a': [64, 128, 256], 'n': R(2, 4)}
C_P1B = [lambda v: v['a'] % (4 ** v['n']) == 0]
verifier('P1 v2', DOM_P1B, C_P1B, lambda v: v['a'] * Fr(3, 4) ** v['n'],
         [lambda v: v['a'] * Fr(1, 4) ** v['n'], lambda v: v['a'] * (1 - Fr(v['n'], 4)),
          lambda v: v['a'] * Fr(3, 4) ** (v['n'] - 1)])
DOM_P1C = {'c': R(2, 5), 'k': R(2, 4), 'n': R(3, 5)}
C_P1C = [lambda v: v['c'] * v['k'] ** v['n'] <= 5000, lambda v: v['k'] ** (v['n'] - 2) != v['n']]
verifier('P1 v3', DOM_P1C, C_P1C, lambda v: v['c'] * v['k'] ** v['n'],
         [lambda v: v['c'] * v['k'] ** (v['n'] - 1), lambda v: v['c'] * v['k'] ** (v['n'] + 1),
          lambda v: v['c'] * v['k'] * v['n']])
DOM_P1D = {'c': [16, 32, 64], 'r': [Fr(3, 2), 2, Fr(5, 2)], 'n': R(3, 4)}
C_P1D = [lambda v: v['c'] % (2 ** v['n']) == 0, lambda v: v['r'] ** (v['n'] - 2) != v['n']]
verifier('P1 v4', DOM_P1D, C_P1D, lambda v: v['c'] * v['r'] ** v['n'],
         [lambda v: v['c'] * v['r'] ** (v['n'] - 1), lambda v: v['c'] * v['r'] ** (v['n'] + 1),
          lambda v: v['c'] * v['r'] * v['n']])


def erreurs_puissance(c, k):
    """Les trois erreurs de P1 v1, v3, v4 : exposant n − 1, n + 1, produit par n."""
    return [erreur('{{eval:' + c + '*' + k + '^(n-1)}}', M_P1_MOINS, 'Exposant n − 1'),
            erreur('{{eval:' + c + '*' + k + '^(n+1)}}', M_P1_PLUS, 'Exposant n + 1'),
            erreur('{{eval:' + c + '*' + k + '*n}}', M_P1_PROD, 'Produit au lieu de puissance')]


V_P1 = [
    variation(
        r"On construit le triangle de Sierpinski : à l'étape $0$, un triangle noir. À chaque étape,"
        r" chaque triangle noir est partagé en quatre triangles, et l'on retire celui du milieu :"
        r" le nombre de triangles noirs est multiplié par $3$.\n\nÀ l'étape ${{n}}$, il y a $?$"
        r" triangles noirs.",
        [var('n', '4..6')],
        [case('{{eval:3^n}}', erreurs_puissance('1', '3'))],
        [r"Le nombre de triangles noirs est une suite géométrique de premier terme $u(0)=1$ et de"
         r" raison $3$ : $u(n)=3^n$.",
         r"$u({{n}})=3^{ {{n}} }=" + PRIM + r"{ {{eval:3^n}} }$ triangles noirs."],
        "À chaque étape, on multiplie le nombre de triangles par 3."),
    variation(
        r"Dans le triangle de Sierpinski, l'aire noire de départ vaut ${{a}}~\text{cm}^2$. À"
        r" chaque étape, on retire le quart de l'aire noire qui reste.\n\nAprès ${{n}}$ étapes,"
        r" l'aire noire vaut $?~\text{cm}^2$.",
        [var('a', '64|128|256'), var('n', '2..4')],
        [case('{{eval:a*0.75^n}}', [
            erreur('{{eval:a*0.25^n}}', M_P1_RETIRE, 'Aire retirée'),
            erreur('{{eval:a*(1-n/4)}}', M_P1_LIN, 'Quart de l\'aire de départ'),
            erreur('{{eval:a*0.75^(n-1)}}', M_P1_MOINS, 'Exposant n − 1')])],
        [r"Retirer le quart, c'est multiplier par $1-\dfrac{1}{4}=0{,}75$ : l'aire noire est une"
         r" suite géométrique de premier terme ${{a}}$ et de raison $0{,}75$.",
         r"Après ${{n}}$ étapes : ${{a}}\times0{,}75^{ {{n}} }=" + PRIM
         + r"{ {{eval:a*0.75^n}} }~\text{cm}^2$."],
        "Retirer le quart de ce qui reste, c'est multiplier par 0,75.",
        conditions=['mod(a, 4^n) == 0']),
    variation(
        r"Le jour $0$, ${{c}}$ personnes apprennent une rumeur. Chaque jour, chaque personne qui"
        r" vient de l'apprendre la répète à ${{k}}$ personnes qui ne la connaissaient pas : le"
        r" nombre de nouvelles personnes est multiplié par ${{k}}$ chaque jour.\n\nLe jour ${{n}}$,"
        r" la rumeur atteint $?$ nouvelles personnes.",
        [var('c', '2..5'), var('k', '2..4'), var('n', '3..5')],
        [case('{{eval:c*k^n}}', erreurs_puissance('c', 'k'))],
        [r"Le nombre de nouvelles personnes est une suite géométrique de premier terme"
         r" $u(0)={{c}}$ et de raison ${{k}}$ : $u(n)={{c}}\times{{k}}^n$.",
         r"$u({{n}})={{c}}\times{{k}}^{ {{n}} }=" + PRIM + r"{ {{eval:c*k^n}} }$ personnes."],
        "Le nombre de nouvelles personnes est multiplié par le même nombre chaque jour.",
        conditions=['c*k^n <= 5000', 'k^(n-2) != n']),
    variation(
        r"Au début d'une épidémie, ${{c}}$ personnes sont malades (génération $0$). Le taux de"
        r" reproduction du virus est $R_0={{eval:r;d}}$ : chaque malade en contamine en moyenne"
        r" ${{eval:r;d}}$ autres, qui forment la génération suivante.\n\nÀ la génération ${{n}}$,"
        r" on compte $?$ nouveaux malades.",
        [var('c', '16|32|64'), var('r', '1.5|2|2.5'), var('n', '3..4')],
        [case('{{eval:c*r^n}}', erreurs_puissance('c', 'r'))],
        [r"Le nombre de malades d'une génération est multiplié par $R_0$ : suite géométrique de"
         r" premier terme ${{c}}$ et de raison ${{eval:r;d}}$.",
         r"Génération ${{n}}$ : ${{c}}\times{{eval:r;d}}^{ {{n}} }=" + PRIM
         + r"{ {{eval:c*r^n}} }$ nouveaux malades."],
        "Chaque génération compte R0 fois plus de malades que la précédente.",
        conditions=['mod(c, 2^n) == 0', 'r^(n-2) != n']),
]
S_P1 = []
for vi, vs, juste, errs in [
        (0, {'n': 4}, '81', [('27', 'MOINS'), ('243', 'PLUS'), ('12', 'PROD')]),
        (1, {'a': 64, 'n': 2}, '36', [('4', 'RETIRE'), ('32', 'LIN'), ('48', 'MOINS')]),
        (2, {'c': 3, 'k': 3, 'n': 4}, '243', [('81', 'MOINS'), ('729', 'PLUS'), ('36', 'PROD')]),
        (3, {'c': 16, 'r': 2, 'n': 3}, '128', [('64', 'MOINS'), ('256', 'PLUS'), ('96', 'PROD')])]:
    S_P1.append(spec('Bonne réponse', vi, [juste], 'correct', vs))
    for rep, cle in errs:
        message = (globals()['M_P1_' + cle].replace('{{eval:n+1}}', str(vs['n'] + 1))
                   .replace('{{n}}', str(vs['n'])))
        S_P1.append(spec('Erreur prévue : ' + cle.lower(), vi, [rep], 'incorrect', vs, message))
ajouter('P1-probleme-motifs-rumeur-et-epidemie', modele(
    'Problème : motifs, rumeur et épidémie', N_EXP, '1GEN-056', 2, V_P1, S_P1,
    'Situations du BO : triangles de Sierpinski (3^n), aire restante (a × 0,75^n), rumeur'
    ' (c × k^n), épidémie de taux R0 (c × R0^n) ; erreurs : exposant n − 1, n + 1, produit par n',
    intent=None, delay=120))

# --- M4 : seuil d'une suite géométrique, étapes (1GEN-044) ------------------------------------

H_M4 = "On calcule les termes un à un jusqu'à franchir le seuil."
ETAPES_M4 = [
    [r"Modéliser : $u(n)=1000\times1{,}04^n$.",
     r"Calculer les termes successifs $u(1)$, $u(2)$, … à la calculatrice ou au tableur.",
     r"Repérer le premier rang $n$ pour lequel $u(n)>1500$.",
     r"Conclure : le capital dépasse $1500$ € au bout de $n$ années."],
    [r"Modéliser : $u(n)=200\times0{,}8^n$.",
     r"Calculer les termes successifs $u(1)$, $u(2)$, … à la calculatrice ou au tableur.",
     r"Repérer le premier rang $n$ pour lequel $u(n)<50$.",
     r"Conclure : la quantité passe sous $50$ mg au bout de $n$ heures."],
]
V_M4 = [
    ranger(r"On place $1000$ € à $4\,\%$ par an, à intérêts composés. On cherche au bout de combien"
           r" d'années le capital dépasse $1500$ €.\n\nRange les étapes de la démarche dans"
           r" l'ordre.", ETAPES_M4[0],
           [r"Le capital est multiplié par $1{,}04$ chaque année : $u(n)=1000\times1{,}04^n$.",
            r"On calcule les termes un à un jusqu'au " + PRIM_T('premier') + r" qui dépasse"
            r" $1500$, puis on conclut dans le contexte."], H_M4),
    ranger(r"On injecte $200$ mg d'un médicament ; la quantité dans le sang baisse de $20\,\%$ par"
           r" heure. On cherche au bout de combien d'heures elle passe sous $50$ mg.\n\nRange les"
           r" étapes de la démarche dans l'ordre.", ETAPES_M4[1],
           [r"La quantité est multipliée par $0{,}8$ chaque heure : $u(n)=200\times0{,}8^n$.",
            r"On calcule les termes un à un jusqu'au " + PRIM_T('premier') + r" qui passe sous"
            r" $50$, puis on conclut dans le contexte."], H_M4),
]
S_M4 = specs_ranger(0, ordre('M4-0', 4)) + specs_ranger(1, ordre('M4-1', 4))
ajouter('M4-methode-seuil-suite-geometrique-etapes', modele(
    "Méthode : seuil d'une suite géométrique (étapes)", N_SEUIL, '1GEN-044', 2, V_M4, S_M4,
    'Étapes à ranger, croissance (capital) et décroissance (médicament) : modéliser par'
    ' u(n) = u(0) × q^n, calculer les termes successifs, repérer le premier qui franchit le'
    ' seuil, conclure', intent='method', delay=60))

# --- A1 : seuil par les termes successifs (1GEN-044) ------------------------------------------

M_A1_AVANT = ("C'est le dernier rang où le seuil n'est pas encore franchi : continue d'un terme.")
M_A1_APRES = ("Le seuil est déjà franchi au rang précédent : regarde le terme d'avant.")
M_A1_VALEUR = ("C'est la valeur du terme : on demande le rang n, un nombre entier d'étapes.")
M_A1_LIN = ("Tu as raisonné comme si l'on ajoutait toujours la même quantité ; ici on multiplie"
            " par la raison : calcule les termes successifs.")


def seuil_rang(a, q, s, monte):
    n, u = 0, Fr(a)
    while (u <= s) if monte else (u >= s):
        n += 1
        u *= q
    return n


def plafond(x):
    return -((-x.numerator) // x.denominator)


def lineaire(a, q, s, monte):
    x = (Fr(s) / a - 1) / (q - 1) if monte else (1 - Fr(s) / a) / (1 - q)
    return plafond(x)


def s_milieu(a, q, N):
    """Seuil entier entre u(N − 1) et u(N) (arrondi du milieu)."""
    m = (a * q ** (N - 1) + a * q ** N) / 2
    return int(m + Fr(1, 2))


DOM_A1A = {'a': R(1, 5), 'q': [2, 3], 'N': R(3, 6)}
C_A1A = [lambda v: v['a'] * v['q'] ** v['N'] <= 2000]
verifier('A1 v1', DOM_A1A, C_A1A + [lambda v: seuil_rang(
    v['a'], v['q'], v['a'] * v['q'] ** (v['N'] - 1) * (v['q'] + 1) / 2, True) == v['N']],
    lambda v: v['N'], [lambda v: v['N'] - 1, lambda v: v['N'] + 1,
                       lambda v: v['a'] * v['q'] ** v['N']])
DOM_A1B = {'a': [100, 200, 500], 'q': [Fr(6, 5), Fr(3, 2)], 'N': R(3, 8)}
C_A1B = [lambda v: abs(lineaire(v['a'], v['q'], s_milieu(v['a'], v['q'], v['N']), True)
                       - v['N']) >= 2]
verifier('A1 v2', DOM_A1B, C_A1B + [lambda v: seuil_rang(
    v['a'], v['q'], s_milieu(v['a'], v['q'], v['N']), True) == v['N']],
    lambda v: v['N'], [lambda v: v['N'] - 1, lambda v: v['N'] + 1,
                       lambda v: lineaire(v['a'], v['q'], s_milieu(v['a'], v['q'], v['N']), True)])
DOM_A1C = {'a': [100, 200, 500, 1000], 'q': [Fr(1, 2), Fr(4, 5)], 'N': R(2, 8)}
C_A1C = [lambda v: v['a'] * v['q'] ** v['N'] >= 5,
         lambda v: abs(lineaire(v['a'], v['q'], s_milieu(v['a'], v['q'], v['N']), False)
                       - v['N']) >= 2]
verifier('A1 v3', DOM_A1C, C_A1C + [lambda v: seuil_rang(
    v['a'], v['q'], s_milieu(v['a'], v['q'], v['N']), False) == v['N']],
    lambda v: v['N'], [lambda v: v['N'] - 1, lambda v: v['N'] + 1,
                       lambda v: lineaire(v['a'], v['q'], s_milieu(v['a'], v['q'], v['N']), False)])

# Rang « linéaire » dans le langage des modèles : plafond(x) = -floor(-x)
LIN_MONTE = '{{eval:-floor(-((s/a-1)/(q-1)))}}'
LIN_DESC = '{{eval:-floor(-((1-s/a)/(1-q)))}}'

V_A1 = [
    variation(
        r"$u$ est la suite géométrique de premier terme $u(0)={{a}}$ et de raison ${{q}}$.\n\nLe"
        r" plus petit entier $n$ tel que $u(n)>{{s}}$ est $n=?$.",
        [var('a', '1..5'), var('q', '2|3'), var('N', '3..6'),
         var('s', 'eval:a*q^(N-1)*(q+1)/2')],
        [case('{{N}}', [erreur('{{eval:N-1}}', M_A1_AVANT, 'Dernier rang avant le seuil'),
                        erreur('{{eval:N+1}}', M_A1_APRES, 'Un rang de trop'),
                        erreur('{{eval:a*q^N}}', M_A1_VALEUR, 'Valeur du terme')])],
        [r"On multiplie par ${{q}}$ d'un terme au suivant : $u({{eval:N-1}})={{eval:a*q^(N-1)}}"
         r"\leqslant{{s}}$ et $u({{N}})={{eval:a*q^N}}>{{s}}$.",
         r"La suite est croissante : le plus petit rang est $n=" + PRIM + r"{ {{N}} }$."],
        "Calcule u(1), u(2), … en multipliant chaque fois par la raison.",
        conditions=['a*q^N <= 2000']),
    variation(
        r"$u$ est la suite géométrique de premier terme $u(0)={{a}}$ et de raison"
        r" ${{eval:q;d}}$.\n\nÀ la calculatrice, le plus petit entier $n$ tel que $u(n)>{{s}}$ est"
        r" $n=?$.",
        [var('a', '100|200|500'), var('q', '1.2|1.5'), var('N', '3..8'),
         var('s', 'eval:round(a*q^(N-1)*(1+q)/2)')],
        [case('{{N}}', [erreur('{{eval:N-1}}', M_A1_AVANT, 'Dernier rang avant le seuil'),
                        erreur('{{eval:N+1}}', M_A1_APRES, 'Un rang de trop'),
                        erreur(LIN_MONTE, M_A1_LIN, 'Raisonnement linéaire')])],
        [r"$u(n)={{a}}\times{{eval:q;d}}^n$ : $u({{eval:N-1}})\approx{{eval:round(100*a*q^(N-1))/100;d}}"
         r"\leqslant{{s}}$ et $u({{N}})\approx{{eval:round(100*a*q^N)/100;d}}>{{s}}$.",
         r"La suite est croissante : le plus petit rang est $n=" + PRIM + r"{ {{N}} }$."],
        "Utilise la touche puissance, ou le tableau de valeurs de la calculatrice.",
        conditions=['abs(-floor(-((s/a-1)/(q-1))) - N) >= 2', 'a*q^(N-1) < s', 's < a*q^N']),
    variation(
        r"$u$ est la suite géométrique de premier terme $u(0)={{a}}$ et de raison"
        r" ${{eval:q;d}}$.\n\nÀ la calculatrice, le plus petit entier $n$ tel que $u(n)<{{s}}$ est"
        r" $n=?$.",
        [var('a', '100|200|500|1000'), var('q', '0.5|0.8'), var('N', '2..8'),
         var('s', 'eval:round(a*q^(N-1)*(1+q)/2)')],
        [case('{{N}}', [erreur('{{eval:N-1}}', M_A1_AVANT, 'Dernier rang avant le seuil'),
                        erreur('{{eval:N+1}}', M_A1_APRES, 'Un rang de trop'),
                        erreur(LIN_DESC, M_A1_LIN, 'Raisonnement linéaire')])],
        [r"$u(n)={{a}}\times{{eval:q;d}}^n$ : $u({{eval:N-1}})\approx{{eval:round(100*a*q^(N-1))/100;d}}"
         r"\geqslant{{s}}$ et $u({{N}})\approx{{eval:round(100*a*q^N)/100;d}}<{{s}}$.",
         r"La suite est décroissante : le plus petit rang est $n=" + PRIM + r"{ {{N}} }$."],
        "Utilise la touche puissance, ou le tableau de valeurs de la calculatrice.",
        conditions=['a*q^N >= 5', 'abs(-floor(-((1-s/a)/(1-q))) - N) >= 2', 'a*q^N < s',
                    's < a*q^(N-1)']),
]
S_A1 = [
    spec('Bonne réponse', 0, ['4'], 'correct', {'a': 3, 'q': 2, 'N': 4, 's': 36}),
    spec('Erreur prévue : rang d\'avant', 0, ['3'], 'incorrect', {'a': 3, 'q': 2, 'N': 4, 's': 36},
         M_A1_AVANT),
    spec('Erreur prévue : rang de trop', 0, ['5'], 'incorrect', {'a': 3, 'q': 2, 'N': 4, 's': 36},
         M_A1_APRES),
    spec('Erreur prévue : valeur', 0, ['48'], 'incorrect', {'a': 3, 'q': 2, 'N': 4, 's': 36},
         M_A1_VALEUR),
    spec('Bonne réponse', 1, ['6'], 'correct', {'a': 100, 'q': '1.5', 'N': 6, 's': 949}),
    spec('Erreur prévue : linéaire', 1, ['17'], 'incorrect',
         {'a': 100, 'q': '1.5', 'N': 6, 's': 949}, M_A1_LIN),
    spec('Bonne réponse', 2, ['5'], 'correct', {'a': 1000, 'q': '0.5', 'N': 5, 's': 47}),
    spec('Erreur prévue : rang d\'avant', 2, ['4'], 'incorrect',
         {'a': 1000, 'q': '0.5', 'N': 5, 's': 47}, M_A1_AVANT),
]
ajouter('A1-seuil-d-une-suite-geometrique-par-les-termes-successifs', modele(
    "Seuil d'une suite géométrique par les termes successifs", N_SEUIL, '1GEN-044', 2, V_A1, S_A1,
    'Plus petit n tel que u(n) > S (raison entière, puis décimale à la calculatrice) ou u(n) < S'
    ' (raison entre 0 et 1) ; erreurs : rang d\'avant, rang de trop, valeur du terme ou rang'
    ' trouvé en raisonnant linéairement', intent=None, delay=90))


def ecrire(nom, m):
    m = sauts(m)
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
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
