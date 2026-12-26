"""Écrit les 7 modèles neufs du chantier series-1gen-independance (1re générale, « Répéter une
expérience : l'indépendance ») dans scripts/questions/1gen-series-independance/.

Phase 0 : docs/wip/series-1gen-independance-progress.md, section « Lot des modèles : phase 0 » (C1, M1,
M2, C2, C3, M3, P1), validée par David le 2026-12-17 ; contenu : la composition validée,
docs/wip/questions/series-1gen-independance-composition.py.

Programme de 1re G : indépendance de deux évènements (utiliser, justifier) ; répétition de n ⩽ 4
épreuves de Bernoulli identiques et indépendantes, arbre et probabilités. Ni loi ni schéma de
Bernoulli, ni variable aléatoire, ni formule des probabilités totales nommée.

Formes : comme le lot series-1gen-geometriques (vrai/faux `melanger: non` ; choix simple, bonne
proposition en premier). Intention (ADR 0057) : `intent` = course (Cours), method (Méthodes) ; rien
pour P1. P1 : erreurs prévues vérifiées sur tous les tirages par la fonction `verifier` (aucune
n'égale la bonne réponse, deux erreurs d'une case jamais égales). Aucune variable `e` ni `i`.
Données fictives.

Usage : python3 docs/wip/questions/series-1gen-independance.py scripts/questions/1gen-series-independance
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
# Briques (comme series-1gen-geometriques.py)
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


def frac(x):
    """Réponse d'une spec, telle que l'élève l'écrit : entier, décimal ou fraction."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        return str(float(x)).replace('.', ',')
    return r'\frac{' + str(x.numerator) + '}{' + str(x.denominator) + '}'


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


R = lambda a, b: list(range(a, b + 1))  # noqa: E731

N_IND = 'Probabilités > Probabilités conditionnelles > indépendance'
N_REP = 'Probabilités > Probabilités conditionnelles > épreuves indépendantes successives'

FORME = r"Réponds par une fraction irréductible ou par un nombre décimal exact."

# =============================================================================================
# Partie 1 : Indépendance de deux évènements
# =============================================================================================

# --- C1 : carte de l'indépendance (1GEN-009) -------------------------------------------------

STEPS_C1 = [
    r"Deux évènements $A$ et $B$ sont **indépendants** lorsque "
    + p(r'P(A\cap B)=P(A)\times P(B)') + r".",
    r"Si $P(A)\neq0$, cela revient à $P_A(B)=P(B)$ : savoir que $A$ est réalisé **ne change pas**"
    r" la probabilité de $B$.",
    r"Pour **justifier** l'indépendance, on compare $P(A\cap B)$ et $P(A)\times P(B)$ (ou $P_A(B)$"
    r" et $P(B)$). Pour l'**utiliser**, on calcule $P(A\cap B)=P(A)\times P(B)$.",
    r"À ne pas confondre : deux évènements **incompatibles** ($A\cap B=\varnothing$) de probabilités"
    r" non nulles ne sont **jamais** indépendants.",
]
V_C1 = [
    carte(r"Quand dit-on que deux évènements $A$ et $B$ sont indépendants ?", STEPS_C1,
          "Une égalité entre P(A ∩ B) et un produit."),
    carte(r"$A$ et $B$ sont indépendants et $P(A)\neq0$. Que vaut $P_A(B)$ ? Pourquoi ?", STEPS_C1,
          "Savoir que A est réalisé ne change rien pour B."),
]
ajouter('C1-cours-carte-independance-de-deux-evenements', modele(
    "Cours : l'indépendance de deux évènements (carte)", N_IND, '1GEN-009', 1, V_C1, [],
    "Carte de cours : A et B indépendants lorsque P(A ∩ B) = P(A) × P(B) ; si P(A) ≠ 0, P_A(B) ="
    " P(B) ; justifier, utiliser ; incompatibles ≠ indépendants",
    options={'courseCard': True}))

# --- M1 : justifier l'indépendance, que comparer ? (1GEN-047) --------------------------------

H_M1 = "Indépendants : P(A ∩ B) = P(A) × P(B), ou encore P_A(B) = P(B)."
V_M1 = [
    choix(r"On connaît $P(A)$, $P(B)$ et $P(A\cap B)$. Pour savoir si $A$ et $B$ sont"
          r" indépendants, on compare :",
          r"$P(A\cap B)$ et $P(A)\times P(B)$",
          [r"$P(A\cap B)$ et $P(A)+P(B)$", r"$P(A)$ et $P(B)$",
           r"$A\cap B$ et l'ensemble vide"],
          [r"$A$ et $B$ sont indépendants si et seulement si "
           + p(r'P(A\cap B)=P(A)\times P(B)') + r" : on calcule le produit et on le compare.",
           r"$A\cap B=\varnothing$ dit que $A$ et $B$ sont incompatibles, ce qui est une autre"
           r" notion ; deux évènements de même probabilité ne sont pas forcément indépendants."],
          H_M1),
    choix(r"On connaît $P(A)\neq0$, $P_A(B)$ et $P(B)$. Pour savoir si $A$ et $B$ sont"
          r" indépendants, on compare :",
          r"$P_A(B)$ et $P(B)$",
          [r"$P_A(B)$ et $P(A)$", r"$P_A(B)$ et $P_B(A)$", r"$P(A)$ et $P(B)$"],
          [r"$A$ et $B$ sont indépendants lorsque savoir que $A$ est réalisé ne change pas la"
           r" probabilité de $B$ : " + p(r'P_A(B)=P(B)') + r".",
           r"$P_A(B)$ est une probabilité de $B$ : on la compare à la probabilité de $B$, pas à"
           r" celle de $A$."],
          H_M1),
    choix(r"Un tableau croisé donne les effectifs d'une population selon deux caractères $A$ et"
          r" $B$. On choisit un individu au hasard. Pour savoir si $A$ et $B$ sont indépendants,"
          r" on compare :",
          r"la proportion de $B$ parmi les individus de $A$ et la proportion de $B$ dans toute la"
          r" population",
          [r"l'effectif de $A\cap B$ et l'effectif de $B$",
           r"la proportion de $A$ et la proportion de $B$ dans toute la population",
           r"l'effectif de $A\cap B$ et $0$"],
          [r"La proportion de $B$ parmi les individus de $A$ est $P_A(B)$ ; celle de $B$ dans toute"
           r" la population est $P(B)$. On compare " + p(r'P_A(B)') + r" et "
           + p(r'P(B)') + r".",
           r"Comparer des effectifs ne suffit pas : il faut comparer des proportions."],
          H_M1),
    choix(r"$A$ et $B$ sont deux évènements incompatibles, avec $P(A)>0$ et $P(B)>0$. Alors"
          r" $A$ et $B$ :",
          r"ne sont pas indépendants",
          [r"sont indépendants", r"peuvent être indépendants ou non : il faut calculer"],
          [r"$A\cap B=\varnothing$, donc $P(A\cap B)=0$, alors que $P(A)\times P(B)>0$ : "
           + PRIM_T('ils ne sont pas indépendants') + r".",
           r"Si $A$ est réalisé, $B$ ne peut pas l'être : savoir $A$ change tout pour $B$."],
          H_M1),
]
S_M1 = (specs_choix(0, 'P(A ∩ B) et P(A) × P(B)', ['somme', 'P(A) et P(B)', 'ensemble vide'])
        + specs_choix(1, 'P_A(B) et P(B)', ['P_A(B) et P(A)', 'P_A(B) et P_B(A)', 'P(A) et P(B)'])
        + specs_choix(2, 'Proportions de B', ['effectifs', 'proportions de A et B', 'effectif et 0'])
        + specs_choix(3, 'Pas indépendants', ['indépendants', 'il faut calculer']))
ajouter('M1-methode-justifier-l-independance', modele(
    'Méthode : justifier que deux évènements sont indépendants', N_IND, '1GEN-047', 2, V_M1, S_M1,
    'Que comparer, sans calculer : P(A ∩ B) et P(A) × P(B) ; P_A(B) et P(B) ; proportions de B'
    ' dans A et dans toute la population (tableau croisé) ; incompatibles de probabilités non'
    ' nulles : pas indépendants', intent='method', delay=45))

# --- M2 : utiliser l'indépendance, quel calcul ? (1GEN-012) ----------------------------------

H_M2 = "A et B indépendants : P(A ∩ B) = P(A) × P(B)."
V_M2 = [
    choix(r"$A$ et $B$ sont deux évènements indépendants. Pour obtenir $P(A\cap B)$, on calcule :",
          r"$P(A)\times P(B)$",
          [r"$P(A)+P(B)$", r"$0$", r"$P(A)+P(B)-1$"],
          [r"C'est la définition de l'indépendance : " + p(r'P(A\cap B)=P(A)\times P(B)') + r".",
           r"$P(A\cap B)=0$ quand $A$ et $B$ sont incompatibles, pas indépendants."],
          H_M2),
    choix(r"$A$ et $B$ sont deux évènements indépendants, avec $P(A)\neq0$. Pour obtenir"
          r" $P_A(B)$, on prend :",
          r"$P(B)$",
          [r"$P(A\cap B)$", r"$P(A)$", r"$P(A)\times P(B)$"],
          [r"Indépendants : savoir que $A$ est réalisé ne change pas la probabilité de $B$, donc "
           + p(r'P_A(B)=P(B)') + r".",
           r"On le retrouve : $P_A(B)=\dfrac{P(A\cap B)}{P(A)}=\dfrac{P(A)\times P(B)}{P(A)}=P(B)$."],
          H_M2),
    choix(r"$A$ et $B$ sont deux évènements indépendants. Pour obtenir $P(A\cup B)$, on calcule :",
          r"$P(A)+P(B)-P(A)\times P(B)$",
          [r"$P(A)+P(B)$", r"$P(A)\times P(B)$", r"$1-P(A)\times P(B)$"],
          [r"$P(A\cup B)=P(A)+P(B)-P(A\cap B)$, et l'indépendance donne $P(A\cap B)=P(A)\times"
           r" P(B)$ : " + p(r'P(A\cup B)=P(A)+P(B)-P(A)\times P(B)') + r".",
           r"$P(A)+P(B)$ compte deux fois $A\cap B$ ; $P(A)\times P(B)$ est $P(A\cap B)$."],
          H_M2),
]
S_M2 = (specs_choix(0, 'Produit', ['somme', '0', 'somme − 1'])
        + specs_choix(1, 'P(B)', ['P(A ∩ B)', 'P(A)', 'produit'])
        + specs_choix(2, 'Somme moins le produit', ['somme', 'produit', '1 − produit']))
ajouter('M2-methode-utiliser-l-independance', modele(
    "Méthode : utiliser l'indépendance de deux évènements", N_IND, '1GEN-012', 2, V_M2, S_M2,
    'A et B indépendants, quel calcul, sans le faire : P(A ∩ B) = P(A) × P(B) ; P_A(B) = P(B) ;'
    ' P(A ∪ B) = P(A) + P(B) − P(A) × P(B) (pièges : somme, 0, P(A ∩ B))', intent='method',
    delay=45))

# =============================================================================================
# Partie 2 : Répéter une épreuve
# =============================================================================================

# --- C2 : carte de la répétition (1GEN-010) --------------------------------------------------

STEPS_C2 = [
    r"Une **épreuve de Bernoulli** a deux issues : le succès $S$, de probabilité $p$, et l'échec"
    r" $\overline{S}$, de probabilité $1-p$.",
    r"On la répète $n$ fois ($n\leqslant4$), **à l'identique** et de façon **indépendante** : on"
    r" représente l'expérience par un **arbre** à $n$ niveaux, qui porte à chaque niveau les"
    r" mêmes probabilités $p$ et $1-p$.",
    r"La probabilité d'une suite d'issues est le **produit** des probabilités des branches de son"
    r" chemin : par exemple " + p(r'P(S\,\overline{S}\,S)=p\,(1-p)\,p') + r".",
    r"La probabilité d'un évènement est la **somme** des probabilités des chemins qui le"
    r" réalisent ; « au moins un succès » se calcule par le contraire : $1-(1-p)^n$.",
]
V_C2 = [
    carte(r"On répète plusieurs fois, de façon indépendante, une même épreuve à deux issues."
          r" Comment calculer la probabilité d'une suite d'issues ?", STEPS_C2,
          "On multiplie le long d'un chemin de l'arbre."),
    carte(r"Comment représenter par un arbre la répétition de $n$ épreuves de Bernoulli identiques"
          r" et indépendantes ?", STEPS_C2, "Les mêmes probabilités à chaque niveau."),
]
ajouter('C2-cours-carte-repeter-une-epreuve-a-deux-issues', modele(
    'Cours : répéter une épreuve à deux issues (carte)', N_REP, '1GEN-010', 1, V_C2, [],
    'Carte de cours : épreuve de Bernoulli (succès p, échec 1 − p) répétée n ⩽ 4 fois, identique'
    ' et indépendante ; arbre à n niveaux ; produit le long d\'un chemin, somme des chemins ; au'
    ' moins un succès par le contraire',
    options={'courseCard': True}))

# --- C3 : vrai ou faux sur l'arbre d'une répétition (1GEN-011) -------------------------------

H_C3 = "Dessine l'arbre : deux branches à chaque niveau, p sur le succès, 1 − p sur l'échec."
items_c3 = [
    (r"On répète $3$ fois, de façon indépendante, une épreuve à deux issues. L'arbre qui la"
     r" représente compte $8$ chemins.", True,
     [r" Chaque niveau double le nombre de chemins : $2\times2\times2=" + PRIM + r"{8}$."]),
    (r"On répète $4$ fois, de façon indépendante, une épreuve à deux issues. L'arbre qui la"
     r" représente compte $16$ chemins.", True,
     [r" Chaque niveau double le nombre de chemins : $2^4=" + PRIM + r"{16}$."]),
    (r"On répète $3$ fois, de façon indépendante, une épreuve dont le succès a la probabilité"
     r" $p$. La probabilité d'obtenir $3$ succès est $3p$.", False,
     [r" Un seul chemin, $S\,S\,S$ : on " + PRIM_T('multiplie') + r" les probabilités de ses"
      r" branches, " + p(r'p\times p\times p=p^3') + r".",
      r"$3p$ peut même dépasser $1$ : ce n'est pas une probabilité."]),
    (r"On répète $3$ fois, de façon indépendante, une épreuve dont le succès a la probabilité"
     r" $p$. Les chemins qui comptent exactement un succès ont tous la même probabilité.", True,
     [r" $S\,\overline{S}\,\overline{S}$, $\overline{S}\,S\,\overline{S}$ et"
      r" $\overline{S}\,\overline{S}\,S$ ont chacun la probabilité "
      + p(r'p\,(1-p)^2') + r" : l'ordre des facteurs ne change pas le produit."]),
    (r"On répète $4$ fois, de façon indépendante, une épreuve dont le succès a la probabilité"
     r" $p$. La probabilité de n'obtenir aucun succès est $1-p^4$.", False,
     [r" Aucun succès : un seul chemin, quatre échecs, de probabilité "
      + p(r'(1-p)^4') + r".",
      r"$1-p^4$ est la probabilité de ne pas avoir que des succès."]),
    (r"Dans l'arbre de la répétition d'une même épreuve, la branche « succès » porte la même"
     r" probabilité $p$ à chaque niveau.", True,
     [r" Les épreuves sont " + PRIM_T('identiques') + r" : le succès a toujours la probabilité"
      r" $p$ ; elles sont indépendantes : le résultat d'avant ne la change pas."]),
]
V_C3, S_C3 = [], []
for k, (aff, vrai, steps) in enumerate(items_c3):
    V_C3.append(vrai_faux(aff, vrai, steps, H_C3))
    S_C3 += specs_vf(k, vrai)
ajouter('C3-cours-vrai-ou-faux-arbre-d-une-repetition', modele(
    "Cours : vrai ou faux sur l'arbre d'une répétition", N_REP, '1GEN-011', 1, V_C3, S_C3,
    'Vrai ou faux : 3 répétitions → 8 chemins, 4 → 16 ; 3 succès en 3 épreuves : p³, pas 3p ;'
    ' les chemins à un succès ont la même probabilité ; aucun succès en 4 : (1 − p)⁴, pas'
    ' 1 − p⁴ ; même p à chaque niveau'))

# --- M3 : répétition d'une épreuve, quel calcul ? (1GEN-046) ---------------------------------

H_M3 = "Écris les chemins qui conviennent, puis multiplie le long de chaque chemin."
E_M3 = (r"On répète ${{n}}$ fois, de façon indépendante, une épreuve dont le succès a la"
        r" probabilité $p$. ")
E_M3_3 = (r"On répète $3$ fois, de façon indépendante, une épreuve dont le succès a la"
          r" probabilité $p$. ")
V_N = [var('n', '2..4')]
V_M3 = [
    choix(E_M3 + r"La probabilité de n'obtenir que des succès est :",
          r"$p^{ {{n}} }$",
          [r"${{n}}p$", r"$1-p^{ {{n}} }$", r"$(1-p)^{ {{n}} }$"],
          [r"Un seul chemin, ${{n}}$ succès : on multiplie ${{n}}$ fois $p$, "
           + p(r'p^{ {{n}} }') + r".",
           r"${{n}}p$ additionne au lieu de multiplier ; $(1-p)^{ {{n}} }$ est la probabilité de"
           r" n'avoir aucun succès."],
          H_M3, V_N),
    choix(E_M3 + r"La probabilité de n'obtenir aucun succès est :",
          r"$(1-p)^{ {{n}} }$",
          [r"$1-p^{ {{n}} }$", r"${{n}}(1-p)$", r"$p^{ {{n}} }$"],
          [r"Un seul chemin, ${{n}}$ échecs de probabilité $1-p$ : "
           + p(r'(1-p)^{ {{n}} }') + r".",
           r"$1-p^{ {{n}} }$ est la probabilité de ne pas avoir que des succès."],
          H_M3, V_N),
    choix(E_M3 + r"La probabilité d'obtenir au moins un succès est :",
          r"$1-(1-p)^{ {{n}} }$",
          [r"${{n}}p$", r"$1-p^{ {{n}} }$", r"$(1-p)^{ {{n}} }$"],
          [r"Le contraire de « au moins un succès » est « aucun succès », de probabilité"
           r" $(1-p)^{ {{n}} }$ : " + p(r'1-(1-p)^{ {{n}} }') + r".",
           r"${{n}}p$ ajoute des probabilités d'évènements qui ne sont pas incompatibles, et peut"
           r" dépasser $1$."],
          H_M3, V_N),
    choix(E_M3_3 + r"La probabilité d'obtenir exactement un succès est :",
          r"$3p(1-p)^2$",
          [r"$p(1-p)^2$", r"$3p$", r"$p^2(1-p)$"],
          [r"Trois chemins : $S\,\overline{S}\,\overline{S}$, $\overline{S}\,S\,\overline{S}$,"
           r" $\overline{S}\,\overline{S}\,S$, chacun de probabilité $p(1-p)^2$ : "
           + p(r'3p(1-p)^2') + r".",
           r"$p(1-p)^2$ n'en compte qu'un ; $p^2(1-p)$ est un chemin à deux succès."],
          H_M3),
    choix(E_M3_3 + r"La probabilité d'obtenir exactement deux succès est :",
          r"$3p^2(1-p)$",
          [r"$p^2(1-p)$", r"$3p^2$", r"$2p(1-p)$"],
          [r"Trois chemins : $S\,S\,\overline{S}$, $S\,\overline{S}\,S$, $\overline{S}\,S\,S$,"
           r" chacun de probabilité $p^2(1-p)$ : " + p(r'3p^2(1-p)') + r".",
           r"$p^2(1-p)$ n'en compte qu'un ; $3p^2$ oublie l'échec."],
          H_M3),
]
S_M3 = (specs_choix(0, 'p^n', ['np', '1 − p^n', '(1 − p)^n'], {'n': 3})
        + specs_choix(1, '(1 − p)^n', ['1 − p^n', 'n(1 − p)', 'p^n'], {'n': 4})
        + specs_choix(2, '1 − (1 − p)^n', ['np', '1 − p^n', '(1 − p)^n'], {'n': 2})
        + specs_choix(3, '3p(1 − p)²', ['un chemin', '3p', 'deux succès'])
        + specs_choix(4, '3p²(1 − p)', ['un chemin', '3p²', '2p(1 − p)']))
ajouter('M3-methode-repetition-quel-calcul', modele(
    "Méthode : répétition d'une épreuve, quel calcul ?", N_REP, '1GEN-046', 2, V_M3, S_M3,
    'n ⩽ 4 répétitions, quel calcul, sans le faire : que des succès p^n ; aucun (1 − p)^n ; au'
    ' moins un 1 − (1 − p)^n ; exactement un en 3 : 3p(1 − p)² ; exactement deux : 3p²(1 − p)'
    ' (pièges : np, 1 − p^n, un seul chemin)', intent='method', delay=45))

# --- P1 : jeux de hasard et répétitions (1GEN-046) -------------------------------------------

M_MERE = ("Tu as ajouté quatre fois un sixième, comme le chevalier de Méré : les évènements « six au"
          " premier lancer », « six au deuxième »… ne sont pas incompatibles. Passe par le contraire :"
          " aucun six.")
M_MERE_CONTRAIRE = ("C'est la probabilité de n'obtenir aucun six : on demande le contraire, au moins"
                    " un six.")
M_MERE_SIX = ("Tu as calculé la probabilité de ne pas avoir quatre six : le contraire de « au moins un"
              " six » est « aucun six ».")
M_ALEMB = ("Comme d'Alembert, tu as compté trois cas comme s'ils étaient équiprobables : « pile au"
           " premier lancer » a la probabilité un demi, chacun des deux autres un quart.")
M_ALEMB_UN = ("C'est la probabilité de pile en un seul lancer : on lance deux fois, et l'on peut avoir"
              " pile au premier ou au second.")
M_ALEMB_DEUX = ("C'est la probabilité d'avoir deux fois pile : on demande au moins une fois pile.")
M_QCM_SOMME = ("Tu as ajouté les probabilités des questions : sur des épreuves indépendantes, on"
               " multiplie le long d'un chemin de l'arbre.")
M_QCM_UNE = ("C'est la probabilité de répondre juste à une seule question : il faut multiplier pour"
             " toutes les questions.")
M_QCM_AUMOINS = ("C'est la probabilité d'avoir au moins une réponse juste : on demande que toutes"
                 " soient justes.")
M_QCM_AUCUNE = ("C'est la probabilité de n'avoir aucune réponse juste : on demande le contraire.")
M_QCM_PASTOUTES = ("Tu as calculé la probabilité de ne pas avoir tout juste : le contraire de « au"
                   " moins une juste » est « aucune juste ».")
M_PIECE_UN = ("Tu n'as compté qu'un chemin : la pièce défectueuse peut être la première, la deuxième"
              " ou la troisième, soit trois chemins.")
M_PIECE_3P = ("Tu as oublié que les deux autres pièces doivent être bonnes : chaque chemin a la"
              " probabilité p(1 − p)².")
M_PIECE_AUMOINS = ("C'est la probabilité d'avoir au moins une pièce défectueuse : on en demande"
                   " exactement une.")

DOM_QCM = {'n': R(3, 4), 'm': [3, 5]}
verifier('P1 v3', DOM_QCM, [], lambda v: Fr(1, 1) / v['m'] ** v['n'],
         [lambda v: v['n'] / v['m'], lambda v: 1 / v['m'],
          lambda v: 1 - ((v['m'] - 1) / v['m']) ** v['n']])
verifier('P1 v4', DOM_QCM, [], lambda v: 1 - ((v['m'] - 1) / v['m']) ** v['n'],
         [lambda v: v['n'] / v['m'], lambda v: ((v['m'] - 1) / v['m']) ** v['n'],
          lambda v: 1 - (1 / v['m']) ** v['n']])
DOM_PIECE = {'t': [10, 20]}
verifier('P1 v5', DOM_PIECE, [], lambda v: 3 * v['t'] / 100 * (1 - v['t'] / 100) ** 2,
         [lambda v: v['t'] / 100 * (1 - v['t'] / 100) ** 2, lambda v: 3 * v['t'] / 100,
          lambda v: 1 - (1 - v['t'] / 100) ** 3])
verifier('P1 v1', {'x': [0]}, [], lambda v: 1 - Fr(5, 6) ** 4,
         [lambda v: Fr(4, 6), lambda v: Fr(5, 6) ** 4, lambda v: 1 - Fr(1, 6) ** 4])
verifier('P1 v2', {'x': [0]}, [], lambda v: Fr(3, 4),
         [lambda v: Fr(2, 3), lambda v: Fr(1, 2), lambda v: Fr(1, 4)])

V_P1 = [
    variation(
        r"Au XVIIᵉ siècle, le chevalier de Méré pariait qu'en lançant quatre fois un"
        r" dé équilibré à six faces, il obtiendrait au moins un six. Les lancers sont"
        r" indépendants.\n\nRéponds par une fraction irréductible.\n\nLa probabilité d'obtenir au"
        r" moins un six en quatre lancers est $?$.",
        [],
        [case('{{eval:1-(5/6)^4}}', [
            erreur('{{eval:4/6}}', M_MERE, 'Quatre fois un sixième'),
            erreur('{{eval:(5/6)^4}}', M_MERE_CONTRAIRE, 'Aucun six'),
            erreur('{{eval:1-(1/6)^4}}', M_MERE_SIX, 'Pas quatre six')])],
        [r"Le contraire de « au moins un six » est « aucun six » : quatre échecs, de probabilité"
         r" $\left(\dfrac{5}{6}\right)^4=\dfrac{625}{1296}$.",
         r"Au moins un six : $1-\dfrac{625}{1296}=" + PRIM + r"{\dfrac{671}{1296}}\approx0{,}518$."
         r" Le pari est favorable, de peu."],
        "Passe par l'évènement contraire : aucun six en quatre lancers."),
    variation(
        r"Dans l'Encyclopédie, d'Alembert étudie le jeu suivant : on lance deux fois une pièce"
        r" équilibrée, et l'on gagne si pile sort au moins une fois. Il compte trois cas : pile au"
        r" premier lancer ; face puis pile ; face puis face.\n\nRéponds par une fraction"
        r" irréductible ou par un nombre décimal exact.\n\nLa probabilité de gagner est $?$.",
        [],
        [case('{{eval:3/4}}', [
            erreur('{{eval:2/3}}', M_ALEMB, 'Trois cas équiprobables'),
            erreur('{{eval:1/2}}', M_ALEMB_UN, 'Un seul lancer'),
            erreur('{{eval:1/4}}', M_ALEMB_DEUX, 'Deux fois pile')], acceptDecimal=True)],
        [r"L'arbre des deux lancers a quatre chemins équiprobables, de probabilité"
         r" $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$ ; un seul fait perdre : face puis face.",
         r"La probabilité de gagner est $1-\dfrac{1}{4}=" + PRIM + r"{\dfrac{3}{4}}$. Les trois cas"
         r" de d'Alembert ne sont pas équiprobables."],
        "Dessine l'arbre des deux lancers, même quand pile sort au premier."),
    variation(
        r"Un QCM compte ${{n}}$ questions, chacune à ${{m}}$ réponses dont une seule est juste."
        r" Léo répond à chaque question au hasard, de façon indépendante.\n\n" + FORME
        + r"\n\nLa probabilité que Léo réponde juste aux ${{n}}$ questions est $?$.",
        [var('n', '3..4'), var('m', '3|5')],
        [case('{{eval:1/m^n}}', [
            erreur('{{eval:n/m}}', M_QCM_SOMME, 'Somme'),
            erreur('{{eval:1/m}}', M_QCM_UNE, 'Une seule question'),
            erreur('{{eval:1-((m-1)/m)^n}}', M_QCM_AUMOINS, 'Au moins une')],
            acceptDecimal=True)],
        [r"À chaque question, la réponse est juste avec la probabilité $\dfrac{1}{ {{m}} }$.",
         r"Un seul chemin : ${{n}}$ réponses justes, $\left(\dfrac{1}{ {{m}} }\right)^{ {{n}} }="
         + PRIM + r"{ {{eval:(1/m)^n}} }$."],
        "Multiplie le long du chemin « juste, juste, … »."),
    variation(
        r"Un QCM compte ${{n}}$ questions, chacune à ${{m}}$ réponses dont une seule est juste."
        r" Léo répond à chaque question au hasard, de façon indépendante.\n\n" + FORME
        + r"\n\nLa probabilité que Léo ait au moins une réponse juste est $?$.",
        [var('n', '3..4'), var('m', '3|5')],
        [case('{{eval:1-((m-1)/m)^n}}', [
            erreur('{{eval:n/m}}', M_QCM_SOMME, 'Somme'),
            erreur('{{eval:((m-1)/m)^n}}', M_QCM_AUCUNE, 'Aucune juste'),
            erreur('{{eval:1-(1/m)^n}}', M_QCM_PASTOUTES, 'Pas toutes justes')],
            acceptDecimal=True)],
        [r"Le contraire de « au moins une juste » est « aucune juste » : ${{n}}$ réponses fausses,"
         r" de probabilité $\left(\dfrac{ {{eval:m-1}} }{ {{m}} }\right)^{ {{n}} }$.",
         r"Au moins une juste : $1-\left(\dfrac{ {{eval:m-1}} }{ {{m}} }\right)^{ {{n}} }="
         + PRIM + r"{ {{eval:1-((m-1)/m)^n}} }$."],
        "Passe par l'évènement contraire : aucune réponse juste."),
    variation(
        r"Dans un lot de pièces anciennes, chaque pièce est défectueuse avec la probabilité"
        r" ${{eval:t/100;d}}$, indépendamment des autres. On contrôle trois pièces.\n\n"
        r"Réponds par un nombre décimal exact.\n\nLa probabilité qu'exactement une des trois pièces"
        r" soit défectueuse est $?$.",
        [var('t', '10|20')],
        [case('{{eval:3*t*(100-t)^2/1000000}}', [
            erreur('{{eval:t*(100-t)^2/1000000}}', M_PIECE_UN, 'Un seul chemin'),
            erreur('{{eval:3*t/100}}', M_PIECE_3P, 'Trois fois p'),
            erreur('{{eval:1-(100-t)^3/1000000}}', M_PIECE_AUMOINS, 'Au moins une')],
            acceptDecimal=True)],
        [r"Avec $D$ « la pièce est défectueuse », trois chemins conviennent : $D\,\overline{D}\,"
         r"\overline{D}$, $\overline{D}\,D\,\overline{D}$, $\overline{D}\,\overline{D}\,D$, chacun"
         r" de probabilité ${{eval:t/100;d}}\times{{eval:1-t/100;d}}^2$.",
         r"$3\times{{eval:t/100;d}}\times{{eval:1-t/100;d}}^2=" + PRIM
         + r"{ {{eval:3*t*(100-t)^2/1000000;d}} }$."],
        "Combien de chemins comptent exactement une pièce défectueuse ?"),
]
S_P1 = [
    spec('Bonne réponse', 0, [frac(1 - Fr(5, 6) ** 4)], 'correct'),
    spec('Erreur prévue : Méré', 0, [frac(Fr(2, 3))], 'incorrect', None, M_MERE),
    spec('Erreur prévue : aucun six', 0, [frac(Fr(5, 6) ** 4)], 'incorrect', None,
         M_MERE_CONTRAIRE),
    spec('Erreur prévue : pas quatre six', 0, [frac(1 - Fr(1, 6) ** 4)], 'incorrect', None,
         M_MERE_SIX),
    spec('Bonne réponse', 1, [frac(Fr(3, 4))], 'correct'),
    spec('Bonne réponse décimale', 1, ['0,75'], 'correct'),
    spec("Erreur prévue : d'Alembert", 1, [frac(Fr(2, 3))], 'incorrect', None, M_ALEMB),
    spec('Erreur prévue : un lancer', 1, [frac(Fr(1, 2))], 'incorrect', None, M_ALEMB_UN),
    spec('Erreur prévue : deux pile', 1, [frac(Fr(1, 4))], 'incorrect', None, M_ALEMB_DEUX),
    spec('Bonne réponse', 2, [frac(Fr(1, 125))], 'correct', {'n': 3, 'm': 5}),
    spec('Erreur prévue : somme', 2, [frac(Fr(3, 5))], 'incorrect', {'n': 3, 'm': 5}, M_QCM_SOMME),
    spec('Erreur prévue : une question', 2, [frac(Fr(1, 5))], 'incorrect', {'n': 3, 'm': 5},
         M_QCM_UNE),
    spec('Erreur prévue : au moins une', 2, [frac(Fr(61, 125))], 'incorrect', {'n': 3, 'm': 5},
         M_QCM_AUMOINS),
    spec('Bonne réponse', 3, [frac(Fr(19, 27))], 'correct', {'n': 3, 'm': 3}),
    spec('Erreur prévue : aucune', 3, [frac(Fr(8, 27))], 'incorrect', {'n': 3, 'm': 3},
         M_QCM_AUCUNE),
    spec('Erreur prévue : pas toutes', 3, [frac(Fr(26, 27))], 'incorrect', {'n': 3, 'm': 3},
         M_QCM_PASTOUTES),
    spec('Bonne réponse', 4, ['0,243'], 'correct', {'t': 10}),
    spec('Erreur prévue : un chemin', 4, ['0,081'], 'incorrect', {'t': 10}, M_PIECE_UN),
    spec('Erreur prévue : 3p', 4, ['0,3'], 'incorrect', {'t': 10}, M_PIECE_3P),
    spec('Erreur prévue : au moins une', 4, ['0,271'], 'incorrect', {'t': 10}, M_PIECE_AUMOINS),
]
ajouter('P1-probleme-jeux-de-hasard-et-repetitions', modele(
    'Problème : jeux de hasard et répétitions', N_REP, '1GEN-046', 2, V_P1, S_P1,
    "Situations du BO : pari du chevalier de Méré (au moins un six en 4 lancers) ; jeu de"
    " d'Alembert (au moins un pile en 2 lancers, 3/4 et non 2/3) ; QCM répondu au hasard (toutes"
    " justes, au moins une juste) ; contrôle de 3 pièces (exactement une défectueuse)",
    intent=None, delay=120))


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
